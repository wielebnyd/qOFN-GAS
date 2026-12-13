# qOFN-GAS Technical Documentation

## 1. Overall Architecture

### 1.1 Hilbert Space
The quantum system operates in:
```
ℋ = ℋ_X^{⊗n} ⊗ ℋ_W^{⊗b_w} ⊗ ℋ_C^{⊗b_c} ⊗ ℋ_F ⊗ ℋ_A
```
| Register | Size | Role | Encoding |
|----------|------|------|----------|
| `x_reg` | `n` | Decision variables (item selection) | Computational basis |
| `w_reg` | `b_w` | Weight accumulator (qOFN weight sum) | Two's complement (U2) |
| `cost_reg` | `b_c` | Objective function accumulator | U2 |
| `ovf_flag` | 1 | Capacity overflow flag | `|0⟩`/`|1⟩` |
| `anc` | 1 | Ancilla for phase kickback | `|-⟩ = (|0⟩-|1⟩)/√2` |

### 1.2 Knapsack Experiment Parameters
```python
SCALE = 2
ALPHA_LEVELS = [0.25, 0.50, 0.75, 1.00]  # K=4
CAPACITY_W = 12 * SCALE  # 24
BITS_W = 7      # [-64, 63]
BITS_COST = 9   # [-256, 255]
AQFT_M_MAX = 5
N_ITEMS = 4
TOTAL_QUBITS = N_ITEMS + BITS_W + BITS_COST + 2 = 22
```

---

## 2. Key Implementation Components

### 2.1 AQFT (Approximate QFT)
```python
def build_aqft(n_qubits: int, m_max: int, inverse: bool = False) -> QuantumCircuit:
    # Only controlled rotations R_m for m ≤ m_max
    for j in reversed(range(n_qubits)):
        qc.h(j)
        for k in reversed(range(j)):
            m = j - k + 1
            if m <= m_max:
                qc.cp(2π/2^m, k, j)
    # SWAPs at the end
```
**Application:** Fourier-basis adder with truncation of small rotations.

### 2.2 Constant Adder in AQFT Basis
```python
def aqft_add_constant(qc, reg, value, controls=None):
    # 1-qubit phases: always applied (no truncation)
    # 2-qubit controlled: only if power ≤ AQFT_M_MAX
```
This ensures truncation errors only affect **controlled** two-qubit rotations.

### 2.3 "Strictly Positive" Flag (U2)
```python
def compute_strictly_positive_flag(qc, w_reg, flag_qubit):
    qc.x(w_reg)                    # Bit negation
    qc.mcx(w_reg, flag_qubit)      # MCX: flag=1 iff all bits were 1 (original = 0...0)
    qc.x(w_reg)                    # Restore
    qc.x(w_reg[-1])                # Check sign bit (MSB)
    qc.cx(w_reg[-1], flag_qubit)   # If MSB=1 (negative) → flag=0
    qc.x(w_reg[-1])
```
**U2 Logic:** Number > 0 ⟺ not zero AND sign bit (MSB) = 0.

### 2.4 qOFN-GAS Oracle
Architecture of one `forward_pass(sign)`:
```
1. QFT(cost_reg)
2. For each item: controlled addition of linear_term to cost_reg
3. Addition of -y_best to cost_reg
4. IQFT(cost_reg)  → cost_reg holds C(x) - y_best

5. For each (branch ∈ {f,g}, k ∈ active_levels):
   a. QFT(w_reg)
   b. Sum item weights at level k into w_reg
   c. Subtract CAPACITY_W
   d. IQFT(w_reg)  → w_reg holds weight excess
   e. compute_strictly_positive_flag(w_reg, ovf_flag)
   f. QFT(cost_reg)
   g. Controlled addition of penalty * excess to cost_reg (controlled by ovf_flag and w_reg bits)
   h. IQFT(cost_reg)
   i. compute_strictly_positive_flag(w_reg, ovf_flag)  [flag cleanup]
   j. QFT(w_reg) → add CAPACITY_W → subtract weights → IQFT(w_reg)  [zero w_reg]

6. After all 2K steps: cost_reg has (C(x) - y_best) mod 2^b_c
7. CNOT(cost_reg[MSB], anc) → phase kickback on |-⟩
8. forward_pass(-1) → full uncomputation (clean ancilla)
```

