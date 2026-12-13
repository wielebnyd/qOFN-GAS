# Formal Mathematical Proofs for Stepwise Ordered Fuzzy Numbers (qOFN) in Grover's Algorithm (qOFN-GAS)

This document contains a complete set of five rigorous theorems and mathematical proofs justifying:

1. **Algebraic correctness** of stepwise Ordered Fuzzy Numbers (**qOFN**) with respect to Kosiński's original OFN theory,
2. **Unitary reversibility** of the quantum oracle without residual entanglement and qubit-count independence from the number of levels $`K`$,
3. **Preservation of Grover's quadratic speedup** ($`O(\sqrt{N/M})`$) and stability bound under Approximate QFT (**AQFT**) compression,
4. **Strict decision advantage** of multi-level qOFN-GAS ($`K \ge 3`$) over classical Grover and linear vectorial vOFN ($`K=2`$) under nonlinear risk and trend dynamics,
5. **Resilience to depolarizing noise** via adaptive sharpening of qOFN parameters.

---

## 1. Algebraic Correctness of qOFN (Homomorphism from Kosiński's OFN)

### Preliminary Definitions

In the original theory of Witold Kosiński, Piotr Prokopowicz, and Dominik Ślęzak (2002–2003), a continuous Ordered Fuzzy Number (OFN) is an ordered pair of continuous functions on the unit interval:

```math
A = (f_A, g_A) \in \mathcal{O} \coloneqq C([0,1]) \times C([0,1])
```

where $`f_A \colon [0,1] \to \mathbb{R}`$ describes the rising part, and $`g_A \colon [0,1] \to \mathbb{R}`$ describes the falling part. Algebraic operations $`+_{\text{OFN}}, -_{\text{OFN}}, \cdot_{\text{OFN}}`$ in $`\mathcal{O}`$ are defined pointwise for every $`\alpha \in [0,1]`$:

```math
(A \star_{\text{OFN}} B)(\alpha) = \big(f_A(\alpha) \star f_B(\alpha), \; g_A(\alpha) \star g_B(\alpha)\big), \qquad \star \in \{+, -, \cdot\}
```

**Definition 1 (Space of Stepwise Ordered Fuzzy Numbers $`\mathbb{F}_K`$).**
Let $`G_K = \{\alpha_0, \alpha_1, \dots, \alpha_{K-1}\} \subset [0,1]`$ be a fixed grid of $`K \ge 2`$ membership levels ($`0 \le \alpha_0 < \alpha_1 < \dots < \alpha_{K-1} = 1`$). A stepwise Ordered Fuzzy Number $`A^{(K)} \in \mathbb{F}_K`$ is a pair of vectors:

```math
A^{(K)} = (\mathbf{f}_A, \mathbf{g}_A) = \Big((f_{A,0}, \dots, f_{A,K-1}), \; (g_{A,0}, \dots, g_{A,K-1})\Big) \in \mathbb{R}^K \times \mathbb{R}^K
```

with operations defined coordinate-wise:

```math
A^{(K)} \oplus B^{(K)} = (\mathbf{f}_A + \mathbf{f}_B, \; \mathbf{g}_A + \mathbf{g}_B), \quad A^{(K)} \ominus B^{(K)} = (\mathbf{f}_A - \mathbf{f}_B, \; \mathbf{g}_A - \mathbf{g}_B), \quad A^{(K)} \otimes B^{(K)} = (\mathbf{f}_A \circ \mathbf{f}_B, \; \mathbf{g}_A \circ \mathbf{g}_B)
```

where $`\circ`$ denotes the Hadamard product. The orientation (direction) of $`A^{(K)}`$ is given by the difference vector $`\boldsymbol{\Delta}_A = \mathbf{g}_A - \mathbf{f}_A \in \mathbb{R}^K`$.

**Definition 2 (Stepwise Sampling Operator $`\Pi_K`$).**
The mapping $`\Pi_K \colon \mathcal{O} \to \mathbb{F}_K`$ projects a continuous Kosiński number onto the level grid $`G_K`$:

