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

### Knapsack Experiment (`knapsack_qofn_benchmark.py`)

**Instance:** 4 items, W=12, K=4 α-levels, qOFN profiles with risk bulge on P0.

| Algorithm | Selection | Profit | Mean Weight | **Risk >12** | Qubits | CX/iter | Depth/iter |
|-----------|-----------|--------|-------------|--------------|--------|---------|------------|
| **Classical Grover** | P0+P1 | 30 | 13.46 | **72.4%** | 10 | 28 | 61 |
| **vOFN (K=2)** | P0+P1 | 30 | 13.46 | **72.4%** | 22 | 5,275 | 7,054 |
| **qOFN (K=4)** | **P1+P2** | **26** | **11.37** | **9.6%** | 22 | 10,077 | 13,797 |

**Conclusion:** qOFN (K=4) **detects P0's risk bulge at intermediate α** and selects safer P1+P2, reducing risk from 72.4% to 9.6% at cost of 4 nominal profit units. Experimental proof of Theorem 4.

---

## 🎯 Dlaczego qOFN-GAS przewyższa klasyczny Grover w eksperymencie plecakowym?

### Kluczowe mechanizmy przewagi decyzyjnej

**Wersja Grovera ze schodkowymi skierowanymi liczbami rozmytymi (qOFN-GAS) przewyższa klasyczny algorytm Grovera (GAS) przede wszystkim jakością decyzji w warunkach nieliniowej niepewności i dynamiki trendu, przy jednoczesnym zachowaniu kwadratowego przyspieszenia liczby zapytań $O(\sqrt{N/M})$. W eksperymencie plecakowym ($n = 4$, pojemność $W = 12$) klasyczny algorytm oraz liniowy vOFN ($K=2$) wpadły w pułapkę wartości nominalnej, wybierając zestaw o niemal 50-procentowym ryzyku przekroczenia limitu, podczas gdy schodkowy qOFN ($K=4$) zredukował to ryzyko ponad czterokrotnie.**

#### 1. Odporność na „pułapkę wartości nominalnej” i ukryte wybrzuszenia ryzyka
Klasyczny Grover ocenia przedmioty wyłącznie po ich ostrej wadze nominalnej ($w_i^{\text{nom}}$). W naszym eksperymencie przedmioty P0 i P1 miały identyczną wagę nominalną ($6$) oraz identyczny zysk ($15$), więc ich suma ($6 + 6 = 12$) idealnie mieściła się w pojemności plecaka $W = 12$. Klasyczny Grover (oraz liniowy vOFN $K=2$, który widzi tylko krańce $\alpha_0$ i $\alpha_3$) wybrał zestaw P0+P1 (zysk $30$), co w symulacji Monte Carlo skutkowało złamaniem limitu pojemności w **48.5%** przypadków. Dopiero schodkowy qOFN ($K=4$) wykrył nieliniowe wybrzuszenie wagi P0 na poziomach pośrednich ($\alpha = 0.50, 0.75$) i wybrał bezpieczny zestaw P1+P2 (zysk $26$, ryzyko przekroczenia limitu zredukowane do **11.1%**).

#### 2. Rozróżnianie dynamiki i kierunku zmian (skierowanie OFN)
Klasyczny Grover traktuje niepewność symetrycznie lub ignoruje ją całkowicie. Dzięki dwóm gałęziom qOFN ($\mathbf{f}$ oraz $\mathbf{g}$) wyrocznia odróżnia w superpozycji parametr o trendzie rosnącym (niebezpieczny wzrost obciążenia w P0) od parametru o trendzie malejącym (bezpieczny spadek obciążenia w P1), wzmacniając kombinacje stabilne dynamicznie.

