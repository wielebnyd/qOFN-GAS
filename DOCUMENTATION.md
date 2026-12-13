# Dokumentacja Techniczna qOFN-GAS

## 1. Architektura Ogólna

### 1.1 Przestrzeń Hilbertowa
Układ kwantowy działa w przestrzeni:
```
ℋ = ℋ_X^{⊗n} ⊗ ℋ_W^{⊗b_w} ⊗ ℋ_C^{⊗b_c} ⊗ ℋ_F ⊗ ℋ_A
```
| Rejestr | Rozmiar | Rola | Kodowanie |
|---------|---------|------|-----------|
| `x_reg` | `n` | Zmienne decyzyjne (wybór przedmiotów) | Baza obliczeniowa |
| `w_reg` | `b_w` | Akumulator wag (suma wag qOFN) | Uzupełnienie do 2 (U2) |
| `cost_reg` | `b_c` | Akumulator funkcji celu | U2 |
| `ovf_flag` | 1 | Flaga przekroczenia pojemności | `|0⟩`/`|1⟩` |
| `anc` | 1 | Ancilla do phase kickback | `|-⟩ = (|0⟩-|1⟩)/√2` |

### 1.2 Parametry eksperymentu plecakowego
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

## 2. Kluczowe Komponenty Implementacyjne

### 2.1 AQFT (Approximate QFT)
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
**Zastosowanie:** Sumator w bazie Fouriera z obcięciem drobnych rotacji.

### 2.2 Sumator Stałej w AQFT
```python
def aqft_add_constant(qc, reg, value, controls=None):
    # 1-kubitowe fazy: zawsze (bez obcinania)
    # 2-kubitowe kontrolowane: tylko jeśli power ≤ AQFT_M_MAX
```
To gwarantuje, że błędy obcinania wpływać mogą tylko na **kontrolowane** rotacje dwukubitowe.

### 2.3 Flaga "Strictly Positive" (U2)
```python
def compute_strictly_positive_flag(qc, w_reg, flag_qubit):
    qc.x(w_reg)                    # Negacja bitów
    qc.mcx(w_reg, flag_qubit)      # MCX: flaga=1 gdy wszystkie bity były 1 (czyli oryginał = 0...0)
    qc.x(w_reg)                    # Przywrócenie
    qc.x(w_reg[-1])                # Sprawdzenie bitu znaku (MSB)
    qc.cx(w_reg[-1], flag_qubit)   # Jeśli MSB=1 (liczba ujemna) -> flaga=0
    qc.x(w_reg[-1])
```
**Logika U2:** Liczba > 0 ⟺ nie jest zerem I bit znaku (MSB) = 0.

### 2.4 Wyrocznia qOFN-GAS
Architektura jednego `forward_pass(sign)`:
```
1. QFT(cost_reg)
2. Dla każdego item: kontrolowane dodanie linear_term do cost_reg
3. Dodanie -y_best do cost_reg
4. IQFT(cost_reg)  → cost_reg zawiera C(x) - y_best

5. Dla każdego (branch ∈ {f,g}, k ∈ active_levels):
   a. QFT(w_reg)
   b. Sumowanie wag itemów na poziomie k do w_reg
   c. Odejmowanie CAPACITY_W
   d. IQFT(w_reg)  → w_reg zawiera nadwyżkę wag
   e. compute_strictly_positive_flag(w_reg, ovf_flag)
   f. QFT(cost_reg)
   g. Kontrolowane dodanie penalty * nadwyżka do cost_reg (sterowane ovf_flag i bitami w_reg)
   h. IQFT(cost_reg)
   i. compute_strictly_positive_flag(w_reg, ovf_flag)  [czyszczenie flagi]
   j. QFT(w_reg) → dodanie CAPACITY_W → odejmowanie wag → IQFT(w_reg)  [zerowanie w_reg]

6. Po wszystkich 2K krokach: cost_reg ma (C(x) - y_best) mod 2^b_c
7. CNOT(cost_reg[MSB], anc) → phase kickback na |-⟩
8. forward_pass(-1) → odwracanie całości (clean ancilla)
```

### 2.5 Dyfuza Grovera
Standardowy diffuser o `n` kubitach:
```
H^{⊗n} → X^{⊗n} → H(n-1) → MCX(0..n-2, n-1) → H(n-1) → X^{⊗n} → H^{⊗n}
```