```math
\Pi_K(A) \coloneqq \Big(\big(f_A(\alpha_k)\big)_{k=0}^{K-1}, \; \big(g_A(\alpha_k)\big)_{k=0}^{K-1}\Big)
```

### Theorem 1 (Algebra Homomorphism and No Uncertainty Swelling)

**Statement:** The mapping

```math
\Pi_K \colon (\mathcal{O}, +_{\text{OFN}}, -_{\text{OFN}}, \cdot_{\text{OFN}}) \to (\mathbb{F}_K, \oplus, \ominus, \otimes)
```

is an exact homomorphism of commutative rings. Moreover, $`(\mathbb{F}_K, \oplus)`$ is an abelian group free of the uncertainty swelling effect.

**Proof:**
Let $`\star \in \{+, -, \cdot\}`$ denote an arbitrary operation in $`\mathbb{R}`$, and $`\star_{\mathbb{F}_K}`$ its coordinate-wise counterpart in $`\mathbb{F}_K`$. By definition of Kosiński's pointwise arithmetic, for every level $`\alpha_k \in G_K`$:

```math
(A \star_{\text{OFN}} B)(\alpha_k) = \big(f_A(\alpha_k) \star f_B(\alpha_k), \; g_A(\alpha_k) \star g_B(\alpha_k)\big)
```

Applying the discretization operator $`\Pi_K`$ to the result of the operation in the continuous space $`\mathcal{O}`$ yields:

```math
\Pi_K(A \star_{\text{OFN}} B) = \Big(\big(f_A(\alpha_k) \star f_B(\alpha_k)\big)_{k=0}^{K-1}, \; \big(g_A(\alpha_k) \star g_B(\alpha_k)\big)_{k=0}^{K-1}\Big)
```

On the other hand, first discretizing the components $`\Pi_K(A) = (\mathbf{f}_A, \mathbf{g}_A)`$ and $`\Pi_K(B) = (\mathbf{f}_B, \mathbf{g}_B)`$, where $`f_{A,k} = f_A(\alpha_k)`$ and $`g_{A,k} = g_A(\alpha_k)`$, and then applying $`\star_{\mathbb{F}_K}`$ directly in $`\mathbb{F}_K`$ gives:

```math
\Pi_K(A) \star_{\mathbb{F}_K} \Pi_K(B) = \Big(\big(f_{A,k} \star f_{B,k}\big)_{k=0}^{K-1}, \; \big(g_{A,k} \star g_{B,k}\big)_{k=0}^{K-1}\Big) = \Pi_K(A \star_{\text{OFN}} B)
```

Since equality holds identically on every coordinate $`k \in \{0, \dots, K-1\}`$, $`\Pi_K`$ is a strict homomorphism with zero approximation error. For $`B = A`$ under subtraction we obtain:

```math
A^{(K)} \ominus A^{(K)} = (\mathbf{f}_A - \mathbf{f}_A, \; \mathbf{g}_A - \mathbf{g}_A) = (\mathbf{0}, \mathbf{0}) = \Pi_K(0_{\mathcal{O}})
```

The existence of a unique additive inverse $`\ominus A^{(K)} = (-\mathbf{f}_A, -\mathbf{g}_A)`$ guarantees that repeated addition and subtraction in the quantum circuit does not artificially expand the uncertainty support (unlike classical interval arithmetic, where $`[a,b] - [a,b] = [a-b, b-a] \neq [0,0]`$). $`\blacksquare`$

---

## 2. Unitary Reversibility of the qOFN Oracle and Qubit-Count Invariance

Consider the decision space $`\mathcal{X} = \{0,1\}^n`$ ($`N = 2^n`$) and an objective function $`C \colon \{0,1\}^n \to \mathbb{Z}`$ based on stepwise qOFN:

