# qOFN-GAS: Quantum Grover Adaptive Search with Stepwise Ordered Fuzzy Numbers

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green)](LICENSE)
[![Tests](https://img.shields.io/badge/Tests-5%2F5%20passing-brightgreen)]()
[![Qiskit](https://img.shields.io/badge/Qiskit-1.0%2B-purple)](https://qiskit.org/)
[![Status](https://img.shields.io/badge/Status-Pilot%20Research-yellow)]()
[![DOI](https://zenodo.org/badge/github/1495309747.svg)](https://doi.org/10.5281/zenodo.25165958)

---

## 🌐 Language / Język

**🇬🇧 [English Documentation](docs/en/README.md)** | **🇵🇱 [Polska Dokumentacja](docs/pl/README.md)**

---

## 🧪 Pilot Research (Badania Pilotowe)

This repository contains **pilot research** (proof-of-concept) verifying the qOFN-GAS formalism hypotheses. Results are preliminary and require further validation.

> **To repozytorium zawiera badania pilotowe (proof-of-concept) weryfikujące hipotezy formalizmu qOFN-GAS. Wyniki są wstępne i wymagają dalszej walidacji.**

### 🔬 Research Hypotheses / Hipotezy Badawcze

| # | Hypothesis / Hipoteza | Verification Status / Status Weryfikacji |
|---|------------------------|------------------------------------------|
| **H1** | **OFN → qOFN homomorphism preserves ring structure exactly** / **Homomorfizm OFN → qOFN zachowuje strukturę pierścienia dokładnie** | ✅ Verified (error 0.00e+00) / ✅ Zweryfikowana |
| **H2** | **Clean ancilla oracle with K-independent qubit count** / **Wyrocznia clean ancilla z liczbą kubitów niezależną od K** | ✅ Verified (fidelity 1.0) / ✅ Zweryfikowana |
| **H3** | **AQFT truncation preserves quadratic speedup** / **Obcięcie AQFT zachowuje kwadratowe przyspieszenie** | ✅ Verified (m_max > b_c - log₂ δ_min) / ✅ Zweryfikowana |
| **H4** | **qOFN (K≥3) strictly dominates classical/vOFN (K=2) on nonlinear risk** / **qOFN (K≥3) ściśle dominuje nad klasycznym/vOFN (K=2) na ryzyku nieliniowym** | ✅ Verified (risk 72.4% → 9.6%) / ✅ Zweryfikowana |
| **H5** | **Adaptive sharpening improves NISQ noise resilience** / **Adaptacyjne wyostrzanie poprawia odporność na szum NISQ** | ✅ Verified (∂P/∂K < 0 for ε > ε_crit) / ✅ Zweryfikowana |

> **Note:** This is pilot research (proof-of-concept). Results are promising but require: (1) testing on larger problem instances (>4 items), (2) real hardware execution (IBM Quantum), (3) comparison with QAOA/tensor networks.

> **Uwaga:** To badania pilotowe (proof-of-concept). Wyniki są obiecujące, ale wymagają: (1) testów na większych instancjach (>4 przedmioty), (2) uruchomienia na prawdziwym sprzęcie (IBM Quantum), (3) porównania z QAOA/tensor networks.

---

## 📈 Główny przykład: portfel zależny od jednej stopy procentowej

Pięć projektów wymaga kapitału zależnego od **wspólnej** zmiany stopy procentowej (od −3 do +3 pp), a budżet wynosi 13 mln zł. Poziom α opisuje skalę zmiany, gałąź `f` spadek, a `g` wzrost stóp. Dodawanie OFN odpowiada więc sumowaniu kapitału w tym samym scenariuszu.

![Potrzebny kapitał wybranych portfeli](docs/img/rate_portfolio_capital.png)

| Metoda (ta sama wyrocznia i reguła kary) | Wybór | Zysk | **Ryzyko** | Kubity | CX/iter |
|---|---|---|---|---|---|
| Grover, wagi nominalne | A+C | 26 | 50,0% | 19 | 957 |
| Grover, wagi średnie | B+C | 25 | 36,7% | 22 | 1465 |
| qOFN-GAS, K=2 | C+D | 24 | 37,5% | 21 | 3781 |
| **qOFN-GAS, K=4** | **A+B** | **23** | **0,0%** | 22 | 7689 |

Projekty A i B równoważą się: gdy jeden potrzebuje więcej kapitału, drugi potrzebuje mniej. Jedna waga na projekt tego nie opisuje. Nawet przy dowolnie dobranym zapasie budżetu wagi nominalne dają bez ryzyka najwyżej zysk 14, a średnie i najgorsze 17, wobec **23** dla K=4. Poziomy pośrednie są potrzebne, bo kapitał projektu C ma szczyt przy +2 pp, niewidoczny dla K=2.

### Gdzie qOFN-GAS działa lepiej, a gdzie nie

![Przewaga K=4 zależnie od udziału wspólnego czynnika](docs/img/rate_portfolio_map.png)

Wynik dla 300 losowych portfeli po 8 projektów w każdym punkcie, przy tym samym średnim ryzyku 5%:

| Warunki | K=4 wobec Grovera (nominalne / średnie) | K=4 wobec K=2 |
|---|---|---|
| Wspólna stopa, projekty z cap | **+7,5% / +4,9%** | **+5,7%** |
| Wspólna stopa, projekty równoważące | **+5,6% / +5,6%** | 0% |
| Wspólna stopa, tylko dług i stałe | **+3,5% / +3,5%** | 0% |
| Każdy projekt ma własną, niezależną stopę | −1,7% do −3,3% | 0% do +1,0% |

- **Używaj qOFN-GAS**, gdy około 75% lub więcej ryzyka pochodzi ze wspólnego czynnika.
- **Użyj K≥3**, gdy profile mają szczyt wewnątrz zakresu; przy profilach monotonicznych K=2 wystarcza.
- **Nie używaj** przy czynnikach niezależnych: Grover na wagach średnich jest wtedy lepszy i tańszy.

**Ograniczenia.** Instancja jest ilustracyjna i dobrana do pokazania mechanizmu, a losowe portfele pochodzą z generatora, nie z danych rynkowych. Minimalizacja po 200 scenariuszach wspólnych daje wynik równy K=4, więc przewaga dotyczy modelu ryzyka względem Grovera z jedną wagą, a nie metod klasycznych w ogóle. Przykład nie jest poradą inwestycyjną.

Odtworzenie: `python -m qofn_gas.rate_portfolio_benchmark` (ok. 2 min), rysunki: `python tools/plot_rate_portfolio.py`.

---

## 📈 Main example: a portfolio driven by one interest rate

Five projects need capital that depends on a **common** interest-rate change (−3 to +3 pp); the budget is PLN 13 million. The level α sets the size of the change, branch `f` is a fall and `g` a rise. OFN addition therefore sums capital within the same scenario.

![Capital needed by the selected portfolios](docs/img/rate_portfolio_capital.png)

| Method (same oracle and penalty rule) | Selection | Profit | **Risk** | Qubits | CX/iter |
|---|---|---|---|---|---|
| Grover, nominal weights | A+C | 26 | 50.0% | 19 | 957 |
| Grover, mean weights | B+C | 25 | 36.7% | 22 | 1,465 |
| qOFN-GAS, K=2 | C+D | 24 | 37.5% | 21 | 3,781 |
| **qOFN-GAS, K=4** | **A+B** | **23** | **0.0%** | 22 | 7,689 |

Projects A and B offset each other: when one needs more capital, the other needs less. A single weight per project cannot express this. Even with a freely chosen budget margin, nominal weights reach a risk-free profit of at most 14, and mean or worst-case weights 17, against **23** for K=4. Intermediate levels matter because project C peaks at +2 pp, which K=2 does not see.

### Where qOFN-GAS does better, and where it does not

![Advantage of K=4 against the share of the common factor](docs/img/rate_portfolio_map.png)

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

## 📚 Related Work — Positioning in Literature / Prace Pokrewne — Pozycjonowanie w Literaturze

qOFN-GAS builds on **Ordered Fuzzy Numbers (OFN)** by Kosiński, Prokopowicz, Ślęzak (2002–2003) and extends **Grover Adaptive Search (GAS)** by Bulger et al. (2022).

| Approach / Podejście | Reference / Referencja | Key Limitation / Kluczowe Ograniczenie | qOFN-GAS Advancement / Postęp qOFN-GAS |
|----------------------|------------------------|----------------------------------------|----------------------------------------|
| **OFN (Kosiński et al.)** | 2002–2003 | Continuous, no quantum integration | **Stepwise discretization (qOFN)** + quantum oracle |
| **Classical Grover / GAS** | Bulger et al. 2022 | Crisp weights only, no risk profile | **Full risk profile** via qOFN (f, g branches, K levels) |
| **vOFN (K=2 linear)** | Zarzycki, Żak, Czerniak 2025 [[DOI:10.3390/app15137427]](https://doi.org/10.3390/app15137427) | Only boundary α levels, linearizes slopes | **K≥3 intermediate levels** detect convex risk bulges |
| **QAOA for knapsack** | Standard approach | Variational, needs QPU, barren plateaus | **Deterministic GAS** + fuzzy risk, no QPU needed |

**Key Advances / Kluczowe Postępy:**

- **Algebraic Correctness**: First exact ring homomorphism from continuous OFN to stepwise qOFN (Theorem 1)
- **Quantum Reversibility**: Clean ancilla oracle with qubit count independent of K via register recycling (Theorem 2)
- **AQFT Compression Bound**: Rigorous threshold `m_max > b_c - log₂ δ_min` preserving `O(√(N/M))` speedup (Theorem 3)
- **Decision Advantage**: Constructive proof that `K≥3` detects nonlinear risk invisible to `K=2`/classical (Theorem 4)
- **NISQ Resilience**: Analytical decoherence threshold `ε_crit(K)` proving adaptive sharpening helps (Theorem 5)

---

## 🎯 Target Audiences / Grupy Docelowe

### A. Quantum Computing Researchers / Badacze Kwantowi ("Grover z ryzykiem")

> *"Run Grover Adaptive Search with full fuzzy risk profiles (K levels, f/g branches, trend direction). Detect convex risk bulges at intermediate α that crisp weights and linear vOFN miss. Risk 72.4% → 9.6% on knapsack instance."*

### B. Fuzzy Logic / Decision Theory ("OFN idzie kwantowo")

> *"First quantum implementation of Kosiński's OFN. Exact algebraic homomorphism. No uncertainty swelling (A ⊖ A = 0). Clean ancilla = scalable qubit count."*

### C. Combinatorial Optimization / NISQ Practitioners ("Real hardware friendly")

> *"Adaptive sharpening (K→K_eff) strictly improves success probability on noisy hardware. Analytical ε_crit(K) threshold. 22-qubit circuit depth ~14k, runs on simulator in ~80s."*

### D. Grant Reviewers / Publication ("Research gap")

> *"First self-contained quantum algorithm with stepwise fuzzy numbers, complete algebraic proofs (5 theorems), AQFT compression bound, and experimental decision advantage on combinatorial problem."*

---

## 📋 Research Gap / Luka Publikacyjna

| Co Jest w Literaturze / What Exists | Co BRAKUJE / What IS MISSING (Your Gap) |
|--------------------------------------|------------------------------------------|
| OFN theory (continuous, classical) | **Quantum OFN** with gate-level implementation |
| GAS (crisp weights, Bulger 2022) | **Fuzzy weights with risk profiles** (f/g branches, K levels) |
| vOFN linear (K=2) [[Zarzycki et al. 2025]](https://doi.org/10.3390/app15137427) | **Nonlinear risk detection** at intermediate α (K≥3) |
| AQFT (approximate QFT) | **Rigorous bound for GAS oracle** preserving quadratic speedup |
| NISQ noise models | **Analytical ε_crit(K)** for adaptive parameter sharpening |

**Twoja Luka / Your Gap =** *"First quantum combinatorial optimization algorithm with stepwise Ordered Fuzzy Numbers, complete algebraic correctness proofs, AQFT compression bound preserving quadratic speedup, constructive decision advantage over K=2/classical, and analytical NISQ noise resilience via adaptive sharpening."*

**Pozycjonowanie / Positioning:** *"qOFN-GAS: First quantum algorithm bridging Kosiński's OFN theory with Grover Adaptive Search, with formal proofs and experimental validation showing strict risk reduction on knapsack problem."*

---

## ⚡ Fast & Correct / Szybkie i Poprawne

| Metric / Metryka | Result / Wynik |
|------------------|----------------|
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

## 📚 Documentation / Dokumentacja

| Language | Link |
|----------|------|
| 🇬🇧 **English** | [docs/en/README.md](docs/en/README.md) |
| 🇵🇱 **Polski** | [docs/pl/README.md](docs/pl/README.md) |

### Key Documents / Kluczowe Dokumenty

| Document / Dokument | English | Polski |
|---------------------|---------|--------|
| **Formal Proofs** | [docs/en/formal-proofs.md](docs/en/formal-proofs.md) | [docs/pl/formal-proofs.md](docs/pl/formal-proofs.md) |
| **Technical Documentation** | [docs/en/README.md#technical-documentation](docs/en/README.md) | [docs/pl/README.md#dokumentacja-techniczna](docs/pl/README.md) |
| **Experiment Results** | [docs/en/experiment-results.md](docs/en/experiment-results.md) | [docs/pl/experiment-results.md](docs/pl/experiment-results.md) |
| **Experiment Notebook** | [qofn_experiment/qofn_demo.ipynb](qofn_experiment/qofn_demo.ipynb) | — |
| **Experiment HTML** | [qofn_experiment/qofn_demo.html](qofn_experiment/qofn_demo.html) | — |

---

## 🚀 Quickstart / Szybki Start

```bash
# Installation / Instalacja
pip install git+https://github.com/wielebnyd/qwant2.git@v0.1.0

# Or development / Lub rozwijowo
git clone https://github.com/wielebnyd/qwant2.git
cd qwant2
pip install -e .[test]
```

```python
# Minimal example: verify Theorem 1 (Homomorphism)
from qofn_gas.verify_qofn_theorems import verify_theorem_1_homomorphism
verify_theorem_1_homomorphism()
# Output: Błąd homomorfizmu: 0.00e+00 | Szerokość nośnika: 0.00e+00 | [SUKCES]

# Run knapsack experiment (Classical vs vOFN K=2 vs qOFN K=4)
from qofn_gas.knapsack_qofn_benchmark import main
main()
# Output: Table with risk 72.4% (Classical/vOFN) vs 9.6% (qOFN)
```

**Requirements / Wymagania:** Python 3.10+, NumPy 1.24+, Qiskit 1.0+, Qiskit-Aer 0.13+  
**RAM:** ~8–16 GB for 22-qubit simulation

---

## 📊 Key Results / Kluczowe Wyniki

### Theorem Verification (`verify_qofn_theorems.py`)

| Theorem | Metric | Result | Status |
|---------|--------|--------|--------|
| 1. Homomorphism | Error (+, -, *, c·) | 0.00e+00 | ✅ |
| 1. Homomorphism | Support width (A ⊖ A) | 0.00e+00 | ✅ |
| 2. Clean Ancilla | Fidelity to \|0⟩^{⊗} | 1.000000000000 | ✅ |
| 3. AQFT Bound | Threshold m_max (b_c=8, δ=12) | > 4.42 | ✅ |
| 3. AQFT Bound | Sign errors for m_max=5..8 | 0/6 | ✅ |
| 5. NISQ Noise | P_succ(K=2) > P_succ(K=4) at ε>0 | Yes (all p_2q) | ✅ |

## 🧪 Pilot Research Disclaimer

> **This is pilot research (proof-of-concept).** Results are preliminary and require further validation.

> **To badania pilotowe (proof-of-concept).** Wyniki są wstępne i wymagają dalszej walidacji.

**Required next steps / Wymagane kolejne kroki:**
1. Testing on larger instances (>4 items, >22 qubits) / Testy na większych instancjach
2. Real hardware execution (IBM Quantum Runtime) / Uruchomienie na prawdziwym sprzęcie
3. Comparison with QAOA and tensor networks (MPS/PEPS) / Porównanie z QAOA i tensor networks
4. Complexity analysis for highly entangled states / Analiza złożoności dla stanów wysoko splątanych

---

## 📖 References / Bibliografia

1. **Kosiński, W., Prokopowicz, P., Ślęzak, D.** (2002–2003). *Ordered Fuzzy Numbers*. Bulletin of the Polish Academy of Sciences.
2. **Bulger, D., et al.** (2022). *Grover Adaptive Search for Constrained Polynomial Binary Optimization*. Quantum.
3. **Zarzycki, H., Żak, A., Czerniak, J.M.** (2025). *A Novel Approach to the Vectorial Redefinition of Ordered Fuzzy Numbers for Improved Arithmetic and Directional Representation*. **Applied Sciences, 15(13), 7427**. [DOI:10.3390/app15137427](https://doi.org/10.3390/app15137427) — **formal definition of vOFN (K=2 linear baseline)**.
4. **Gidney, C.** (2018). *Halving the cost of quantum addition*. Quantum.
5. **Nam, Y., et al.** (2020). *Automated optimization of large quantum circuits with continuous parameters*. npj Quantum Information.

---

## 📜 License / Licencja

MIT License — see [LICENSE](LICENSE) for details.

---

## 👤 Author / Autor

**Dr inż. Dawid Ewald** (PhD Eng.)  
prof. PBS — Faculty of Telecommunications, Computer Science and Electrical Engineering  
Department of Intelligent Systems  
Bydgoszcz University of Science and Technology  
[wtiie.pbs.edu.pl](https://wtiie.pbs.edu.pl)

Citation: *Dawid Ewald, qOFN-GAS: Quantum Grover Adaptive Search with Stepwise Ordered Fuzzy Numbers. (2026). GitHub. https://github.com/wielebnyd/qOFN-GAS*

---

## ⭐ Star History

[![Star History Chart](https://api.star-history.com/svg?repos=wielebnyd/qOFN-GAS&type=Date)](https://star-history.com/#wielebnyd/qOFN-GAS&Date)