---

## 3. Profile qOFN Przedmiotów (Eksperyment Plecakowy)

### 3.1 Definicje
Dla każdego przedmiotu `i`:
- `qofn_w["f"][k]` — waga wznosząca na poziomie `α_k`
- `qofn_w["g"][k]` — waga opadająca na poziomie `α_k`
- `Δ_i[k] = g[k] - f[k]` — skierowanie (trend) na poziomie `k`

### 3.2 Tabela Profilów (po przeliczeniu na SCALE=2, oryginalne wartości /2)

| Item | Wartość | Waga nom. | f (α=0.25) | f (α=0.50) | f (α=0.75) | f (α=1.00) | g (α=0.25) | g (α=0.50) | g (α=0.75) | g (α=1.00) | Δ na α=0.50 |
|------|---------|-----------|------------|------------|------------|------------|------------|------------|------------|------------|-------------|
| **P0** | 15 | 6 | 12 | 12 | 12 | 12 | 12 | **18** | **19** | 12 | **+6, +7** |
| P1 | 15 | 6 | 14 | 12 | 12 | 12 | 11 | 12 | 12 | 12 | -2, 0, 0 |
| P2 | 11 | 5 | 10 | 10 | 10 | 10 | 11 | 10 | 10 | 10 | +1, 0, 0 |
| P3 | 16 | 8 | 16 | 16 | 16 | 16 | 18 | 17 | 16 | 16 | +2, +1, 0 |

**Kluczowa obserwacja:** P0 ma **wypukłe wybrzuszenie ryzyka** na pośrednich poziomach (g=18, 19 > 12), podczas gdy na krańcach (α=0.25, 1.00) leży w limicie (12).

### 3.3 Funkcja Kosztu
```python
def eval_cost_exact(bits, active_levels, penalty_weights, lambda_dir=1):
    total = 0
    # Wartość + kierunek
    for i, item in enumerate(items):
        if bits[i]:
            dir_sum = sum(item["qofn_w"]["g"][k] - item["qofn_w"]["f"][k] for k in active_levels)
            dir_term = round(dir_sum * 2.0 / len(active_levels))
            total += -SCALE * item["value"] + lambda_dir * dir_term
    # kary za przekroczenie pojemności na każdym poziomie i gałęzi
    for branch in ["f", "g"]:
        for idx, k in enumerate(active_levels):
            w_sum = sum(bits[i] * items[i]["qofn_w"][branch][k] for i in range(N_ITEMS))
            if w_sum > CAPACITY_W:
                total += penalty_weights[idx] * (w_sum - CAPACITY_W)
    return total
```

**Dla instancji:**
- `active_levels = [0, 1, 2, 3]` (K=4), `penalty_weights = [2, 4, 4, 4]`
- P0+P1: `dir_term` ≈ 0, ale kary na α=0.50, 0.75 (branch g) = 4×6 + 4×7 = 52 → koszt wysoki
- P1+P2: brak kar, `dir_term` mały/ujemny → koszt niższy (lepszy)

---

## 4. Symulacja Szumu (Twierdzenie 5)

### 4.1 Model Depolaryzujący
```python
NoiseModel():
    - 1-kubitowe (rz, sx, x): depolarizing_error(p_2q / 10, 1)
    - 2-kubitowe (cx): depolarizing_error(p_2q, 2)
```

### 4.2 Obwód Testowy (3 kubity)
- `K=4`: 4 profile fazowe (α=101, 100, 111, 001) o wagach 1.0, 0.75, 0.50, 0.25 → głębokość 70
- `K=2`: 2 profile (α=101, 100) o wagach 1.0, 0.15 → głębokość 42

### 4.3 Wyniki
| p_2q | P_succ(K=4) | P_succ(K=2) | Wygrywa |
|------|-------------|-------------|---------|
| 0.000 | 44.2% | 77.6% | K=2 |
| 0.010 | 35.2% | 66.0% | K=2 |
| 0.030 | 24.0% | 48.2% | K=2 |
| 0.050 | 18.2% | 36.0% | K=2 |

**Interpretacja:** Dla każdego `p_2q > 0` (czyli `ε > ε_crit`), wyostrzony profil `K=2` daje wyższe `P_succ` mimo niższego kontrastu fazowego idealnego. To potwierdza Twierdzenie 5.