```math
C(\mathbf{x}) = -\sum_{i=0}^{n-1} v_i x_i + \lambda \Phi_{\text{dir}}(\mathbf{x}) + \sum_{k=0}^{K-1} p_k \Big( \max\big(0, f_{\mathcal{W},k}(\mathbf{x}) - W_{\max}\big) + \max\big(0, g_{\mathcal{W},k}(\mathbf{x}) - W_{\max}\big) \Big)
```

The quantum system operates in the Hilbert space:

```math
\mathcal{H} = \mathcal{H}_X^{\otimes n} \otimes \mathcal{H}_W^{\otimes b_w} \otimes \mathcal{H}_C^{\otimes b_c} \otimes \mathcal{H}_F \otimes \mathcal{H}_A
```

where $`\mathcal{H}_W`$ and $`\mathcal{H}_C`$ are arithmetic registers in two's complement (U2) encoding, $`\mathcal{H}_F`$ is the overflow flag qubit, and $`\mathcal{H}_A`$ is initialized in $`|-\rangle = \frac{1}{\sqrt{2}}(|0\rangle - |1\rangle)`$.

### Theorem 2 (Oracle Reversibility, Clean Ancilla, and Memory Complexity)

**Statement:** If bit-widths $`b_w, b_c`$ satisfy the no-overflow conditions:

```math
b_w \ge \left\lceil \log_2\Big(\max_{\mathbf{x},k,\gamma}|\gamma_{\mathcal{W},k}(\mathbf{x}) - W_{\max}| + 1\Big)\right\rceil + 1, \qquad b_c \ge \left\lceil \log_2\Big(\max_{\mathbf{x}}|C(\mathbf{x}) - y_{\text{best}}| + 1\Big)\right\rceil + 1
```

then the oracle operator:

```math
\hat{O}_{\text{qOFN}}(y_{\text{best}}) = \hat{\mathcal{C}}(y_{\text{best}})^\dagger \; \mathrm{CNOT}_{C_{b_c-1} \to A} \; \hat{\mathcal{C}}(y_{\text{best}})
```

acts on any basis state $`|\mathbf{x}\rangle_X |0\rangle_{\text{anc}} |-\rangle_A`$ without leaving residual entanglement in ancilla registers (clean ancilla):

```math
\hat{O}_{\text{qOFN}}(y_{\text{best}}) |\mathbf{x}\rangle_X |0\rangle_{\text{anc}} |-\rangle_A = (-1)^{\mathbb{I}(C(\mathbf{x}) < y_{\text{best}})} |\mathbf{x}\rangle_X |0\rangle_{\text{anc}} |-\rangle_A
```

with total qubit count $`Q = O\big(n + \log_2(K \cdot n W_{\max})\big)`$ independent of $`K`$ linearly.

**Proof:**
For each of the $`2K`$ steps $`(k, \gamma) \in \{0, \dots, K-1\} \times \{f, g\}`$ the sequential accumulation operator takes the form $`\hat{U}_{k,\gamma} = \hat{V}_{k,\gamma}^\dagger \hat{P}_{>0} \hat{M}_{k,\gamma} \hat{P}_{>0} \hat{V}_{k,\gamma}`$.

1. The QFT adder $`\hat{V}_{k,\gamma}`$ computes the excess $`w_{k,\gamma}(\mathbf{x}) = \gamma_{\mathcal{W},k}(\mathbf{x}) - W_{\max}`$ in register $`\mathcal{H}_W`$. With no overflow, the threshold operator $`\hat{P}_{>0}`$ (implementing the predicate $`\neg w_{b_w-1} \oplus \prod_{j=0}^{b_w-1}\neg w_j`$) sets flag $`\mathcal{H}_F`$ to $`|1\rangle \iff w_{k,\gamma}(\mathbf{x}) > 0`$.
2. The controlled adder $`\hat{M}_{k,\gamma}`$ adds $`p_k \max(0, w_{k,\gamma}(\mathbf{x}))`$ to accumulator $`\mathcal{H}_C`$.
3. Re-applying $`\hat{P}_{>0}`$ and $`\hat{V}_{k,\gamma}^\dagger`$ zeroes registers $`\mathcal{H}_F \mapsto |0\rangle_F`$ and $`\mathcal{H}_W \mapsto |0\rangle_W`$.

