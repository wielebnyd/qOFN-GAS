# Formal proofs for stepwise Ordered Fuzzy Numbers (qOFN) in Grover Adaptive Search

This document proves five statements and gives the range of each:

1. sampling OFN at K levels preserves the algebra exactly;
2. the oracle is reversible and leaves the work registers clean;
3. Grover success probability, and a bound on the error caused by truncating the AQFT;
4. what feasibility on the α grid guarantees under a common risk factor, and when K≥3 helps;
5. the noise level above which a shallower circuit wins.

Theorems 3, 4 and 5 replace the versions published in release 1.0.0; each section says what was withdrawn and why.

qOFN has the same number space and operations as the Step Ordered Fuzzy Numbers (SOFN) of Kosiński and co-authors [7, 8]; the results below concern their use in a Grover oracle.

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

### Theorem 1 (Algebra Homomorphism and Exact Subtraction)

**Statement:** The mapping

```math
\Pi_K \colon (\mathcal{O}, +_{\text{OFN}}, -_{\text{OFN}}, \cdot_{\text{OFN}}) \to (\mathbb{F}_K, \oplus, \ominus, \otimes)
```

is an exact homomorphism of commutative rings. Moreover, $`(\mathbb{F}_K, \oplus)`$ is an abelian group, so $`A^{(K)} \ominus A^{(K)} = \mathbf{0}`$ and $`(A^{(K)} \oplus B^{(K)}) \ominus B^{(K)} = A^{(K)}`$.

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

The existence of a unique additive inverse $`\ominus A^{(K)} = (-\mathbf{f}_A, -\mathbf{g}_A)`$ guarantees that subtracting a previously added term restores the previous value exactly (unlike interval arithmetic, where $`[a,b] - [a,b] = [a-b, b-a] \neq [0,0]`$ for $`a < b`$). $`\blacksquare`$

**Range.** This does not mean that subtracting different numbers never widens the result: for opposite orientations the difference is as wide as in interval arithmetic. Theorem 2 of the formal theory of qOFN [9] gives the exact formula.

---

## 2. Unitary reversibility of the qOFN oracle and qubit count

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

with total qubit count $`Q = O\big(n + \log_2(K \cdot n W_{\max})\big)`$, so it grows only logarithmically with $`K`$.

**Proof:**
For each of the $`2K`$ steps $`(k, \gamma) \in \{0, \dots, K-1\} \times \{f, g\}`$ the sequential accumulation operator takes the form $`\hat{U}_{k,\gamma} = \hat{V}_{k,\gamma}^\dagger \hat{P}_{>0} \hat{M}_{k,\gamma} \hat{P}_{>0} \hat{V}_{k,\gamma}`$.

1. The QFT adder $`\hat{V}_{k,\gamma}`$ computes the excess $`w_{k,\gamma}(\mathbf{x}) = \gamma_{\mathcal{W},k}(\mathbf{x}) - W_{\max}`$ in register $`\mathcal{H}_W`$. With no overflow, the threshold operator $`\hat{P}_{>0}`$ (implementing the predicate $`\neg w_{b_w-1} \oplus \prod_{j=0}^{b_w-1}\neg w_j`$) sets flag $`\mathcal{H}_F`$ to $`|1\rangle \iff w_{k,\gamma}(\mathbf{x}) > 0`$.
2. The controlled adder $`\hat{M}_{k,\gamma}`$ adds $`p_k \max(0, w_{k,\gamma}(\mathbf{x}))`$ to accumulator $`\mathcal{H}_C`$.
3. Re-applying $`\hat{P}_{>0}`$ and $`\hat{V}_{k,\gamma}^\dagger`$ zeroes registers $`\mathcal{H}_F \mapsto |0\rangle_F`$ and $`\mathcal{H}_W \mapsto |0\rangle_W`$.

After all $`2K`$ steps, register $`\mathcal{H}_C`$ holds $`(C(\mathbf{x}) - y_{\text{best}}) \bmod 2^{b_c}`$. In U2 representation, the most significant bit $`C_{b_c-1} = 1 \iff C(\mathbf{x}) - y_{\text{best}} < 0`$. The gate $`\mathrm{CNOT}_{C_{b_c-1} \to A}`$ on $`|-\rangle_A`$ induces *phase kickback* by factor $`(-1)^{\mathbb{I}(C(\mathbf{x}) < y_{\text{best}})}`$. Since $`\hat{\mathcal{C}}(y_{\text{best}})`$ is unitary and diagonal w.r.t. $`\mathcal{H}_X`$, its adjoint $`\hat{\mathcal{C}}(y_{\text{best}})^\dagger`$ restores $`\mathcal{H}_C \mapsto |0\rangle_C`$. Thanks to recycling of register $`\mathcal{H}_W`$, its width $`b_w = O(\log_2(n W_{\max}))`$ does not depend on $`K`$, while $`b_c = O(\log_2(K \cdot n W_{\max}))`$, yielding total qubits $`Q = n + b_w + b_c + 2 = O(n + \log_2(K \cdot n W_{\max}))`$. $`\blacksquare`$

