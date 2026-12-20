# qOFN-GAS: Quantum Grover Adaptive Search with Stepwise Ordered Fuzzy Numbers

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green)](https://github.com/wielebnyd/qOFN-GAS/blob/main/LICENSE)
[![Qiskit](https://img.shields.io/badge/Qiskit-1.0%2B-purple)](https://qiskit.org/)
[![Status](https://img.shields.io/badge/Status-Pilot%20Research-yellow)](https://github.com/wielebnyd/qOFN-GAS)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25165958.svg)](https://doi.org/10.5281/zenodo.25165958)

**[🇬🇧 English documentation](docs/en/README.md)** | **[🇵🇱 Polska dokumentacja](docs/pl/README.md)**

Pilot research: a reversible Grover Adaptive Search oracle for stepwise Ordered Fuzzy Numbers (qOFN), and the conditions under which it decides better than Grover with one weight per item.

Badania pilotowe: odwracalna wyrocznia Grover Adaptive Search dla schodkowych skierowanych liczb rozmytych (qOFN) oraz warunki, w których decyduje ona lepiej niż Grover z jedną wagą na przedmiot.

---

## ⚠️ Corrections to version 1.0.0

Results and claims of version 1.0.0 should not be cited. Version 2.0.0 corrects:

- **Oracle:** the 9-bit cost register overflowed and AQFT truncation dropped whole rotations, so at `y_best = 0` 8 of 16 states received the wrong sign. The published selection came from classical evaluation of 256 samples over 16 states.
- **"Risk 72.4% → 9.6%":** this compared models with unequal penalties. With equal total penalty, K=2 makes the same choice as K=4.
- **Theorem 3:** the threshold `m_max > b_c − log₂ δ_min` is withdrawn. In GAS `y_best` is an attained cost, so `δ_min = 0`.
- **Theorem 4:** the claim of strict dominance ("proper superset") is withdrawn. A finite grid can miss a peak between levels.
- **Theorem 5:** the experiment showed no noise threshold, because K=2 already won without noise.

---

## ⚠️ Korekta wersji 1.0.0

Wyników i tez wersji 1.0.0 nie należy cytować. Wersja 2.0.0 poprawia:

- **Wyrocznię:** 9-bitowy rejestr kosztu się przepełniał, a obcięcie AQFT usuwało całe rotacje, więc przy `y_best = 0` zły znak dostawało 8 z 16 stanów. Opublikowany wybór wynikał z klasycznej oceny 256 próbek z 16 stanów.
- **„Ryzyko 72,4% → 9,6%”:** porównanie dotyczyło modeli o różnych sumach kar. Przy równej sumie K=2 wybiera to samo co K=4.
- **Twierdzenie 3:** próg `m_max > b_c − log₂ δ_min` zostaje wycofany. W GAS `y_best` jest osiągniętym kosztem, więc `δ_min = 0`.
- **Twierdzenie 4:** teza o ścisłej dominacji („właściwy nadzbiór”) zostaje wycofana. Skończona siatka może pominąć szczyt między poziomami.
- **Twierdzenie 5:** eksperyment nie pokazywał progu szumu, bo K=2 wygrywało już bez szumu.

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

## 🔬 What is established, and what is not

| # | Claim | Status |
|---|---|---|
| 1 | Sampling an OFN on a grid of α levels preserves +, −, · exactly | Proven (elementary) |
| 2 | The oracle marks exactly the states with C(x) < y_best and returns all work registers to \|0⟩ | Proven for the exact QFT; confirmed by full circuit simulation |
| 2 | Qubit count grows only logarithmically with K | Proven |
| 3 | AQFT truncation changes the success probability by at most 4rΦ, where Φ is the sum of dropped angles | Proven |
| 4 | With a common risk factor, feasibility on the α grid bounds the excess everywhere | Proven |
| 4 | K=4 can beat Grover with one weight per item, at any budget margin | Shown on one instance; supported by random portfolios |
| 5 | Noise level above which a shallower circuit wins | Formula proven for global depolarizing noise only |
| – | Advantage over classical optimization | **Not shown** |
| – | Noise resilience of qOFN-GAS on real hardware | **Not shown** |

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

## 📚 Related work

qOFN-GAS combines Ordered Fuzzy Numbers [1] with Grover Adaptive Search [2].

| Approach | Relation to this work |
|---|---|
| OFN [1] | Source of the algebra; qOFN samples it at K levels |
| SOFN, Step Ordered Fuzzy Numbers [7, 8] | Introduced by Kosiński and co-authors. qOFN uses the same number space and the same operations, so the number type itself is not new |
| Formal theory of qOFN [9] | Definitions, error bounds and proofs, most of them machine-checked in Rocq |
| GAS [2] | Search procedure, used unchanged |
| vOFN [3] | Number given by four endpoints; here it is the K=2 model |
| Quantum computation of fuzzy numbers [4] | Earlier work that encodes digitized fuzzy numbers in a quantum register and adds them |

The contribution is the reversible GAS oracle for stepwise OFN (qOFN) and the analysis of when K≥3 helps. No systematic literature review has been done, so no priority is claimed.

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

## 🚀 Quickstart

```bash
git clone https://github.com/wielebnyd/qOFN-GAS.git
cd qOFN-GAS
pip install -e .[test]

python -m qofn_gas.rate_portfolio_benchmark   # main example, about 2 min
python -m qofn_gas.verify_qofn_theorems       # numerical checks of the theorems
pytest                                        # fast tests
pytest -m slow                                # full 19- to 24-qubit oracle simulations
```

Requirements: Python 3.10+, NumPy 1.24+, Qiskit 1.0+, Qiskit Aer 0.13+. Simulations of up to 24 qubits need about 1 GB of RAM. The 4-item knapsack from version 1.0.0 is kept as `qofn_gas.knapsack_qofn_benchmark` (about 6 min).

---

## 📄 Documentation / Dokumentacja

| | English | Polski |
|---|---|---|
| Overview / Opis | [README](docs/en/README.md) | [README](docs/pl/README.md) |
| Proofs / Dowody | [formal-proofs](docs/en/formal-proofs.md) | [formal-proofs](docs/pl/formal-proofs.md) |
| Results / Wyniki | [experiment-results](docs/en/experiment-results.md) | [experiment-results](docs/pl/experiment-results.md) |
| Notebook | [qofn_demo.ipynb](qofn_experiment/qofn_demo.ipynb) | |
| Changes / Zmiany | [CHANGELOG](CHANGELOG.md) | |

---

## 🧪 Limitations

This is pilot research. Still needed:

1. Real data in which a common risk factor is known.
2. Comparison with strong classical solvers (dynamic programming, MIP, scenario optimization), QAOA and tensor networks.
3. Larger instances and gate-level cost, not only query counts.
4. Execution on hardware. At about 7,700 CX gates per iteration this is out of reach without error correction.

---

## 📖 References / Bibliografia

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

## 📌 Citing

- All versions: [10.5281/zenodo.25165958](https://doi.org/10.5281/zenodo.25165958) (resolves to the latest version).
- Version 2.0.0: [10.5281/zenodo.25453770](https://doi.org/10.5281/zenodo.25453770)
- Version 1.0.0: [10.5281/zenodo.25165959](https://doi.org/10.5281/zenodo.25165959) (superseded, please do not cite)

Dawid Ewald, *qOFN-GAS: Quantum Grover Adaptive Search with Stepwise Ordered Fuzzy Numbers*, version 2.0.0 (2026). https://doi.org/10.5281/zenodo.25453770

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

## 📜 License and author

MIT License, see [LICENSE](LICENSE).

**Dawid Ewald**, PhD Eng., prof. PBS, Department of Intelligent Systems, Faculty of Telecommunications, Computer Science and Electrical Engineering, Bydgoszcz University of Science and Technology ([wtiie.pbs.edu.pl](https://wtiie.pbs.edu.pl)).