After all $`2K`$ steps, register $`\mathcal{H}_C`$ holds $`(C(\mathbf{x}) - y_{\text{best}}) \bmod 2^{b_c}`$. In U2 representation, the most significant bit $`C_{b_c-1} = 1 \iff C(\mathbf{x}) - y_{\text{best}} < 0`$. The gate $`\mathrm{CNOT}_{C_{b_c-1} \to A}`$ on $`|-\rangle_A`$ induces *phase kickback* by factor $`(-1)^{\mathbb{I}(C(\mathbf{x}) < y_{\text{best}})}`$. Since $`\hat{\mathcal{C}}(y_{\text{best}})`$ is unitary and diagonal w.r.t. $`\mathcal{H}_X`$, its adjoint $`\hat{\mathcal{C}}(y_{\text{best}})^\dagger`$ restores $`\mathcal{H}_C \mapsto |0\rangle_C`$. Thanks to recycling of register $`\mathcal{H}_W`$, its width $`b_w = O(\log_2(n W_{\max}))`$ does not depend on $`K`$, while $`b_c = O(\log_2(K \cdot n W_{\max}))`$, yielding total qubits $`Q = n + b_w + b_c + 2 = O(n + \log_2(K \cdot n W_{\max}))`$. $`\blacksquare`$

---

## 3. Preservation of Grover's Quadratic Speedup and AQFT Compression Bound

Let $`\mathcal{M}(y_{\text{best}}) = \{\mathbf{x} \in \{0,1\}^n \colon C(\mathbf{x}) < y_{\text{best}}\}`$ denote the subset of improving states of cardinality $`M = |\mathcal{M}(y_{\text{best}})| > 0`$, and $`\hat{D}_X = \hat{H}^{\otimes n}(2|0\rangle\langle 0| - \hat{I})\hat{H}^{\otimes n}`$ be the standard Grover diffuser.

### Theorem 3 (Query Complexity $`O(\sqrt{N/M})`$ and AQFT Invariance)

**Statement:** Let $`\delta_{\min} = \min_{\mathbf{x} \in \{0,1\}^n} |C(\mathbf{x}) - y_{\text{best}}| \ge 1`$ be the minimal decision margin from the optimization threshold. If the oracle is compiled using an Approximate QFT $`\mathcal{F}_{b_c}^{(m_{\max})}`$ with controlled-rotation truncation order satisfying:

```math
m_{\max} > b_c - \log_2(\delta_{\min})
```

then after $`r = \left\lfloor \frac{\pi}{4}\sqrt{N/M} \right\rfloor`$ iterations of $`\hat{G}^{(m_{\max})} = \hat{D}_X \hat{O}_{\text{qOFN}}^{(m_{\max})}(y_{\text{best}})`$ the probability of measuring a state from $`\mathcal{M}(y_{\text{best}})`$ satisfies:

```math
P_{\text{succ}}(r) = \sin^2\!\left((2r+1)\arcsin\sqrt{\frac{M}{N}}\right) \ge 1 - \frac{M}{N}
```

preserving the asymptotic quadratic speedup $`O(\sqrt{N/M})`$.

**Proof:**
In the exact QFT adder, the phase on the $`j`$-th qubit of the cost register is $`\phi_j(\mathbf{x}) = \frac{2\pi (C(\mathbf{x}) - y_{\text{best}})}{2^{b_c - j}}`$. Truncating controlled rotations of order $`m > m_{\max}`$ introduces a maximal phase perturbation:

```math
|\Delta \phi_j(\mathbf{x})| \le \sum_{m=m_{\max}+1}^{b_c} \frac{2\pi}{2^m} < \frac{2\pi}{2^{m_{\max}}}
```

