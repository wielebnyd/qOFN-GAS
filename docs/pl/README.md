# qOFN-GAS: kwantowy algorytm Grovera ze schodkowymi skierowanymi liczbami rozmytymi

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green)](https://github.com/wielebnyd/qOFN-GAS/blob/main/LICENSE)
[![Qiskit](https://img.shields.io/badge/Qiskit-1.0%2B-purple)](https://qiskit.org/)
[![Status](https://img.shields.io/badge/Status-Pilot%20Research-yellow)](https://github.com/wielebnyd/qOFN-GAS)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25165958.svg)](https://doi.org/10.5281/zenodo.25165958)

[🇬🇧 English](../en/README.md) | **🇵🇱 Polski**

---

## 🔬 Co jest wykazane, a co nie

| # | Teza | Status |
|---|---|---|
| 1 | Próbkowanie OFN na siatce poziomów α zachowuje dokładnie +, −, · | Udowodnione (elementarne) |
| 2 | Wyrocznia oznacza dokładnie stany z C(x) < y_best i przywraca rejestry robocze do \|0⟩ | Udowodnione dla dokładnej QFT; potwierdzone symulacją pełnego obwodu |
| 2 | Liczba kubitów rośnie tylko logarytmicznie z K | Udowodnione |
| 3 | Obcięcie AQFT zmienia prawdopodobieństwo sukcesu najwyżej o 4rΦ, gdzie Φ to suma pominiętych kątów | Udowodnione |
| 4 | Przy wspólnym czynniku ryzyka dopuszczalność na siatce α ogranicza przekroczenie wszędzie | Udowodnione |
| 4 | K=4 może wygrać z Groverem z jedną wagą na przedmiot przy dowolnym zapasie budżetu | Pokazane na jednej instancji; wsparte losowymi portfelami |
| 5 | Poziom szumu, powyżej którego wygrywa płytszy obwód | Wzór udowodniony tylko dla globalnego szumu depolaryzującego |
| – | Przewaga nad optymalizacją klasyczną | **Nie wykazano** |
| – | Odporność qOFN-GAS na szum prawdziwego sprzętu | **Nie wykazano** |

---

## ⚠️ Korekta wersji 1.0.0

Wyników i tez wersji 1.0.0 nie należy cytować. Wersja 2.0.0 poprawia:

- **Wyrocznię:** 9-bitowy rejestr kosztu się przepełniał, a obcięcie AQFT usuwało całe rotacje, więc przy `y_best = 0` zły znak dostawało 8 z 16 stanów. Opublikowany wybór wynikał z klasycznej oceny 256 próbek z 16 stanów.
- **„Ryzyko 72,4% → 9,6%”:** porównanie dotyczyło modeli o różnych sumach kar. Przy równej sumie K=2 wybiera to samo co K=4.
- **Twierdzenie 3:** próg `m_max > b_c − log₂ δ_min` zostaje wycofany. W GAS `y_best` jest osiągniętym kosztem, więc `δ_min = 0`.
- **Twierdzenie 4:** teza o ścisłej dominacji („właściwy nadzbiór”) zostaje wycofana. Skończona siatka może pominąć szczyt między poziomami.
- **Twierdzenie 5:** eksperyment nie pokazywał progu szumu, bo K=2 wygrywało już bez szumu.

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

## 📚 Prace pokrewne

qOFN-GAS łączy skierowane liczby rozmyte (OFN) [1] z algorytmem Grover Adaptive Search [2].

| Podejście | Związek z tą pracą |
|---|---|
| OFN [1] | Źródło algebry; qOFN próbkuje ją na K poziomach |
| SOFN, schodkowe skierowane liczby rozmyte [7, 8] | Wprowadzone przez Kosińskiego i współautorów. qOFN używa tej samej przestrzeni liczb i tych samych działań, więc sam typ liczby nie jest nowy |
| Formalna teoria qOFN [9] | Definicje, oszacowania błędu i dowody, w większości sprawdzone maszynowo w Rocq |
| GAS [2] | Procedura przeszukiwania, używana bez zmian |
| vOFN [3] | Liczba zadana czterema punktami krańcowymi; tutaj model K=2 |
| Kwantowe obliczenia na liczbach rozmytych [4] | Wcześniejsza praca: zdyskretyzowane liczby rozmyte w rejestrze kwantowym i ich dodawanie |

Wkładem jest odwracalna wyrocznia GAS dla schodkowych OFN (qOFN) oraz analiza, kiedy K≥3 pomaga. Nie wykonano systematycznego przeglądu literatury, dlatego nie zgłaszamy pierwszeństwa.

---

## Dokumentacja techniczna

| Rejestr | Rozmiar | Rola |
|---|---|---|
| `x` | n | zmienne decyzyjne |
| `w` | b_w | nadwyżka wagi ponad pojemność (U2) |
| `cost` | b_c | C(x) − y_best (U2) |
| `ovf` | 1 | flaga: nadwyżka > 0 |
| `anc` | 1 | phase kickback, stan \|−⟩ |

`CostModel.register_widths()` wylicza b_w i b_c z danych, więc żadna osiągalna wartość się nie przepełnia.

Wyrocznia ma postać O = C† · CNOT(bit znaku → anc) · C. Operator C:

1. przenosi `cost` do bazy Fouriera, dodaje składniki przedmiotów i −y_best;
2. dla każdej gałęzi i poziomu liczy nadwyżkę w `w`, ustawia `ovf`, dodaje karę do `cost`, po czym cofa `ovf` i `w`;
3. wraca z `cost` do bazy obliczeniowej.

C† jest dokładną odwrotnością C także przy obciętej AQFT. Domyślnie (`AQFT_M_MAX = None`) QFT jest dokładna. `simulate_oracle` uruchamia pełny obwód i podaje liczbę złych znaków, powrót rejestrów do \|0⟩ i prawdopodobieństwo sukcesu.

`grover_adaptive_search` wykonuje jeden pomiar na uruchomienie, losuje liczbę iteracji i liczy zapytania do wyroczni.

---

## 🚀 Szybki start

```bash
git clone https://github.com/wielebnyd/qOFN-GAS.git
cd qOFN-GAS
pip install -e .[test]

python -m qofn_gas.rate_portfolio_benchmark   # główny przykład, ok. 2 min
python -m qofn_gas.verify_qofn_theorems       # numeryczne sprawdzenie twierdzeń
pytest                                        # szybkie testy
pytest -m slow                                # pełne symulacje wyroczni, 19-24 kubity
```

Wymagania: Python 3.10+, NumPy 1.24+, Qiskit 1.0+, Qiskit Aer 0.13+. Symulacje do 24 kubitów potrzebują ok. 1 GB RAM. Plecak z 4 przedmiotami z wersji 1.0.0 pozostał jako `qofn_gas.knapsack_qofn_benchmark` (ok. 6 min).

---

## 📄 Dokumentacja

- [Dowody formalne](formal-proofs.md)
- [Wyniki eksperymentów](experiment-results.md)
- [Notatnik demonstracyjny](../../qofn_experiment/qofn_demo.ipynb)

---

## 🧪 Ograniczenia

To badania pilotowe. Nadal potrzebne są:

1. Dane rzeczywiste ze znanym wspólnym czynnikiem ryzyka.
2. Porównanie z silnymi metodami klasycznymi (programowanie dynamiczne, MIP, scenariusze), QAOA i sieciami tensorowymi.
3. Większe instancje i koszt w bramkach, a nie tylko w zapytaniach.
4. Uruchomienie na sprzęcie. Przy ok. 7700 bramkach CX na iterację jest to nierealne bez korekcji błędów.

---

## 📖 Bibliografia

1. Kosiński, W., Prokopowicz, P., Ślęzak, D. (2003). *Ordered fuzzy numbers*. Bulletin of the Polish Academy of Sciences, Ser. Sci. Math., 51(3), 327–338.
2. Gilliam, A., Woerner, S., Gonciulea, C. (2021). *Grover Adaptive Search for Constrained Polynomial Binary Optimization*. Quantum, 5, 428. [DOI:10.22331/q-2021-04-08-428](https://doi.org/10.22331/q-2021-04-08-428)
3. Zarzycki, H., Żak, A., Czerniak, J.M. (2025). *A Novel Approach to the Vectorial Redefinition of Ordered Fuzzy Numbers for Improved Arithmetic and Directional Representation*. Applied Sciences, 15(13), 7427. [DOI:10.3390/app15137427](https://doi.org/10.3390/app15137427)
4. D'hooghe, B., Pykacz, J., Zapatrin, R.R. (2004). *Quantum Computation of Fuzzy Numbers*. International Journal of Theoretical Physics, 43, 1423–1432. [DOI:10.1023/B:IJTP.0000048625.57350.4f](https://doi.org/10.1023/B:IJTP.0000048625.57350.4f)
5. Gidney, C. (2018). *Halving the cost of quantum addition*. Quantum, 2, 74.
6. Nam, Y., Ross, N.J., Su, Y., Childs, A.M., Maslov, D. (2018). *Automated optimization of large quantum circuits with continuous parameters*. npj Quantum Information, 4, 23. [DOI:10.1038/s41534-018-0072-4](https://doi.org/10.1038/s41534-018-0072-4)
7. Kosiński, W., Węgrzyn-Wolska, K. (2012). *Step Fuzzy Numbers and Neural Networks in Defuzzification Functional Approximation*. In: Advances in Intelligent Modelling and Simulation, Springer, 25–41. [DOI:10.1007/978-3-642-30154-4_2](https://doi.org/10.1007/978-3-642-30154-4_2)
8. Kosiński, W.K., Kosiński, W., Kościeński, K. (2013). *Ordered Fuzzy Numbers Approach to an Investment Project Evaluation*. Management and Production Engineering Review, 4(2), 50–62. [DOI:10.2478/mper-2013-0015](https://doi.org/10.2478/mper-2013-0015)
9. Ewald, D. (2026). *qOFN: Stepwise Ordered Fuzzy Numbers — Formal Theory*. [DOI:10.5281/zenodo.25165169](https://doi.org/10.5281/zenodo.25165169), [GitHub](https://github.com/wielebnyd/qOFN)

---

## 📌 Cytowanie

- Wszystkie wersje: [10.5281/zenodo.25165958](https://doi.org/10.5281/zenodo.25165958) (prowadzi do najnowszej wersji).
- Wersja 2.0.0: [10.5281/zenodo.25453770](https://doi.org/10.5281/zenodo.25453770)
- Wersja 1.0.0: [10.5281/zenodo.25165959](https://doi.org/10.5281/zenodo.25165959) (nieaktualna, prosimy nie cytować)

Dawid Ewald, *qOFN-GAS: Quantum Grover Adaptive Search with Stepwise Ordered Fuzzy Numbers*, wersja 2.0.0 (2026). https://doi.org/10.5281/zenodo.25453770

```bibtex
@software{ewald_qofn_gas_2026,
  author  = {Ewald, Dawid},
  title   = {{qOFN-GAS: Quantum Grover Adaptive Search with Stepwise Ordered Fuzzy Numbers}},
  year    = {2026},
  version = {2.0.0},
  doi     = {10.5281/zenodo.25453770},
  url     = {https://github.com/wielebnyd/qOFN-GAS}
}
```

---

## 📜 Licencja i autor

Licencja MIT, zob. [LICENSE](../../LICENSE).

**Dr inż. Dawid Ewald**, prof. PBŚ, Zakład Systemów Inteligentnych, Wydział Telekomunikacji, Informatyki i Elektrotechniki, Politechnika Bydgoska ([wtiie.pbs.edu.pl](https://wtiie.pbs.edu.pl)).