---

## 3. Grover success probability and AQFT truncation

Let $`M = |\{\mathbf{x} : C(\mathbf{x}) < y_{\text{best}}\}| > 0`$, $`N = 2^n`$ and $`\sin^2\theta = M/N`$.

### Theorem 3 (success probability and truncation error)

**(a)** With the exact oracle and $`r = \lfloor \pi/(4\theta) \rfloor`$ iterations,

```math
P_{\text{succ}}(r) = \sin^2\big((2r+1)\theta\big) \ge 1 - \frac{M}{N}
```

**(b)** Let $`\Phi`$ be the sum of absolute angles of all controlled rotations omitted from one copy of $`\hat{\mathcal{C}}`$. For any number of iterations $`r`$, the success probability $`\tilde P`$ of the truncated circuit satisfies

```math
|\tilde P_{\text{succ}}(r) - P_{\text{succ}}(r)| \le 4 r \Phi
```

**Proof.** (a) The state stays in the plane spanned by the marked and unmarked states and turns by $`2\theta`$ per iteration. The choice of $`r`$ gives $`|(2r+1)\theta - \pi/2| \le \theta`$, so the failure probability is at most $`\sin^2\theta = M/N`$.

(b) Omitting a controlled rotation by $`\varphi`$ changes the operator by at most $`|e^{i\varphi}-1| \le |\varphi|`$ in norm. Errors of unitary products add, so $`\|\tilde{\mathcal{C}} - \mathcal{C}\| \le \Phi`$. The oracle contains $`\mathcal{C}`$ and $`\mathcal{C}^\dagger`$, so its error is at most $`2\Phi`$, and after $`r`$ iterations the state differs by at most $`2r\Phi`$. Probabilities of one outcome for two unit vectors differ by at most twice their distance. $`\blacksquare`$

**Remarks.**

- GAS does not know $`M`$. With a randomly drawn, gradually increased number of iterations the expected number of queries for one improvement is still $`O(\sqrt{N/M})`$ for the exact oracle; this is the known result for Grover search.
- **Withdrawn:** the threshold $`m_{\max} > b_c - \log_2 \delta_{\min}`$. In GAS $`y_{\text{best}}`$ is the cost of a state already found, so $`\delta_{\min} = 0`$. Moreover, a truncated AQFT returns a superposition rather than a shifted number, so the sign is correct only with some probability.
- **Corrected:** $`r = \lfloor \frac{\pi}{4}\sqrt{N/M} \rfloor`$ does not guarantee the bound in (a). For $`N=16, M=9`$ it gives 0.316 instead of at least 0.4375.

---

## 4. Common risk factor: what the α grid guarantees

Let all weights depend on one scenario $`(\gamma, \alpha)`$: branch $`\gamma \in \{f, g\}`$ and level $`\alpha \in [\alpha_0, 1]`$. In the portfolio example the branch is the direction of the interest-rate change and α its size. The total weight in a scenario is

```math
\mathcal{W}_\gamma(\mathbf{x}, \alpha) = \sum_i x_i\, \gamma_i(\alpha)
```

This is exactly OFN addition: same level, same branch. By Theorem 1 the oracle knows $`\mathcal{W}_\gamma(\mathbf{x}, \alpha_k)`$ without error.

### Theorem 4 (grid guarantee)

Let $`\mathcal{W}_\gamma(\mathbf{x}, \alpha_k) \le W_{\max}`$ for every level and both branches, and let $`\Delta`$ be the largest gap between neighbouring levels.

**(a)** If $`\mathcal{W}_\gamma(\mathbf{x}, \cdot)`$ is Lipschitz with constant $`L`$, then for every $`\alpha \in [\alpha_0, 1]`$

```math
\mathcal{W}_\gamma(\mathbf{x}, \alpha) - W_{\max} \le \frac{L\Delta}{2}
```

so an excess of at most $`\varepsilon`$ is guaranteed by a grid with $`\Delta \le 2\varepsilon/L`$.

**(b)** If the profiles are linear between neighbouring levels, the limit is never exceeded: $`R(\mathbf{x}) = 0`$ for any distribution of the common scenario.

**Proof.** (a) The nearest level lies at most $`\Delta/2`$ away, and the function changes by at most $`L\Delta/2`$ over that distance. (b) A linear function on an interval does not exceed the larger of its end values, and these are at most $`W_{\max}`$. $`\blacksquare`$