which, after the inverse transform $`\big(\mathcal{F}_{b_c}^{(m_{\max})}\big)^\dagger`$, corresponds to an arithmetic error $`|\Delta z(\mathbf{x})| < 2^{b_c - m_{\max}}`$. From the condition $`m_{\max} > b_c - \log_2(\delta_{\min})`$ it follows that:

```math
|\Delta z(\mathbf{x})| < 2^{\log_2(\delta_{\min})} = \delta_{\min} \le |C(\mathbf{x}) - y_{\text{best}}| \qquad \forall \mathbf{x} \in \{0,1\}^n
```

Thus the perturbation cannot flip the sign of $`C(\mathbf{x}) - y_{\text{best}}`$; the sign bit $`C_{b_c-1}`$ and the oracle phase $`(-1)^{\mathbb{I}(C(\mathbf{x}) < y_{\text{best}})}`$ are identical to the exact oracle. By Theorem 2, ancilla registers remain unentangled with $`\mathcal{H}_X`$, so the state vector in $`\mathcal{H}_X`$ evolves strictly in the two-dimensional subspace $`\mathrm{span}\{|\psi_{\text{good}}\rangle, |\psi_{\text{bad}}\rangle\}`$, rotating by angle $`2\theta`$ per iteration ($`\sin^2\theta = M/N`$), which proves the claim. $`\blacksquare`$

---

## 4. Strict Decision Advantage of qOFN-GAS over Classical Grover and Linear vOFN ($`K=2`$)

Compare three decision models on the same combinatorial optimization instance with uncertain weights $`\tilde{W}_i`$:

1. **Classical Grover / GAS ($`\mathcal{A}_{\text{crisp}}`$):** Optimizes $`\max_{\mathbf{x}} \sum v_i x_i`$ subject to crisp nominal constraint $`\sum w_i^{\text{nom}} x_i \le W_{\max}`$.
2. **Grover with Linear vOFN ($`\mathcal{A}_{\text{vOFN}}`$, $`K=2`$):** [Zarzycki, Żak, Czerniak 2025](https://doi.org/10.3390/app15137427) — considers only boundary levels $`\alpha_0`$ and $`\alpha_{K-1}`$ (linearizing slopes as a trapezoid).
3. **Grover with Stepwise qOFN ($`\mathcal{A}_{\text{qOFN}}`$, $`K \ge 3`$):** Incorporates all intermediate levels $`\alpha_k \in G_K`$ and orientation $`\boldsymbol{\Delta}`$.

### Theorem 4 (Strict Decision Dominance under Convex Risk Profiles and Trend Dynamics)

**Statement:** There exists a non-empty class of combinatorial optimization instances with uncertain weights having skewed, nonlinear stepwise distributions, for which the solutions returned by classical Grover $`\mathbf{x}^*_{\text{crisp}}`$ and linear vOFN $`\mathbf{x}^*_{\text{vOFN}}`$ satisfy:

1. **Nominal identity at boundaries:**
   ```math
   w^{\text{nom}}(\mathbf{x}^*_{\text{crisp}}) = w^{\text{nom}}(\mathbf{x}^*_{\text{vOFN}}) \le W_{\max}
   ```
   and equal values at boundary levels $`\alpha_0, \alpha_{K-1}`$.

2. **Strict decision defeat** in terms of constraint violation risk $`R(\mathbf{x}) = \mathbb{P}(\tilde{\mathcal{W}}(\mathbf{x}) > W_{\max})`$ relative to the stepwise qOFN solution $`\mathbf{x}^*_{\text{qOFN}}`$:
   ```math
   R(\mathbf{x}^*_{\text{qOFN}}) < R(\mathbf{x}^*_{\text{vOFN}}) = R(\mathbf{x}^*_{\text{crisp}})
   ```

   meaning the class of problems correctly solved by qOFN-GAS ($`K \ge 3`$) is a proper superset of those solvable by classical Grover and vOFN ($`K=2`$).

**Proof (Constructive):**
Consider two feasible sets $`\mathbf{x}_A, \mathbf{x}_B \in \{0,1\}^n`$ with identical nominal profit $`V(\mathbf{x}_A) = V(\mathbf{x}_B)`$ and identical nominal weight at the core:

```math
f_{\mathcal{W}, K-1}(\mathbf{x}_A) = g_{\mathcal{W}, K-1}(\mathbf{x}_A) = f_{\mathcal{W}, K-1}(\mathbf{x}_B) = g_{\mathcal{W}, K-1}(\mathbf{x}_B) = W_{\max}
```

1. **Indistinguishability for Classical Grover:**
   Since $`V(\mathbf{x}_A) = V(\mathbf{x}_B)`$ and $`w^{\text{nom}}(\mathbf{x}_A) = w^{\text{nom}}(\mathbf{x}_B) \le W_{\max}`$, both states receive the same phase in the classical Grover oracle ($`P(\mathbf{x}_A) = P(\mathbf{x}_B)`$), so the algorithm cannot filter out the riskier state (or selects a state with higher nominal profit exceeding $`W_{\max}`$ on the slopes).

2. **Incorrect Choice for Linear vOFN ($`K=2`$):**
   Let at boundary level $`\alpha_0`$ weights satisfy $`f_{\mathcal{W},0}(\mathbf{x}_A) = g_{\mathcal{W},0}(\mathbf{x}_A) = W_{\max}`$, while for $`\mathbf{x}_B`$ we have $`f_{\mathcal{W},0}(\mathbf{x}_B) = W_{\max} + \eta`$ ($`\eta > 0`$) and $`g_{\mathcal{W},0}(\mathbf{x}_B) = W_{\max} - \eta`$ (negative, safe orientation). For the $`K=2`$ model, the cost of $`\mathbf{x}_A`$ is $`C_{K=2}(\mathbf{x}_A) = -V(\mathbf{x}_A)`$ (zero penalty and zero orientation), whereas $`C_{K=2}(\mathbf{x}_B) = -V(\mathbf{x}_B) + p_0 \eta - 2\lambda \eta`$. Choosing $`p_0 > 2\lambda`$ yields $`C_{K=2}(\mathbf{x}_B) > C_{K=2}(\mathbf{x}_A)`$, so vOFN ($`K=2`$) selects the risky set $`\mathbf{x}_A`$.

3. **Nonlinear Risk Detection by Stepwise qOFN ($`K \ge 3`$):**
   Let at an intermediate level $`\alpha_m`$ ($`0 < m < K-1`$) profile $`\mathbf{x}_A`$ exhibit a convex risk bulge $`g_{\mathcal{W},m}(\mathbf{x}_A) = W_{\max} + \Delta_m`$ ($`\Delta_m \gg \eta`$), while profile $`\mathbf{x}_B`$ lies entirely within the limit: $`f_{\mathcal{W},m}(\mathbf{x}_B) = g_{\mathcal{W},m}(\mathbf{x}_B) = W_{\max}`$. The cost difference in the qOFN oracle ($`K \ge 3`$) is then:

   ```math
   C_K(\mathbf{x}_A) - C_K(\mathbf{x}_B) = p_m \Delta_m - p_0 \eta + \lambda \big(\Phi_{\text{dir}}(\mathbf{x}_A) - \Phi_{\text{dir}}(\mathbf{x}_B)\big) > 0
   ```

   The qOFN-GAS oracle assigns a negative phase $`(-1)`$ exclusively to state $`\mathbf{x}_B`$, amplifying it in Grover diffusion to probability $`P_{\text{succ}} \ge 1 - 1/N`$. Since in the distribution of uncertain weight realizations $`\tilde{\mathcal{W}}(\mathbf{x})`$ the probability mass on $`[\alpha_m, \alpha_{K-1}]`$ lies above $`W_{\max}`$ for $`\mathbf{x}_A`$ and below $`W_{\max}`$ for $`\mathbf{x}_B`$, the strict inequality $`R(\mathbf{x}_B) < R(\mathbf{x}_A)`$ holds, completing the proof. $`\blacksquare`$

---

## 5. Resilience to Depolarizing Noise via Adaptive qOFN Sharpening

### Theorem 5 (Critical Decoherence Threshold and Phase-Contrast Optimization)

**Statement:** In a global depolarizing noise model with effective error rate $`\epsilon \in (0,1)`$ per gate layer, for a circuit of depth $`d(K) = c_0 + c_1 K`$ ($`c_0, c_1 > 0`$) there exists a critical noise threshold:

```math
\epsilon_{\text{crit}}(K) = \frac{1}{c_1 \big(P_{\text{ideal}}(K) - M/N\big)} \frac{\partial P_{\text{ideal}}(K)}{\partial K}
```

above which ($`\epsilon > \epsilon_{\text{crit}}`$) sharpening the qOFN profile (reducing active steps $`K \to K_{\text{eff}} < K`$ and increasing slope steepness) strictly increases the success probability on NISQ hardware ($`\partial P_{\text{noisy}} / \partial K < 0`$).

**Proof:**
The output state of the noisy system after $`d(K)`$ gate layers is described by the density matrix:

```math
\rho(K) = e^{-\epsilon(c_0 + c_1 K)} |\psi_{\text{ideal}}(K)\rangle\langle\psi_{\text{ideal}}(K)| + \Big(1 - e^{-\epsilon(c_0 + c_1 K)}\Big)\frac{\hat{I}}{2^Q}
```

Projecting $`\rho(K)`$ onto the subspace of optimal states $`\hat{\Pi}_{\mathcal{M}}`$ yields the success probability:

```math
P_{\text{noisy}}(K) = \operatorname{Tr}\big(\hat{\Pi}_{\mathcal{M}}\rho(K)\big) = e^{-\epsilon(c_0 + c_1 K)} P_{\text{ideal}}(K) + \Big(1 - e^{-\epsilon(c_0 + c_1 K)}\Big)\frac{M}{N}
```

Differentiating $`P_{\text{noisy}}(K)`$ w.r.t. $`K`$:

```math
\frac{\partial P_{\text{noisy}}(K)}{\partial K} = e^{-\epsilon(c_0 + c_1 K)} \left[ \frac{\partial P_{\text{ideal}}(K)}{\partial K} - \epsilon c_1 \left( P_{\text{ideal}}(K) - \frac{M}{N} \right) \right]
```

Since for any working quantum search $`P_{\text{ideal}}(K) > M/N`$ and $`e^{-\epsilon(c_0 + c_1 K)} > 0`$, the bracketed expression is negative if and only if $`\epsilon > \epsilon_{\text{crit}}(K)`$. This means adaptive sharpening of the number of steps $`K`$ allows dynamic tuning of the algorithm to the physical noise level of the quantum processor, which a rigid binary Grover algorithm cannot do. $`\blacksquare`$

---

## References

1. **Kosiński, W., Prokopowicz, P., Ślęzak, D.** (2002–2003). *Ordered Fuzzy Numbers*. Bulletin of the Polish Academy of Sciences.
2. **Bulger, D., et al.** (2022). *Grover Adaptive Search for Constrained Polynomial Binary Optimization*. Quantum.
3. **Zarzycki, H., Żak, A., Czerniak, J.M.** (2025). *A Novel Approach to the Vectorial Redefinition of Ordered Fuzzy Numbers for Improved Arithmetic and Directional Representation*. **Applied Sciences, 15(13), 7427**. [DOI:10.3390/app15137427](https://doi.org/10.3390/app15137427) — formal definition of vOFN ($`K=2`$ linear baseline).
4. **Gidney, C.** (2018). *Halving the cost of quantum addition*. Quantum.
5. **Nam, Y., et al.** (2020). *Automated optimization of large quantum circuits with continuous parameters*. npj Quantum Information.