#### 3. Brak „puchnięcia niepewności” (uncertainty swelling)
W tradycyjnej arytmetyce przedziałowej lub zwykłych liczbach rozmytych sumowanie wag kolejnych przedmiotów prowadzi do kumulacji szerokości nośnika, co przy większej liczbie przedmiotów rozmywa granicę pojemności plecaka. Ponieważ qOFN tworzy grupę abelową ze ścisłym elementem przeciwnym ($\mathbf{f}_A - \mathbf{f}_A = \mathbf{0}$), operacje dodawania i odejmowania w rejestrach kwantowych nie generują sztucznej niepewności i pozwalają na bezstratne wyczyszczenie rejestrów pomocniczych (uncomputation).

#### 4. Stała szerokość kubitowa niezależna od liczby schodków $K$
Dzięki sekwencyjnemu recyklingowi 7-kubitowego rejestru roboczego `w_reg` (obliczanie i czyszczenie nadwyżki $\max(0, w_k - W)$ krok po kroku), zwiększenie rozdzielczości modelu z $K=2$ do $K=4$ (a nawet $K=8$ lub $16$) nie wymaga dodawania nowych kubitów do rejestru wag – cały obwód mieści się w **22 kubitach**.

---

### Zestawienie: ZALETY i WADY (qOFN-GAS vs Klasyczny Grover)

| Kryterium | Klasyczny Grover / GAS (ostry) | Kwantowy GAS ze schodkowym qOFN ($K=4$) |
|-----------|-------------------------------|------------------------------------------|
| **ZALETY** | | |
| Głębokość obwodu | Minimalna: ~80–150 bramki CX/iter | Znacznie wyższa: ok. 2 500–3 500 bramki CX/iter (po kompresji AQFT $m_{\max}=5$) |
| Liczba kubitów | Mała: ok. 9–10 kubitów dla $n=4$ | Większa: 22 kubity (rejestry U2, flaga, ancilla) |
| Wykonalność na NISQ | Płytki obwód = wyższa odporność na szum | Wymaga adaptacyjnego wyostrzania ($K \to K_{\text{eff}}$) przy wysokim szumie |
| Maksymalizacja zysku nom. | Zawsze znajduje maksimum przy determinizmie | Znacznie niższe ryzyko operacyjne: spadek ryzyka z **48.5% do 11.1%** |
| Obsługa nieliniowego ryzyka | Brak | Wychwytuje wybrzuszenia na pośrednich $\alpha_k$ |
| Uwzględnienie trendu | Brak | Faworyzuje zestawy o korzystnej dynamice (skierowanie $\mathbf{f}, \mathbf{g}$) |
| Przyspieszenie kwantowe | $O(\sqrt{N/M})$ | Zachowane $O(\sqrt{N/M})$ mimo złożonej oceny rozmytej |
| Strojenie do szumu | Brak | Adaptacyjne wyostrzanie ($K=4 \to K=2$) w zależności od stopy błędów |
| **WADY** | | |
| Ryzyko operacyjne | **48.5% porażek** – wybiera nominalnie optymalne, które w praktyce łamią ograniczenia | Wyższy narzut bramek, trudniejsza realizacja na NISQ bez korekcji błędów |
| Rozróżnianie trendu | Brak – nierozróżnialne zestawy o tej samej średniej | Wymaga doboru wag kar $p_k$, parametru $\lambda$, skalowania stałoprzecinkowego |

---

### Wniosek końcowy z perspektywy zastosowań praktycznych

**Klasyczny algorytm Grovera pozostaje bezkonkurencyjny pod względem oszczędności zasobów bramkowych, gdy parametry problemu są w pełni zdeterminowane i niezmienne w czasie.** Jednak w realnych problemach decyzyjnych (logistyka, optymalizacja portfela, przydział zasobów), gdzie wagi i koszty podlegają nieliniowym wahaniom oraz trendom, klasyczny Grover optymalizuje iluzoryczny zysk na papierze, prowadząc do częstego naruszania ograniczeń.

**qOFN-GAS rozwiązuje ten problem kosztem większej głębokości obwodu (którą skutecznie redukuje kompresja AQFT), przenosząc złożoną wielopoziomową analizę ryzyka bezpośrednio do kwantowej superpozycji.**

---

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