### 2.5 Grover Diffuser
Standard n-qubit diffuser:
```
H^{⊗n} → X^{⊗n} → H(n-1) → MCX(0..n-2, n-1) → H(n-1) → X^{⊗n} → H^{⊗n}
```

---

## 3. qOFN Item Profiles (Knapsack Experiment)

### 3.1 Definitions
For each item `i`:
- `qofn_w["f"][k]` — rising weight at level `α_k`
- `qofn_w["g"][k]` — falling weight at level `α_k`
- `Δ_i[k] = g[k] - f[k]` — orientation (trend) at level `k`

### 3.2 Profile Table (after SCALE=2, original values /2)

| Item | Value | Nom. Weight | f (α=0.25) | f (α=0.50) | f (α=0.75) | f (α=1.00) | g (α=0.25) | g (α=0.50) | g (α=0.75) | g (α=1.00) | Δ at α=0.50 |
|------|-------|-------------|------------|------------|------------|------------|------------|------------|------------|------------|-------------|
| **P0** | 15 | 6 | 12 | 12 | 12 | 12 | 12 | **18** | **19** | 12 | **+6, +7** |
| P1 | 15 | 6 | 14 | 12 | 12 | 12 | 11 | 12 | 12 | 12 | -2, 0, 0 |
| P2 | 11 | 5 | 10 | 10 | 10 | 10 | 11 | 10 | 10 | 10 | +1, 0, 0 |
| P3 | 16 | 8 | 16 | 16 | 16 | 16 | 18 | 17 | 16 | 16 | +2, +1, 0 |

**Key observation:** P0 has a **convex risk bulge** at intermediate levels (g=18, 19 > 12), while at the boundaries (α=0.25, 1.00) it sits exactly at the limit (12).

### 3.3 Cost Function
```python
def eval_cost_exact(bits, active_levels, penalty_weights, lambda_dir=1):
    total = 0
    # Value + direction
    for i, item in enumerate(items):
        if bits[i]:
            dir_sum = sum(item["qofn_w"]["g"][k] - item["qofn_w"]["f"][k] for k in active_levels)
            dir_term = round(dir_sum * 2.0 / len(active_levels))
            total += -SCALE * item["value"] + lambda_dir * dir_term
    # Penalties for capacity violation at each level and branch
    for branch in ["f", "g"]:
        for idx, k in enumerate(active_levels):
            w_sum = sum(bits[i] * items[i]["qofn_w"][branch][k] for i in range(N_ITEMS))
            if w_sum > CAPACITY_W:
                total += penalty_weights[idx] * (w_sum - CAPACITY_W)
    return total
```

**For the instance:**
- `active_levels = [0, 1, 2, 3]` (K=4), `penalty_weights = [2, 4, 4, 4]`
- P0+P1: `dir_term` ≈ 0, but penalties at α=0.50, 0.75 (branch g) = 4×6 + 4×7 = 52 → high cost
- P1+P2: no penalties, small/negative `dir_term` → lower (better) cost

---

## 4. Noise Simulation (Theorem 5)

### 4.1 Depolarizing Model
```python
NoiseModel():
    - 1-qubit (rz, sx, x): depolarizing_error(p_2q / 10, 1)
    - 2-qubit (cx): depolarizing_error(p_2q, 2)
```

### 4.2 Test Circuit (3 qubits)
- `K=4`: 4 phase profiles (α=101, 100, 111, 001) with weights 1.0, 0.75, 0.50, 0.25 → depth 70
- `K=2`: 2 profiles (α=101, 100) with weights 1.0, 0.15 → depth 42

### 4.3 Results
| p_2q | P_succ(K=4) | P_succ(K=2) | Winner |
|------|-------------|-------------|--------|
| 0.000 | 44.2% | 77.6% | K=2 |
| 0.010 | 35.2% | 66.0% | K=2 |
| 0.030 | 24.0% | 48.2% | K=2 |
| 0.050 | 18.2% | 36.0% | K=2 |

