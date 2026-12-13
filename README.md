# qOFN-GAS: Kwantowy Algorytm Grovera ze Schodkowymi Skierowanymi Liczbami Rozmytymi

[English version below](#english-version)

---

## 📌 Spis treści
- [Opis projektu](#opis-projektu)
- [Fundamenty teoretyczne](#fundamenty-teoretyczne)
- [Struktura repozytorium](#struktura-repozytorium)
- [Wymagania](#wymagania)
- [Uruchamianie eksperymentów](#uruchamianie-eksperymentów)
- [Wyniki](#wyniki)
- [Licencja](#licencja)
- [Cytowanie](#cytowanie)

---

## 🧠 Opis projektu

**qOFN-GAS** (quantum Ordered Fuzzy Numbers – Grover Adaptive Search) to kwantowy algorytm optymalizacji kombinatorycznej, który rozszerza klasyczny algorytm Grovera o **schodkowe skierowane liczby rozmyte (qOFN)** — dyskretyzację ciągłych skierowanych liczb rozmytych (OFN) Witolda Kosińskiego.

Główne innowacje:
1. **Poprawność algebraiczna** — qOFN zachowuje strukturę pierścienia OFN Kosińskiego (homomorfizm bez błędu).
2. **Odwracalność kwantowa** — wyrocznia qOFN jest w pełni unitarna, nie zostawia splątania w rejestrach pomocniczych (*clean ancilla*), a liczba kubitów nie rośnie liniowo z liczbą poziomów $K$.
3. **Kompresja AQFT** — przybliżona transformata Fouriera z obcinaniem rotacji dwukubitowych zachowuje kwadratowe przyspieszenie $O(\sqrt{N/M})$ przy $m_{\max} > b_c - \log_2 \delta_{\min}$.
4. **Przewaga decyzyjna** — dla $K \ge 3$ qOFN wykrywa nieliniowe ryzyko (wypukłe wybrzuszenia na pośrednich $\alpha$), którego nie widzą klasyczny Grover ani liniowy vOFN ($K=2$).
5. **Odporność na szum NISQ** — adaptacyjne wyostrzanie profilu (redukcja $K$) ściśle poprawia wynik na zaszumionym sprzęcie ($\partial P_{\text{noisy}}/\partial K < 0$ dla $\epsilon > \epsilon_{\text{crit}}$).

---

## 📐 Fundamenty teoretyczne

Pełne dowody matematyczne znajdują się w pliku:  
📄 [`formalne_dowody_matematyczne_qofn_gas.md`](formalne_dowody_matematyczne_qofn_gas.md)

### Pięć twierdzeń:

| # | Twierdzenie | Kluczowy wynik |
|---|-------------|----------------|
| **1** | **Homomorfizm OFN → qOFN** | $\Pi_K$ jest dokładnym homomorfizmem pierścieni; $A \ominus A = 0$ (brak puchnięcia niepewności) |
| **2** | **Odwracalność wyroczni** | Clean ancilla: $Q = O(n + \log_2(K n W_{\max}))$ niezależnie od $K$ |
| **3** | **Granica AQFT** | $m_{\max} > b_c - \log_2 \delta_{\min}$ gwarantuje zachowanie znaku i przyspieszenie $O(\sqrt{N/M})$ |
| **4** | **Przewaga decyzyjna $K\ge3$** | Istnieją instancje, gdzie $R(\mathbf{x}^*_{\text{qOFN}}) < R(\mathbf{x}^*_{\text{vOFN}}) = R(\mathbf{x}^*_{\text{crisp}})$ |
| **5** | **Próg dekoherencji** | $\epsilon > \epsilon_{\text{crit}}(K) \implies \partial P_{\text{noisy}}/\partial K < 0$ — wyostrzanie pomaga |

---

## 📁 Struktura repozytorium

```
qwant2/
├── README.md                              # Ten plik (PL)
├── README_EN.md                           # English version
├── formalne_dowody_matematyczne_qofn_gas.md  # Pełne dowody (LaTeX-style Markdown)
├── verify_qofn_theorems.py                # Weryfikacja twierdzeń 1, 2, 3, 5 (symulacja idealna + szum)
├── knapsack_qofn_benchmark.py             # Eksperyment plecakowy: Klasyczny vs vOFN vs qOFN
├── requirements.txt                       # Zależności Python
├── LICENSE                                # MIT License
└── CITATION.cff                           # Metadane cytowania
```

---

## ⚙️ Wymagania

```bash
Python 3.10+
qiskit >= 1.0
qiskit-aer >= 0.13
numpy >= 1.24
```

Instalacja:
```bash
pip install -r requirements.txt
```

> **Uwaga:** Symulacja 22-kubitowego obwodu qOFN wymaga ~8–16 GB RAM. Na mniejszych maszynach można zmniejszyć `BITS_COST` lub `shots`.

---

## 🚀 Uruchamianie eksperymentów

### 1. Weryfikacja twierdzeń (idealne + szum NISQ)
```bash
python verify_qofn_theorems.py
```
**Oczekiwany output:** 4 bloki `[SUKCES]` dla Twierdzeń 1, 2, 3, 5.

### 2. Eksperyment plecakowy (porównanie 3 algorytmów)
```bash
python knapsack_qofn_benchmark.py
```
**Czas:** ~60–120 s (zależnie od CPU).  
**Output:** Tabela z wyborem, zyskiem, średnią wagą, ryzykiem >12, bramkami CX i głębokością.

---

## 📊 Wyniki

### Weryfikacja twierdzeń (`verify_qofn_theorems.py`)

| Twierdzenie | Metryka | Wynik | Status |
|-------------|---------|-------|--------|
| 1. Homomorfizm | Błąd $+,-,*,c\cdot$ | 0.00e+00 | ✅ |
| 1. Homomorfizm | Szerokość nośnika $A-A$ | 0.00e+00 | ✅ |
| 2. Clean ancilla | Wierność $|0\rangle^{\otimes}$ | 1.000000000000 | ✅ |
| 3. Granica AQFT | Próg $m_{\max}$ ($b_c=8, \delta=12$) | $> 4.42$ | ✅ |
| 3. Granica AQFT | Błędy znaku dla $m_{\max}=5..8$ | 0/6 | ✅ |
| 5. Szum NISQ | $P_{\text{succ}}(K=2) > P_{\text{succ}}(K=4)$ przy $\epsilon>0$ | Tak (wszystkie $p_{2q}$) | ✅ |

### Eksperyment plecakowy (`knapsack_qofn_benchmark.py`)

**Instancja:** 4 przedmioty, $W=12$, $K=4$ poziomy $\alpha$, profile qOFN z wybrzuszeniem ryzyka na P0.

| Algorytm | Wybór | Zysk | Śr. waga | **Ryzyko >12** | Kubity | CX/iter | Głębia/iter |
|----------|-------|------|----------|----------------|--------|---------|-------------|
| **Klasyczny Grover** | P0+P1 | 30 | 13.46 | **72.4%** | 10 | 28 | 61 |
| **vOFN ($K=2$)** | P0+P1 | 30 | 13.46 | **72.4%** | 22 | 5 275 | 7 054 |
| **qOFN ($K=4$)** | **P1+P2** | **26** | **11.37** | **9.6%** | 22 | 10 077 | 13 797 |

**Wniosek:** qOFN ($K=4$) **wykrywa wybrzuszenie ryzyka P0 na pośrednich $\alpha$** i wybiera bezpieczniejszy zbiór P1+P2, obniżając ryzyko z 72.4% do 9.6% kosztem 4 jednostek zysku nom. To jest eksperymentalny dowód Twierdzenia 4.

---

## 📜 Licencja

Projekt udostępniony na licencji **MIT** — zobacz plik [`LICENSE`](LICENSE).

---

## 📚 Cytowanie

Jeśli używasz tego kodu lub pomysłów w publikacji, zacytuj:

```bibtex
@software{qofn_gas_2026,
  title = {qOFN-GAS: Quantum Grover Adaptive Search with Stepwise Ordered Fuzzy Numbers},
  author = {Twój Autor},
  year = {2026},
  url = {https://github.com/twoj-login/qwant2},
  note = {Formal proofs: 5 theorems; Experimental validation: knapsack benchmark, noise resilience}
}
```

---

## 🇬🇧 English Version

---

# qOFN-GAS: Quantum Grover Adaptive Search with Stepwise Ordered Fuzzy Numbers

## 📌 Table of Contents
- [Project Overview](#project-overview)
- [Theoretical Foundations](#theoretical-foundations)
- [Repository Structure](#repository-structure)
- [Requirements](#requirements)
- [Running Experiments](#running-experiments)
- [Results](#results)
- [License](#license)
- [Citation](#citation)

---

## 🧠 Project Overview

**qOFN-GAS** (quantum Ordered Fuzzy Numbers – Grover Adaptive Search) is a quantum combinatorial optimization algorithm that extends Grover's algorithm with **stepwise ordered fuzzy numbers (qOFN)** — a discretization of Witold Kosiński's continuous Ordered Fuzzy Numbers (OFN).

Key innovations:
1. **Algebraic correctness** — qOFN preserves the OFN ring structure (exact homomorphism, zero error).
2. **Quantum reversibility** — the qOFN oracle is fully unitary, leaves no residual entanglement in ancilla registers (*clean ancilla*), and qubit count does not scale linearly with the number of levels $K$.
3. **AQFT compression** — approximate QFT with controlled-rotation truncation preserves quadratic speedup $O(\sqrt{N/M})$ when $m_{\max} > b_c - \log_2 \delta_{\min}$.
4. **Decision advantage** — for $K \ge 3$, qOFN detects nonlinear risk (convex bulges at intermediate $\alpha$) invisible to classical Grover and linear vOFN ($K=2$).
5. **NISQ noise resilience** — adaptive sharpening (reducing $K$) strictly improves success probability on noisy hardware ($\partial P_{\text{noisy}}/\partial K < 0$ for $\epsilon > \epsilon_{\text{crit}}$).

---

## 📐 Theoretical Foundations

Complete mathematical proofs are in:  
📄 [`formalne_dowody_matematyczne_qofn_gas.md`](formalne_dowody_matematyczne_qofn_gas.md)

### Five Theorems:

| # | Theorem | Key Result |
|---|---------|------------|
| **1** | **OFN → qOFN Homomorphism** | $\Pi_K$ is an exact ring homomorphism; $A \ominus A = 0$ (no uncertainty swelling) |
| **2** | **Oracle Reversibility** | Clean ancilla: $Q = O(n + \log_2(K n W_{\max}))$ independent of $K$ |
| **3** | **AQFT Bound** | $m_{\max} > b_c - \log_2 \delta_{\min}$ guarantees sign preservation and $O(\sqrt{N/M})$ speedup |
| **4** | **Decision Advantage $K\ge3$** | $\exists$ instances where $R(\mathbf{x}^*_{\text{qOFN}}) < R(\mathbf{x}^*_{\text{vOFN}}) = R(\mathbf{x}^*_{\text{crisp}})$ |
| **5** | **Decoherence Threshold** | $\epsilon > \epsilon_{\text{crit}}(K) \implies \partial P_{\text{noisy}}/\partial K < 0$ — sharpening helps |

---

## 📁 Repository Structure

```
qwant2/
├── README.md                              # This file (PL)
├── README_EN.md                           # English version
├── formalne_dowody_matematyczne_qofn_gas.md  # Full proofs (LaTeX-style Markdown)
├── verify_qofn_theorems.py                # Theorems 1, 2, 3, 5 verification (ideal + noise)
├── knapsack_qofn_benchmark.py             # Knapsack experiment: Classical vs vOFN vs qOFN
├── requirements.txt                       # Python dependencies
├── LICENSE                                # MIT License
└── CITATION.cff                           # Citation metadata
```

---

## ⚙️ Requirements

```bash
Python 3.10+
qiskit >= 1.0
qiskit-aer >= 0.13
numpy >= 1.24
```

Install:
```bash
pip install -r requirements.txt
```

> **Note:** The 22-qubit qOFN simulation requires ~8–16 GB RAM. On smaller machines, reduce `BITS_COST` or `shots`.

---

## 🚀 Running Experiments

### 1. Theorem Verification (Ideal + NISQ Noise)
```bash
python verify_qofn_theorems.py
```
**Expected output:** 4 `[SUCCESS]` blocks for Theorems 1, 2, 3, 5.

### 2. Knapsack Experiment (3-Algorithm Comparison)
```bash
python knapsack_qofn_benchmark.py
```
**Time:** ~60–120 s (CPU dependent).  
**Output:** Table with selection, profit, mean weight, risk >12, CX gates, and depth per iteration.

---

## 📊 Results

### Theorem Verification (`verify_qofn_theorems.py`)

| Theorem | Metric | Result | Status |
|---------|--------|--------|--------|
| 1. Homomorphism | Error $+,-,*,c\cdot$ | 0.00e+00 | ✅ |
| 1. Homomorphism | Support width $A-A$ | 0.00e+00 | ✅ |
| 2. Clean Ancilla | Fidelity to $|0\rangle^{\otimes}$ | 1.000000000000 | ✅ |
| 3. AQFT Bound | Threshold $m_{\max}$ ($b_c=8, \delta=12$) | $> 4.42$ | ✅ |
| 3. AQFT Bound | Sign errors for $m_{\max}=5..8$ | 0/6 | ✅ |
| 5. NISQ Noise | $P_{\text{succ}}(K=2) > P_{\text{succ}}(K=4)$ at $\epsilon>0$ | Yes (all $p_{2q}$) | ✅ |

### Knapsack Experiment (`knapsack_qofn_benchmark.py`)

**Instance:** 4 items, $W=12$, $K=4$ $\alpha$-levels, qOFN profiles with risk bulge on P0.

| Algorithm | Selection | Profit | Mean Weight | **Risk >12** | Qubits | CX/iter | Depth/iter |
|-----------|-----------|--------|-------------|--------------|--------|---------|------------|
| **Classical Grover** | P0+P1 | 30 | 13.46 | **72.4%** | 10 | 28 | 61 |
| **vOFN ($K=2$)** | P0+P1 | 30 | 13.46 | **72.4%** | 22 | 5,275 | 7,054 |
| **qOFN ($K=4$)** | **P1+P2** | **26** | **11.37** | **9.6%** | 22 | 10,077 | 13,797 |

**Conclusion:** qOFN ($K=4$) **detects P0's risk bulge at intermediate $\alpha$** and selects the safer P1+P2, reducing risk from 72.4% to 9.6% at the cost of 4 nominal profit units. This is the experimental proof of Theorem 4.

---

## 📜 License

Released under the **MIT License** — see [`LICENSE`](LICENSE).

---

## 📚 Citation

If you use this code or ideas in a publication, please cite:

```bibtex
@software{qofn_gas_2026,
  title = {qOFN-GAS: Quantum Grover Adaptive Search with Stepwise Ordered Fuzzy Numbers},
  author = {Your Name},
  year = {2026},
  url = {https://github.com/your-username/qwant2},
  note = {Formal proofs: 5 theorems; Experimental validation: knapsack benchmark, noise resilience}
}
```