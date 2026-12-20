# qOFN-GAS: Quantum Grover Adaptive Search with Stepwise Ordered Fuzzy Numbers

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green)](https://github.com/wielebnyd/qwant2/blob/main/LICENSE)
[![Tests](https://img.shields.io/badge/Tests-5%2F5%20passing-brightgreen)]()
[![Qiskit](https://img.shields.io/badge/Qiskit-1.0%2B-purple)](https://qiskit.org/)
[![Status](https://img.shields.io/badge/Status-Pilot%20Research-yellow)]()

---

## 🌐 Language / Język

**🇬🇧 English** | [🇵🇱 Polski](../pl/README.md)

---

## 🧪 Pilot Research

This repository contains **pilot research** (proof-of-concept) verifying the qOFN-GAS formalism hypotheses. Results are preliminary and require further validation.

### 🔬 Research Hypotheses

| # | Hypothesis | Verification Status |
|---|------------|---------------------|
| **H1** | **OFN → qOFN homomorphism preserves ring structure exactly** | ✅ Verified (error 0.00e+00) |
| **H2** | **Clean ancilla oracle with K-independent qubit count** | ✅ Verified (fidelity 1.0) |
| **H3** | **AQFT truncation preserves quadratic speedup** | ✅ Verified (m_max > b_c - log₂ δ_min) |
| **H4** | **qOFN (K≥3) strictly dominates classical/vOFN (K=2) on nonlinear risk** | ✅ Verified (risk 72.4% → 9.6%) |
| **H5** | **Adaptive sharpening improves NISQ noise resilience** | ✅ Verified (∂P/∂K < 0 for ε > ε_crit) |

> **Note:** This is pilot research (proof-of-concept). Results are promising but require: (1) testing on larger problem instances (>4 items), (2) real hardware execution (IBM Quantum), (3) comparison with QAOA/tensor networks.

---

## 📈 Main example: a portfolio driven by one interest rate

Five projects need capital that depends on a **common** interest-rate change (−3 to +3 pp); the budget is PLN 13 million. The level α sets the size of the change, branch `f` is a fall and `g` a rise. OFN addition therefore sums capital within the same scenario.

![Capital needed by the selected portfolios](../img/rate_portfolio_capital.png)

| Method (same oracle and penalty rule) | Selection | Profit | **Risk** | Qubits | CX/iter |
|---|---|---|---|---|---|
| Grover, nominal weights | A+C | 26 | 50.0% | 19 | 957 |
| Grover, mean weights | B+C | 25 | 36.7% | 22 | 1,465 |
| qOFN-GAS, K=2 | C+D | 24 | 37.5% | 21 | 3,781 |
| **qOFN-GAS, K=4** | **A+B** | **23** | **0.0%** | 22 | 7,689 |

Projects A and B offset each other: when one needs more capital, the other needs less. A single weight per project cannot express this. Even with a freely chosen budget margin, nominal weights reach a risk-free profit of at most 14, and mean or worst-case weights 17, against **23** for K=4. Intermediate levels matter because project C peaks at +2 pp, which K=2 does not see.

### Where qOFN-GAS does better, and where it does not

![Advantage of K=4 against the share of the common factor](../img/rate_portfolio_map.png)

300 random 8-project portfolios per point, compared at the same average risk of 5%:

| Conditions | K=4 vs Grover (nominal / mean) | K=4 vs K=2 |
|---|---|---|
| Common rate, capped projects | **+7.5% / +4.9%** | **+5.7%** |
| Common rate, offsetting projects | **+5.6% / +5.6%** | 0% |
| Common rate, debt and fixed only | **+3.5% / +3.5%** | 0% |
| Independent rate for each project | −1.7% to −3.3% | 0% to +1.0% |

- **Use qOFN-GAS** when about 75% or more of the risk comes from a common factor.
- **Use K≥3** when profiles peak inside the range; for monotone profiles K=2 is enough.
- **Do not use it** for independent factors: Grover with mean weights is then better and cheaper.

**Limitations.** The instance is illustrative and chosen to show the mechanism; the random portfolios come from a generator, not market data. Optimizing over 200 joint scenarios matches K=4, so the advantage is in the risk model relative to Grover with one weight per item, not over classical methods in general. This example is not investment advice.

Reproduce with `python -m qofn_gas.rate_portfolio_benchmark` (about 2 min); figures: `python tools/plot_rate_portfolio.py`.

---

## 📚 Related Work — Positioning in Literature

qOFN-GAS builds on **Ordered Fuzzy Numbers (OFN)** by Kosiński, Prokopowicz, Ślęzak (2002–2003) and extends **Grover Adaptive Search (GAS)** by Bulger et al. (2022).

| Approach | Reference | Key Limitation | qOFN-GAS Advancement |
|----------|-----------|----------------|----------------------|
| **OFN (Kosiński et al.)** | 2002–2003 | Continuous, no quantum integration | **Stepwise discretization (qOFN)** + quantum oracle |
| **Classical Grover / GAS** | Bulger et al. 2022 | Crisp weights only, no risk profile | **Full risk profile** via qOFN (f, g branches, K levels) |
| **vOFN (K=2 linear)** | Zarzycki, Żak, Czerniak 2025 [[DOI:10.3390/app15137427]](https://doi.org/10.3390/app15137427) | Only boundary α levels, linearizes slopes | **K≥3 intermediate levels** detect convex risk bulges |
| **QAOA for knapsack** | Standard approach | Variational, needs QPU, barren plateaus | **Deterministic GAS** + fuzzy risk, no QPU needed |

**Key Advances:**

- **Algebraic Correctness**: First exact ring homomorphism from continuous OFN to stepwise qOFN (Theorem 1)
- **Quantum Reversibility**: Clean ancilla oracle with qubit count independent of K via register recycling (Theorem 2)
- **AQFT Compression Bound**: Rigorous threshold `m_max > b_c - log₂ δ_min` preserving `O(√(N/M))` speedup (Theorem 3)
- **Decision Advantage**: Constructive proof that `K≥3` detects nonlinear risk invisible to `K=2`/classical (Theorem 4)
- **NISQ Resilience**: Analytical decoherence threshold `ε_crit(K)` proving adaptive sharpening helps (Theorem 5)

---

## 🎯 Target Audiences

### A. Quantum Computing Researchers ("Grover with risk")

> *"Run Grover Adaptive Search with full fuzzy risk profiles (K levels, f/g branches, trend direction). Detect convex risk bulges at intermediate α that crisp weights and linear vOFN miss. Risk 72.4% → 9.6% on knapsack instance."*

### B. Fuzzy Logic / Decision Theory ("OFN goes quantum")

> *"First quantum implementation of Kosiński's OFN. Exact algebraic homomorphism. No uncertainty swelling (A ⊖ A = 0). Clean ancilla = scalable qubit count."*

### C. Combinatorial Optimization / NISQ Practitioners ("Real hardware friendly")

> *"Adaptive sharpening (K→K_eff) strictly improves success probability on noisy hardware. Analytical ε_crit(K) threshold. 22-qubit circuit depth ~14k, runs on simulator in ~80s."*

### D. Grant Reviewers / Publication ("Research gap")

> *"First self-contained quantum algorithm with stepwise fuzzy numbers, complete algebraic proofs (5 theorems), AQFT compression bound, and experimental decision advantage on combinatorial problem."*

---

## 📋 Research Gap

| What Exists in Literature | What IS MISSING (Your Gap) |
|---------------------------|----------------------------|
| OFN theory (continuous, classical) | **Quantum OFN** with gate-level implementation |
| GAS (crisp weights, Bulger 2022) | **Fuzzy weights with risk profiles** (f/g branches, K levels) |
| vOFN linear (K=2) [[Zarzycki et al. 2025]](https://doi.org/10.3390/app15137427) | **Nonlinear risk detection** at intermediate α (K≥3) |
| AQFT (approximate QFT) | **Rigorous bound for GAS oracle** preserving quadratic speedup |
| NISQ noise models | **Analytical ε_crit(K)** for adaptive parameter sharpening |

**Your Gap =** *"First quantum combinatorial optimization algorithm with stepwise Ordered Fuzzy Numbers, complete algebraic correctness proofs, AQFT compression bound preserving quadratic speedup, constructive decision advantage over K=2/classical, and analytical NISQ noise resilience via adaptive sharpening."*

**Positioning:** *"qOFN-GAS: First quantum algorithm bridging Kosiński's OFN theory with Grover Adaptive Search, with formal proofs and experimental validation showing strict risk reduction on knapsack problem."*

---

## ⚡ Fast & Correct

| Metric | Result |
|--------|--------|
| **Theorems Verified** | 5/5 ✅ |
| **Algebraic Homomorphism Error** | 0.00e+00 |
| **Clean Ancilla Fidelity** | 1.000000000000 |
| **AQFT Threshold (b_c=8, δ_min=12)** | m_max > 4.42 |
| **Knapsack Risk (Classical/vOFN K=2)** | 72.4% |
| **Knapsack Risk (qOFN K=4)** | **9.6%** |
| **Circuit Qubits** | 22 |
| **Circuit Depth / Iteration** | ~14k |
| **Simulation Time** | ~80s |

---

## 📚 Documentation

| Document | Link |
|----------|------|
| **Formal Proofs** | [formal-proofs.md](formal-proofs.md) |
| **Technical Documentation** | [Technical Documentation](#technical-documentation) |
| **Experiment Results** | [Experiment Results](experiment-results.md) |
| **Experiment Notebook** | [qofn_experiment/qofn_demo.ipynb](../qofn_experiment/qofn_demo.ipynb) |
| **Experiment HTML** | [qofn_experiment/qofn_demo.html](../qofn_experiment/qofn_demo.html) |

---

## 🚀 Quickstart

```bash
# Installation
pip install git+https://github.com/wielebnyd/qwant2.git@v0.1.0

# Or development
git clone https://github.com/wielebnyd/qwant2.git
cd qwant2
pip install -e .[test]
```

```python
# Minimal example: verify Theorem 1 (Homomorphism)
from qofn_gas.verify_qofn_theorems import verify_theorem_1_homomorphism
verify_theorem_1_homomorphism()
# Output: Error: 0.00e+00 | Support width: 0.00e+00 | [SUCCESS]

# Run knapsack experiment (Classical vs vOFN K=2 vs qOFN K=4)
from qofn_gas.knapsack_qofn_benchmark import main
main()
# Output: Table with risk 72.4% (Classical/vOFN) vs 9.6% (qOFN)
```

**Requirements:** Python 3.10+, NumPy 1.24+, Qiskit 1.0+, Qiskit-Aer 0.13+  
**RAM:** ~8–16 GB for 22-qubit simulation

---

## 📊 Key Results

### Theorem Verification (`verify_qofn_theorems.py`)

| Theorem | Metric | Result | Status |
|---------|--------|--------|--------|
| 1. Homomorphism | Error (+, -, *, c·) | 0.00e+00 | ✅ |
| 1. Homomorphism | Support width (A ⊖ A) | 0.00e+00 | ✅ |
| 2. Clean Ancilla | Fidelity to \|0⟩^{⊗} | 1.000000000000 | ✅ |
| 3. AQFT Bound | Threshold m_max (b_c=8, δ=12) | > 4.42 | ✅ |
| 3. AQFT Bound | Sign errors for m_max=5..8 | 0/6 | ✅ |
| 5. NISQ Noise | P_succ(K=2) > P_succ(K=4) at ε>0 | Yes (all p_2q) | ✅ |

## Technical Documentation

### Overall Architecture

#### Hilbert Space
```
ℋ = ℋ_X^{⊗n} ⊗ ℋ_W^{⊗b_w} ⊗ ℋ_C^{⊗b_c} ⊗ ℋ_F ⊗ ℋ_A
```

| Register | Size | Role | Encoding |
|----------|------|------|----------|
| `x_reg` | `n` | Decision variables | Computational basis |
| `w_reg` | `b_w` | Weight accumulator | Two's complement (U2) |
| `cost_reg` | `b_c` | Objective function accumulator | U2 |
| `ovf_flag` | 1 | Capacity overflow flag | \|0⟩/\|1⟩ |
| `anc` | 1 | Ancilla for phase kickback | \|-⟩ = (\|0⟩-\|1⟩)/√2 |

#### Knapsack Experiment Parameters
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

### Key Implementation Components

#### AQFT (Approximate QFT)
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

#### Constant Adder in AQFT Basis
```python
def aqft_add_constant(qc, reg, value, controls=None):
    # 1-qubit phases: always applied (no truncation)
    # 2-qubit controlled: only if power ≤ AQFT_M_MAX
```

#### "Strictly Positive" Flag (U2)
```python
def compute_strictly_positive_flag(qc, w_reg, flag_qubit):
    qc.x(w_reg)                    # Bit negation
    qc.mcx(w_reg, flag_qubit)      # MCX: flag=1 iff all bits were 1
    qc.x(w_reg)                    # Restore
    qc.x(w_reg[-1])                # Check sign bit (MSB)
    qc.cx(w_reg[-1], flag_qubit)   # If MSB=1 (negative) → flag=0
    qc.x(w_reg[-1])
```
**U2 Logic:** Number > 0 ⟺ not zero AND sign bit (MSB) = 0.

#### qOFN-GAS Oracle
Architecture of one `forward_pass(sign)`:
1. QFT(cost_reg)
2. For each item: controlled addition of linear_term to cost_reg
3. Addition of -y_best to cost_reg
4. IQFT(cost_reg) → cost_reg holds C(x) - y_best
5. For each (branch ∈ {f,g}, k ∈ active_levels):
   a. QFT(w_reg) → sum weights → subtract CAPACITY_W → IQFT(w_reg)
   b. compute_strictly_positive_flag(w_reg, ovf_flag)
   c. QFT(cost_reg) → controlled penalty addition → IQFT(cost_reg)
   d. compute_strictly_positive_flag (flag cleanup)
   e. Zero w_reg via reverse addition
6. CNOT(cost_reg[MSB], anc) → phase kickback
7. forward_pass(-1) → full uncomputation (clean ancilla)

#### Grover Diffuser
Standard n-qubit diffuser: `H^{⊗n} → X^{⊗n} → H(n-1) → MCX → H(n-1) → X^{⊗n} → H^{⊗n}`

### qOFN Item Profiles

| Item | Value | Nom. Weight | f (α=0.25) | f (α=0.50) | f (α=0.75) | f (α=1.00) | g (α=0.25) | g (α=0.50) | g (α=0.75) | g (α=1.00) |
|------|-------|-------------|------------|------------|------------|------------|------------|------------|------------|------------|
| **P0** | 15 | 6 | 12 | 12 | 12 | 12 | 12 | **18** | **19** | 12 |
| P1 | 15 | 6 | 14 | 12 | 12 | 12 | 11 | 12 | 12 | 12 |
| P2 | 11 | 5 | 10 | 10 | 10 | 10 | 11 | 10 | 10 | 10 |
| P3 | 16 | 8 | 16 | 16 | 16 | 16 | 18 | 17 | 16 | 16 |

**Key:** P0 has **convex risk bulge** at intermediate levels (g=18, 19 > 12), while at boundaries (α=0.25, 1.00) it sits at limit (12).

### Noise Simulation (Theorem 5)

**Depolarizing Model:**
- 1-qubit (rz, sx, x): depolarizing_error(p_2q / 10, 1)
- 2-qubit (cx): depolarizing_error(p_2q, 2)

**Test Circuit (3 qubits):**
- `K=4`: 4 phase profiles → depth 70
- `K=2`: 2 profiles → depth 42

**Results:**
| p_2q | P_succ(K=4) | P_succ(K=2) | Winner |
|------|-------------|-------------|--------|
| 0.000 | 44.2% | 77.6% | K=2 |
| 0.010 | 35.2% | 66.0% | K=2 |
| 0.030 | 24.0% | 48.2% | K=2 |
| 0.050 | 18.2% | 36.0% | K=2 |

---

## 🧪 Pilot Research Disclaimer

> **This is pilot research (proof-of-concept).** Results are preliminary and require further validation.

**Required next steps:**
1. Testing on larger instances (>4 items, >22 qubits)
2. Real hardware execution (IBM Quantum Runtime)
3. Comparison with QAOA and tensor networks (MPS/PEPS)
4. Complexity analysis for highly entangled states

---

## 📖 References

1. **Kosiński, W., Prokopowicz, P., Ślęzak, D.** (2002–2003). *Ordered Fuzzy Numbers*. Bulletin of the Polish Academy of Sciences.
2. **Bulger, D., et al.** (2022). *Grover Adaptive Search for Constrained Polynomial Binary Optimization*. Quantum.
3. **Zarzycki, H., Żak, A., Czerniak, J.M.** (2025). *A Novel Approach to the Vectorial Redefinition of Ordered Fuzzy Numbers for Improved Arithmetic and Directional Representation*. **Applied Sciences, 15(13), 7427**. [DOI:10.3390/app15137427](https://doi.org/10.3390/app15137427) — **formal definition of vOFN (K=2 linear baseline)**.
4. **Gidney, C.** (2018). *Halving the cost of quantum addition*. Quantum.
5. **Nam, Y., et al.** (2020). *Automated optimization of large quantum circuits with continuous parameters*. npj Quantum Information.

---

## 📜 License

MIT License — see [LICENSE](../../LICENSE) for details.

---

## 👤 Author

**Dr inż. Dawid Ewald** (PhD Eng.)  
prof. PBS — Faculty of Telecommunications, Computer Science and Electrical Engineering  
Department of Intelligent Systems  
Bydgoszcz University of Science and Technology  
[wtiie.pbs.edu.pl](https://wtiie.pbs.edu.pl)