**Interpretation:** For every `p_2q > 0` (i.e., `ε > ε_crit`), the sharpened `K=2` profile yields higher `P_succ` despite lower ideal phase contrast. This confirms Theorem 5.

---

## 5. Complexity Analysis

### 5.1 Qubit Count
```
Q = n + b_w + b_c + 2
  = O(n + log₂(n W_max) + log₂(K n W_max))
```
**Key:** `b_w` **does not depend on K** (weight register recycling). This proves Theorem 2.

### 5.2 Circuit Depth (estimated)
| Component | Scaling |
|-----------|---------|
| AQFT (b_c) | O(b_c · m_max) |
| AQFT (b_w) | O(b_w · m_max) |
| Controlled adders | O(n · b_c + 2K · n · b_w) |
| MCX (flag) | O(b_w) |
| Diffuser | O(n) |
| **Total/iteration** | **O(K · n · max(b_w, b_c))** |

For experiment params: `K=4, n=4, b_w=7, b_c=9, m_max=5` → ~14k CX, depth ~14k.

### 5.3 Query Complexity
From Theorem 3: `r = ⌊π/4 √(N/M)⌋` Grover iterations → **quadratic speedup** preserved under `m_max > b_c - log₂ δ_min`.

---

## 6. Development Instructions

### 6.1 Running Tests
```bash
# Theorem verification
python verify_qofn_theorems.py

# Knapsack benchmark
python knapsack_qofn_benchmark.py
```

### 6.2 Modifying Parameters
In `knapsack_qofn_benchmark.py`:
```python
# Change problem instance
items_knapsack = [...]
SCALE = 2
ALPHA_LEVELS = [0.25, 0.50, 0.75, 1.00]
CAPACITY_W = 12 * SCALE

# Change AQFT precision
AQFT_M_MAX = 5

# Change register sizes
BITS_W = 7
BITS_COST = 9
```

In `verify_qofn_theorems.py`:
```python
# Theorem 3 test: m_max thresholds
for m_max in [2, 3, 4, 5, 6, 8]:
    ...

# Theorem 5 test: noise strength
for p_2q in [0.0, 0.01, 0.03, 0.05]:
    ...
```

### 6.3 Adding New Theorems
1. Write proof in `formalne_dowody_matematyczne_qofn_gas.md`
2. Implement `verify_theorem_X()` in `verify_qofn_theorems.py`
3. Add call in `if __name__ == "__main__":`

---

## 7. Troubleshooting

| Issue | Solution |
|-------|----------|
| `MemoryError` at 22 qubits | Reduce `BITS_COST` to 8 or `shots` to 128 |
| `qiskit` import error | `pip install --upgrade qiskit qiskit-aer` |
| Long simulation time | Use `AerSimulator(method="statevector")` for smaller circuits |
| Sign errors in Theorem 3 | Increase `AQFT_M_MAX` or `BITS_COST` |

---

## 8. Extensions (Future Work)

1. **Real hardware** — run on IBM Quantum (FakeBackend + runtime)
2. **Adaptive K** — dynamic `active_levels` change in GAS loop based on noise
3. **Other problems** — TSP, graph coloring, portfolio optimization with qOFN
4. **Error mitigation** — ZNE, CDR on oracle output
5. **Comparison with QAOA** — hybrid qOFN + variational approach

---

## 9. References

1. Kosiński, W., Prokopowicz, P., Ślęzak, D. (2002–2003). *Ordered Fuzzy Numbers*.  
2. Bulger, D., et al. (2022). *Grover Adaptive Search for Constrained Polynomial Binary Optimization*.  
3. Gidney, C. (2018). *Halving the cost of quantum addition*.  
4. Nam, Y., et al. (2020). *Automated optimization of large quantum circuits with continuous parameters*.  
5. Qiskit Documentation: *AerSimulator, NoiseModel, QFTGate*.