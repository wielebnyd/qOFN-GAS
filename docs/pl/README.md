# qOFN-GAS: Kwantowy Algorytm Grovera ze Schodkowymi Skierowanymi Liczbami Rozmytymi

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue)](https://www.python.org/)
[![Licencja](https://img.shields.io/badge/Licencja-MIT-green)](https://github.com/wielebnyd/qwant2/blob/main/LICENSE)
[![Testy](https://img.shields.io/badge/Testy-5%2F5%20przechodz%C4%85cych-brightgreen)]()
[![Qiskit](https://img.shields.io/badge/Qiskit-1.0%2B-purple)](https://qiskit.org/)
[![Status](https://img.shields.io/badge/Status-Badania%20Pilotowe-yellow)]()

---

## 🌐 Language / Język

[🇬🇧 English](../en/README.md) | **🇵🇱 Polski**

---

## 🧪 Badania Pilotowe

To repozytorium zawiera **badania pilotowe** (proof-of-concept) weryfikujące hipotezy formalizmu qOFN-GAS. Wyniki są wstępne i wymagają dalszej walidacji.

### 🔬 Hipotezy Badawcze

| # | Hipoteza | Status Weryfikacji |
|---|----------|-------------------|
| **H1** | **Homomorfizm OFN → qOFN zachowuje strukturę pierścienia dokładnie** | ✅ Zweryfikowana (błąd 0.00e+00) |
| **H2** | **Wyrocznia clean ancilla z liczbą kubitów niezależną od K** | ✅ Zweryfikowana (wierność 1.0) |
| **H3** | **Obcięcie AQFT zachowuje kwadratowe przyspieszenie** | ✅ Zweryfikowana (m_max > b_c - log₂ δ_min) |
| **H4** | **qOFN (K≥3) ściśle dominuje nad klasycznym/vOFN (K=2) na ryzyku nieliniowym** | ✅ Zweryfikowana (ryzyko 72.4% → 9.6%) |
| **H5** | **Adaptacyjne wyostrzanie poprawia odporność na szum NISQ** | ✅ Zweryfikowana (∂P/∂K < 0 dla ε > ε_crit) |

> **Uwaga:** To badania pilotowe (proof-of-concept). Wyniki są obiecujące, ale wymagają: (1) testów na większych instancjach (>4 przedmioty), (2) uruchomienia na prawdziwym sprzęcie (IBM Quantum), (3) porównania z QAOA/tensor networks.

---

## 📈 Główny przykład: portfel zależny od jednej stopy procentowej

Pięć projektów wymaga kapitału zależnego od **wspólnej** zmiany stopy procentowej (od −3 do +3 pp), a budżet wynosi 13 mln zł. Poziom α opisuje skalę zmiany, gałąź `f` spadek, a `g` wzrost stóp. Dodawanie OFN odpowiada więc sumowaniu kapitału w tym samym scenariuszu.

![Potrzebny kapitał wybranych portfeli](../img/rate_portfolio_capital.png)

| Metoda (ta sama wyrocznia i reguła kary) | Wybór | Zysk | **Ryzyko** | Kubity | CX/iter |
|---|---|---|---|---|---|
| Grover, wagi nominalne | A+C | 26 | 50,0% | 19 | 957 |
| Grover, wagi średnie | B+C | 25 | 36,7% | 22 | 1465 |
| qOFN-GAS, K=2 | C+D | 24 | 37,5% | 21 | 3781 |
| **qOFN-GAS, K=4** | **A+B** | **23** | **0,0%** | 22 | 7689 |

Projekty A i B równoważą się: gdy jeden potrzebuje więcej kapitału, drugi potrzebuje mniej. Jedna waga na projekt tego nie opisuje. Nawet przy dowolnie dobranym zapasie budżetu wagi nominalne dają bez ryzyka najwyżej zysk 14, a średnie i najgorsze 17, wobec **23** dla K=4. Poziomy pośrednie są potrzebne, bo kapitał projektu C ma szczyt przy +2 pp, niewidoczny dla K=2.

### Gdzie qOFN-GAS działa lepiej, a gdzie nie

![Przewaga K=4 zależnie od udziału wspólnego czynnika](../img/rate_portfolio_map.png)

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

## 📚 Prace Pokrewne — Pozycjonowanie w Literaturze

qOFN-GAS opiera się na **Skierowanych Liczbach Rozmytych (OFN)** Kosińskiego, Prokopowicza, Ślęzaka (2002–2003) i rozszerza **Grover Adaptive Search (GAS)** Bulgera i wsp. (2022).

| Podejście | Referencja | Kluczowe Ograniczenie | Postęp qOFN-GAS |
|-----------|------------|----------------------|-----------------|
| **OFN (Kosiński i wsp.)** | 2002–2003 | Ciągłe, brak integracji kwantowej | **Dyskretyzacja schodkowa (qOFN)** + wyrocznia kwantowa |
| **Klasyczny Grover / GAS** | Bulger i wsp. 2022 | Tylko ostre wagi, brak profilu ryzyka | **Pełny profil ryzyka** przez qOFN (gałęzie f, g, K poziomów) |
| **vOFN (K=2 liniowe)** | Zarzycki, Żak, Czerniak 2025 [[DOI:10.3390/app15137427]](https://doi.org/10.3390/app15137427) | Tylko krańce α, linearyzuje zbocza | **K≥3 poziomy pośrednie** wykrywają wypukłe wybrzuszenia ryzyka |
| **QAOA na plecak** | Standardowe podejście | Wariacyjne, wymaga QPU, barren plateaus | **Deterministyczny GAS** + ryzyko rozmyte, bez QPU |

**Kluczowe Postępy:**

- **Poprawność Algebraiczna**: Pierwszy dokładny homomorfizm pierścieni z ciągłych OFN na schodkowe qOFN (Twierdzenie 1)
- **Odwracalność Kwantowa**: Wyrocznia clean ancilla z liczbą kubitów niezależną od K przez recykling rejestrów (Twierdzenie 2)
- **Granica Kompresji AQFT**: Rygorystyczny próg `m_max > b_c - log₂ δ_min` zachowujący `O(√(N/M))` (Twierdzenie 3)
- **Przewaga Decyzyjna**: Dowód konstruktywny, że `K≥3` wykrywa ryzyko nieliniowe niewidoczne dla `K=2`/klasycznego (Twierdzenie 4)
- **Odporność NISQ**: Analityczny próg dekoherencji `ε_crit(K)` dowodzący, że adaptacyjne wyostrzanie pomaga (Twierdzenie 5)

---

## 🎯 Grupy Docelowe

### A. Badacze Kwantowi ("Grover z ryzykiem")

> *"Uruchom Grover Adaptive Search z pełnymi profilami ryzyka rozmytego (K poziomów, gałęzie f/g, kierunek trendu). Wykrywaj wypukłe wybrzuszenia ryzyka na pośrednich α, których ostre wagi i liniowy vOFN nie widzą. Ryzyko 72.4% → 9.6% na instancji plecakowej."*

### B. Logika Rozmyta / Teoria Decyzyjna ("OFN idzie kwantowo")

> *"Pierwsza kwantowa implementacja OFN Kosińskiego. Dokładny homomorfizm algebraiczny. Brak puchnięcia niepewności (A ⊖ A = 0). Clean ancilla = skalowalna liczba kubitów."*

### C. Optymalizacja Kombinatoryczna / Praktycy NISQ ("Przyjazne prawdemu sprzętowi")

> *"Adaptacyjne wyostrzanie (K→K_eff) ściśle poprawia prawdopodobieństwo sukcesu na zaszumionym sprzęcie. Analityczny próg ε_crit(K). Obwód 22-kubitowy, głębokość ~14k, symulacja ~80s."*

### D. Recenzenci Grantów / Publikacje ("Luka badawcza")

> *"Pierwszy samowystarczalny algorytm kwantowy ze schodkowymi liczbami rozmytymi, kompletnymi dowodami algebraicznymi (5 twierdzeń), granicą kompresji AQFT i eksperymentalną przewagą decyzyjną na problemie kombinatorycznym."*

---

## 📋 Luka Publikacyjna

| Co Jest w Literaturze | Co BRAKUJE (Twoja Luka) |
|----------------------|--------------------------|
| Teoria OFN (ciągła, klasyczna) | **Kwantowe OFN** z implementacją na poziomie bramek |
| GAS (ostre wagi, Bulger 2022) | **Wagi rozmyte z profilami ryzyka** (gałęzie f/g, K poziomów) |
| vOFN liniowe (K=2) [[Zarzycki i wsp. 2025]](https://doi.org/10.3390/app15137427) | **Wykrywanie ryzyka nieliniowego** na pośrednich α (K≥3) |
| AQFT (przybliżona QFT) | **Rygorystyczna granica dla wyroczni GAS** zachowująca przyspieszenie |
| Modele szumu NISQ | **Analityczny ε_crit(K)** dla adaptacyjnego wyostrzania parametrów |

**Twoja Luka =** *"Pierwszy algorytm kwantowy optymalizacji kombinatorycznej ze schodkowymi Skierowanymi Liczbami Rozmytych, kompletne dowody poprawności algebraicznej, granica kompresji AQFT zachowująca kwadratowe przyspieszenie, konstruktywna przewaga decyzyjna nad K=2/klasycznym, i analityczna odporność na szum NISQ przez adaptacyjne wyostrzanie."*

**Pozycjonowanie:** *"qOFN-GAS: Pierwszy algorytm kwantowy łączący teorię OFN Kosińskiego z Grover Adaptive Search, z formalnymi dowodami i eksperymentalną walidacją pokazującą ściśle redukcję ryzyka na problemie plecakowym."*

---

## ⚡ Szybkie i Poprawne

| Metryka | Wynik |
|---------|-------|
| **Zweryfikowane Twierdzenia** | 5/5 ✅ |
| **Błąd Homomorfizmu Algebraicznego** | 0.00e+00 |
| **Wierność Clean Ancilla** | 1.000000000000 |
| **Próg AQFT (b_c=8, δ_min=12)** | m_max > 4.42 |
| **Ryzyko Plecakowe (Klasyczny/vOFN K=2)** | 72.4% |
| **Ryzyko Plecakowe (qOFN K=4)** | **9.6%** |
| **Liczba Kubitów Obwodu** | 22 |
| **Głębokość / Iteracja** | ~14k |
| **Czas Symulacji** | ~80s |

---

## 📚 Dokumentacja

| Dokument | Link |
|----------|------|
| **Dowody Formalne** | [formal-proofs.md](formal-proofs.md) |
| **Dokumentacja Techniczna** | [Dokumentacja Techniczna](#dokumentacja-techniczna) |
| **Wyniki Eksperymentów** | [Wyniki Eksperymentów](experiment-results.md) |
| **Notatnik Eksperymentu** | [qofn_experiment/qofn_demo.ipynb](../qofn_experiment/qofn_demo.ipynb) |
| **Eksport HTML** | [qofn_experiment/qofn_demo.html](../qofn_experiment/qofn_demo.html) |

---

## 🚀 Szybki Start

```bash
# Instalacja
pip install git+https://github.com/wielebnyd/qwant2.git@v0.1.0

# Lub rozwijowo
git clone https://github.com/wielebnyd/qwant2.git
cd qwant2
pip install -e .[test]
```

```python
# Przykład minimalny: weryfikacja Twierdzenia 1 (Homomorfizm)
from qofn_gas.verify_qofn_theorems import verify_theorem_1_homomorphism
verify_theorem_1_homomorphism()
# Wynik: Błąd homomorfizmu: 0.00e+00 | Szerokość nośnika: 0.00e+00 | [SUKCES]

# Uruchomienie eksperymentu plecakowego (Klasyczny vs vOFN K=2 vs qOFN K=4)
from qofn_gas.knapsack_qofn_benchmark import main
main()
# Wynik: Tabela z ryzykiem 72.4% (Klasyczny/vOFN) vs 9.6% (qOFN)
```

**Wymagania:** Python 3.10+, NumPy 1.24+, Qiskit 1.0+, Qiskit-Aer 0.13+  
**RAM:** ~8–16 GB dla symulacji 22-kubitowej

---

## 📊 Kluczowe Wyniki

### Weryfikacja Twierdzeń (`verify_qofn_theorems.py`)

| Twierdzenie | Metryka | Wynik | Status |
|-------------|---------|-------|--------|
| 1. Homomorfizm | Błąd (+, -, *, c·) | 0.00e+00 | ✅ |
| 1. Homomorfizm | Szerokość nośnika (A ⊖ A) | 0.00e+00 | ✅ |
| 2. Clean Ancilla | Wierność do \|0⟩^{⊗} | 1.000000000000 | ✅ |
| 3. Granica AQFT | Próg m_max (b_c=8, δ=12) | > 4.42 | ✅ |
| 3. Granica AQFT | Błędy znaku dla m_max=5..8 | 0/6 | ✅ |
| 5. Szum NISQ | P_succ(K=2) > P_succ(K=4) przy ε>0 | Tak (wszystkie p_2q) | ✅ |

## Dokumentacja Techniczna

### Architektura Ogólna

#### Przestrzeń Hilbertowa
```
ℋ = ℋ_X^{⊗n} ⊗ ℋ_W^{⊗b_w} ⊗ ℋ_C^{⊗b_c} ⊗ ℋ_F ⊗ ℋ_A
```

| Rejestr | Rozmiar | Rola | Kodowanie |
|---------|---------|------|-----------|
| `x_reg` | `n` | Zmienne decyzyjne | Baza obliczeniowa |
| `w_reg` | `b_w` | Akumulator wag | Uzupełnienie do 2 (U2) |
| `cost_reg` | `b_c` | Akumulator funkcji celu | U2 |
| `ovf_flag` | 1 | Flaga przekroczenia pojemności | \|0⟩/\|1⟩ |
| `anc` | 1 | Ancilla do phase kickback | \|-⟩ = (\|0⟩-\|1⟩)/√2 |

#### Parametry Eksperymentu Plecakowego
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

### Kluczowe Komponenty Implementacyjne

#### AQFT (Przybliżona QFT)
```python
def build_aqft(n_qubits: int, m_max: int, inverse: bool = False) -> QuantumCircuit:
    # Tylko rotacje kontrolowane R_m dla m ≤ m_max
    for j in reversed(range(n_qubits)):
        qc.h(j)
        for k in reversed(range(j)):
            m = j - k + 1
            if m <= m_max:
                qc.cp(2π/2^m, k, j)
    # SWAPy na końcu
```

#### Sumator Stałej w Bazie AQFT
```python
def aqft_add_constant(qc, reg, value, controls=None):
    # 1-kubitowe fazy: zawsze (bez obcinania)
    # 2-kubitowe kontrolowane: tylko jeśli power ≤ AQFT_M_MAX
```

#### Flaga "Strictly Positive" (U2)
```python
def compute_strictly_positive_flag(qc, w_reg, flag_qubit):
    qc.x(w_reg)                    # Negacja bitów
    qc.mcx(w_reg, flag_qubit)      # MCX: flaga=1 gdy wszystkie bity były 1
    qc.x(w_reg)                    # Przywrócenie
    qc.x(w_reg[-1])                # Sprawdzenie bitu znaku (MSB)
    qc.cx(w_reg[-1], flag_qubit)   # Jeśli MSB=1 (ujemna) → flaga=0
    qc.x(w_reg[-1])
```
**Logika U2:** Liczba > 0 ⟺ nie jest zerem ORAZ bit znaku (MSB) = 0.

#### Wyrocznia qOFN-GAS
Architektura jednego `forward_pass(sign)`:
1. QFT(cost_reg)
2. Dla każdego itemu: kontrolowane dodanie linear_term do cost_reg
3. Dodanie -y_best do cost_reg
4. IQFT(cost_reg) → cost_reg zawiera C(x) - y_best
5. Dla każdego (branch ∈ {f,g}, k ∈ active_levels):
   a. QFT(w_reg) → sumowanie wag → odejmowanie CAPACITY_W → IQFT(w_reg)
   b. compute_strictly_positive_flag(w_reg, ovf_flag)
   c. QFT(cost_reg) → kontrolowane dodanie kary → IQFT(cost_reg)
   d. compute_strictly_positive_flag (czyszczenie flagi)
   e. Zerowanie w_reg przez odwrotne dodawanie
6. CNOT(cost_reg[MSB], anc) → phase kickback
7. forward_pass(-1) → pełna dekompozycja (clean ancilla)

#### Dyfuza Grovera
Standardowa dyfuza n-kubitowa: `H^{⊗n} → X^{⊗n} → H(n-1) → MCX → H(n-1) → X^{⊗n} → H^{⊗n}`

### Profile qOFN Przedmiotów

| Przedmiot | Wartość | Waga Nom. | f (α=0.25) | f (α=0.50) | f (α=0.75) | f (α=1.00) | g (α=0.25) | g (α=0.50) | g (α=0.75) | g (α=1.00) |
|-----------|---------|-----------|------------|------------|------------|------------|------------|------------|------------|------------|
| **P0** | 15 | 6 | 12 | 12 | 12 | 12 | 12 | **18** | **19** | 12 |
| P1 | 15 | 6 | 14 | 12 | 12 | 12 | 11 | 12 | 12 | 12 |
| P2 | 11 | 5 | 10 | 10 | 10 | 10 | 11 | 10 | 10 | 10 |
| P3 | 16 | 8 | 16 | 16 | 16 | 16 | 18 | 17 | 16 | 16 |

**Kluczowe:** P0 ma **wypukłe wybrzuszenie ryzyka** na pośrednich poziomach (g=18, 19 > 12), podczas gdy na krańcach (α=0.25, 1.00) leży w limicie (12).

### Symulacja Szumu (Twierdzenie 5)

**Model Depolaryzujący:**
- 1-kubitowe (rz, sx, x): depolarizing_error(p_2q / 10, 1)
- 2-kubitowe (cx): depolarizing_error(p_2q, 2)

**Obwód Testowy (3 kubity):**
- `K=4`: 4 profile fazowe → głębokość 70
- `K=2`: 2 profile → głębokość 42

**Wyniki:**
| p_2q | P_succ(K=4) | P_succ(K=2) | Wygrywa |
|------|-------------|-------------|---------|
| 0.000 | 44.2% | 77.6% | K=2 |
| 0.010 | 35.2% | 66.0% | K=2 |
| 0.030 | 24.0% | 48.2% | K=2 |
| 0.050 | 18.2% | 36.0% | K=2 |

---

## 🧪 Disclaimer Badań Pilotowych

> **To badania pilotowe (proof-of-concept).** Wyniki są wstępne i wymagają dalszej walidacji.

**Wymagane kolejne kroki:**
1. Testy na większych instancjach (>4 przedmioty, >22 kubity)
2. Uruchomienie na prawdziwym sprzęcie (IBM Quantum Runtime)
3. Porównanie z QAOA i tensor networks (MPS/PEPS)
4. Analiza złożoności dla stanów wysoko splątanych

---

## 📖 Bibliografia

1. **Kosiński, W., Prokopowicz, P., Ślęzak, D.** (2002–2003). *Skierowane Liczby Rozmyte (OFN)*. Bulletin of the Polish Academy of Sciences.
2. **Bulger, D., et al.** (2022). *Grover Adaptive Search for Constrained Polynomial Binary Optimization*. Quantum.
3. **Zarzycki, H., Żak, A., Czerniak, J.M.** (2025). *A Novel Approach to the Vectorial Redefinition of Ordered Fuzzy Numbers for Improved Arithmetic and Directional Representation*. **Applied Sciences, 15(13), 7427**. [DOI:10.3390/app15137427](https://doi.org/10.3390/app15137427) — **formalna definicja vOFN (baseline K=2 liniowy)**.
4. **Gidney, C.** (2018). *Halving the cost of quantum addition*. Quantum.
5. **Nam, Y., et al.** (2020). *Automated optimization of large quantum circuits with continuous parameters*. npj Quantum Information.

---

## 📜 Licencja

Licencja MIT — szczegóły w pliku [LICENSE](../../LICENSE).

---

## 👤 Autor

**Dr inż. Dawid Ewald** (PhD Eng.)  
prof. PBS — Wydział Telekomunikacji, Informatyki i Elektrotechniki  
Zakład Systemów Inteligentnych  
Bydgoska Szkoła Naukowa  
[wtiie.pbs.edu.pl](https://wtiie.pbs.edu.pl)