---

## 5. Analiza Złożoności

### 5.1 Liczba Kubitów
```
Q = n + b_w + b_c + 2
  = O(n + log₂(n W_max) + log₂(K n W_max))
```
**Kluczowe:** `b_w` **nie zależy od K** (recykling rejestru wag). To dowód Twierdzenia 2.

### 5.2 Głębość Obwodu (szacunkowo)
| Komponent | Skalowanie |
|-----------|------------|
| AQFT (b_c) | O(b_c · m_max) |
| AQFT (b_w) | O(b_w · m_max) |
| Sumatory kontrolowane | O(n · b_c + 2K · n · b_w) |
| MCX (flaga) | O(b_w) |
| Dyfuza | O(n) |
| **Razem/iteracja** | **O(K · n · max(b_w, b_c))** |

Dla parametrów eksperymentu: `K=4, n=4, b_w=7, b_c=9, m_max=5` → ~14k CX, głębokość ~14k.

### 5.3 Złożoność Zapytań
Z Twierdzenia 3: `r = ⌊π/4 √(N/M)⌋` iteracji Grovera → **kwadratowe przyspieszenie** zachowane pod warunkiem `m_max > b_c - log₂ δ_min`.

---

## 6. Instrukcje Rozwojowe

### 6.1 Uruchamianie Testów
```bash
# Weryfikacja twierdzeń
python verify_qofn_theorems.py

# Benchmark plecakowy
python knapsack_qofn_benchmark.py
```

### 6.2 Modyfikacja Parametrów
W `knapsack_qofn_benchmark.py`:
```python
# Zmiana instancji problemu
items_knapsack = [...]
SCALE = 2
ALPHA_LEVELS = [0.25, 0.50, 0.75, 1.00]
CAPACITY_W = 12 * SCALE

# Zmiana precyzji AQFT
AQFT_M_MAX = 5

# Zmiana rejestrów
BITS_W = 7
BITS_COST = 9
```

W `verify_qofn_theorems.py`:
```python
# Test Twierdzenia 3: progi m_max
for m_max in [2, 3, 4, 5, 6, 8]:
    ...

# Test Twierdzenia 5: siła szumu
for p_2q in [0.0, 0.01, 0.03, 0.05]:
    ...
```

### 6.3 Dodawanie Nowych Twierdzeń
1. Dopisz dowód do `formalne_dowody_matematyczne_qofn_gas.md`
2. Zaimplementuj funkcję `verify_theorem_X()` w `verify_qofn_theorems.py`
3. Dodaj wywołanie w `if __name__ == "__main__":`

---

## 7. Rozwiązywanie Problemów

| Problem | Rozwiązanie |
|---------|-------------|
| `MemoryError` przy 22 kubitach | Zmniejsz `BITS_COST` do 8 lub `shots` do 128 |
| `qiskit` import error | `pip install --upgrade qiskit qiskit-aer` |
| Długi czas symulacji | Użyj `AerSimulator(method="statevector")` dla mniejszych obwodów |
| Błędy znaku w Twierdzeniu 3 | Zwiększ `AQFT_M_MAX` lub `BITS_COST` |

---

## 8. Rozszerzenia (Prace Przyszłe)

1. **Realny hardware** — uruchomienie na IBM Quantum (FakeBackend + runtime)
2. **Adaptacyjne K** — dynamiczna zmiana `active_levels` w pętli GAS w zależności od szumu
3. **Inne problemy** — TSP, graph coloring, portfolio optimization z qOFN
4. **Error mitigation** — ZNE, CDR na wyjściu wyroczni
5. **Porównanie z QAOA** — hybrydowe podejście qOFN + wariacyjne

---

## 9. Referencje

1. Kosiński, W., Prokopowicz, P., Ślęzak, D. (2002–2003). *Ordered Fuzzy Numbers*.  
2. Bulger, D., et al. (2022). *Grover Adaptive Search for Constrained Polynomial Binary Optimization*.  
3. Gidney, C. (2018). *Halving the cost of quantum addition*.  
4. Nam, Y., et al. (2020). *Automated optimization of large quantum circuits with continuous parameters*.  
5. Qiskit Documentation: *AerSimulator, NoiseModel, QFTGate*.