**Machine verification.** Theorem 4, the sharpness of its constant and the need for a common factor are proved in Rocq as Theorem 5 of the [formal theory of qOFN](https://github.com/wielebnyd/qOFN) [9] (the two documents are numbered independently).

### Proposition 4.1 (K=4 can beat one weight per item)

There is an instance in which the K=4 optimum has zero risk and a higher profit than every zero-risk portfolio obtained by Grover with nominal, mean or worst-case weights at any budget margin, while the K=2 optimum has positive risk.

**Proof.** The five-project instance in `rate_portfolio_benchmark.py`. Enumerating all 32 portfolios gives: K=4 selects A+B (profit 23, risk 0 by Theorem 4(b)); the best zero-risk profit is 14 with nominal weights and 17 with mean or worst-case weights; K=2 selects C+D, which needs 16 against a budget of 13 at +2 pp. The tests in `tests/test_rate_portfolio.py` repeat the enumeration. $`\blacksquare`$

**Range of the result.**

- **Withdrawn:** the claim that problems solved correctly with K≥3 are a proper superset of those solved with K=2 or crisp weights. A peak lying between two levels is invisible to any fixed grid.
- For monotone profiles the worst case lies at an end level, so K=2 is enough.
- With independent risk factors the theorem does not apply, because items may be in different scenarios. Random portfolios show that Grover with mean weights is then better.
- The theorem concerns the decision model. A classical algorithm minimizing the same cost makes the same choice.

---

## 5. When a shallower circuit wins under noise

### Theorem 5 (noise threshold for two circuits)

Let global depolarizing noise act with rate $`\epsilon`$ per layer, so a circuit of depth $`d`$ and ideal success probability $`P`$ gives

```math
P_{\text{noisy}} = e^{-\epsilon d} P + (1 - e^{-\epsilon d})\, b, \qquad b = M/N
```

For circuits with $`d_1 > d_2`$ and $`P_1, P_2 > b`$ the shallower circuit (2) is better if and only if

```math
\epsilon > \epsilon^* = \frac{1}{d_1 - d_2} \ln \frac{P_1 - b}{P_2 - b}
```

**Proof.** The inequality $`e^{-\epsilon d_2}(P_2 - b) > e^{-\epsilon d_1}(P_1 - b)`$ is equivalent to $`\epsilon(d_1 - d_2) > \ln\frac{P_1-b}{P_2-b}`$. $`\blacksquare`$

**Range of the result.**

- If $`P_1 \le P_2`$, then $`\epsilon^* \le 0`$: the shallower circuit wins at every positive noise level and there is no transition. This is the case in the bundled 3-qubit demonstration, so it does **not** confirm a transition.
- The demonstration uses hand-set phase profiles, not the qOFN oracle.
- Reducing K changes the decision model. In the portfolio example K=2 selects a risky portfolio, so a higher success probability does not mean a better decision.
- **Withdrawn:** the claim that adaptive sharpening makes qOFN-GAS resilient on NISQ hardware.

---

## References

1. Kosiński, W., Prokopowicz, P., Ślęzak, D. (2003). *Ordered fuzzy numbers*. Bulletin of the Polish Academy of Sciences, Ser. Sci. Math., 51(3), 327–338.
2. Gilliam, A., Woerner, S., Gonciulea, C. (2021). *Grover Adaptive Search for Constrained Polynomial Binary Optimization*. Quantum, 5, 428. [DOI:10.22331/q-2021-04-08-428](https://doi.org/10.22331/q-2021-04-08-428)
3. Zarzycki, H., Żak, A., Czerniak, J.M. (2025). *A Novel Approach to the Vectorial Redefinition of Ordered Fuzzy Numbers for Improved Arithmetic and Directional Representation*. Applied Sciences, 15(13), 7427. [DOI:10.3390/app15137427](https://doi.org/10.3390/app15137427)
4. D'hooghe, B., Pykacz, J., Zapatrin, R.R. (2004). *Quantum Computation of Fuzzy Numbers*. International Journal of Theoretical Physics, 43, 1423–1432. [DOI:10.1023/B:IJTP.0000048625.57350.4f](https://doi.org/10.1023/B:IJTP.0000048625.57350.4f)
5. Gidney, C. (2018). *Halving the cost of quantum addition*. Quantum, 2, 74.
6. Nam, Y., Ross, N.J., Su, Y., Childs, A.M., Maslov, D. (2018). *Automated optimization of large quantum circuits with continuous parameters*. npj Quantum Information, 4, 23. [DOI:10.1038/s41534-018-0072-4](https://doi.org/10.1038/s41534-018-0072-4)
7. Kosiński, W., Węgrzyn-Wolska, K. (2012). *Step Fuzzy Numbers and Neural Networks in Defuzzification Functional Approximation*. In: Advances in Intelligent Modelling and Simulation, Springer, 25–41. [DOI:10.1007/978-3-642-30154-4_2](https://doi.org/10.1007/978-3-642-30154-4_2)
8. Kosiński, W.K., Kosiński, W., Kościeński, K. (2013). *Ordered Fuzzy Numbers Approach to an Investment Project Evaluation*. Management and Production Engineering Review, 4(2), 50–62. [DOI:10.2478/mper-2013-0015](https://doi.org/10.2478/mper-2013-0015)
9. Ewald, D. (2026). *qOFN: Stepwise Ordered Fuzzy Numbers — Formal Theory*. [DOI:10.5281/zenodo.25165169](https://doi.org/10.5281/zenodo.25165169), [GitHub](https://github.com/wielebnyd/qOFN)
