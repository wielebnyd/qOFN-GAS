# Wyniki eksperymentów

## 1. Główny przykład: portfel zależny od jednej stopy procentowej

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

## 2. Sprawdzenie twierdzeń

`python -m qofn_gas.verify_qofn_theorems`

| Sprawdzenie | Wynik |
|---|---|
| Twierdzenie 1: błąd +, −, ·, skalowania | 0 |
| Twierdzenie 2: powrót rejestrów roboczych do \|0⟩ | 1,000000000000 |
| Pełna wyrocznia portfela i plecaka | 0 złych znaków, czyste rejestry |

**Obcięcie AQFT** (sumator 8-bitowy, \|z\| ≥ 12, największe prawdopodobieństwo złego znaku w sześciu przypadkach):

| m_max | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|
| P(zły znak) | 0,2449 | 0,0649 | 0,0247 | 0,0068 | 0,0006 | < 0,0001 | 0 |

**Demonstracja szumu** (dwa ręcznie zadane 3-kubitowe profile fazowe, nie wyrocznia qOFN; głębokości 69 i 42):

| Błąd dwukubitowy | 0 | 0,01 | 0,03 | 0,05 |
|---|---|---|---|---|
| P_succ, 4 poziomy | 44,2% | 35,3% | 24,2% | 18,4% |
| P_succ, 2 poziomy | 77,6% | 66,2% | 48,5% | 36,3% |

Profil dwupoziomowy wygrywa już bez szumu, więc demonstracja nie pokazuje przejścia.

## 3. Liczba zapytań

Losowe koszty, idealna wyrocznia; średnia liczba zapytań do znalezienia optimum:

| N | 2⁴ | 2⁶ | 2⁸ | 2¹⁰ |
|---|---|---|---|---|
| GAS | 6,3 | 15,4 | 35,2 | 76,2 |
| Losowanie bez powtórzeń | 9,0 | 30,6 | 133,2 | 454,3 |

To potwierdza znane skalowanie algorytmu Grovera. Nie uwzględnia kosztu bramek ani algorytmów klasycznych korzystających ze struktury problemu.

## 4. Plecak z wersji 1.0.0 po poprawkach

`python -m qofn_gas.knapsack_qofn_benchmark`

| Metoda | Wybór | Zysk | Ryzyko | Kubity | CX/iter |
|---|---|---|---|---|---|
| GAS, wagi ostre | P0+P1 | 30 | 72,4% | 23 | 1601 |
| GAS + K=2, kary [2,4] | P0+P1 | 30 | 72,4% | 22 | 4021 |
| GAS + K=2, kary [5,9] | P1+P2 | 26 | 9,6% | 23 | 4717 |
| GAS + K=4, kary [2,4,4,4] | P1+P2 | 26 | 9,6% | 24 | 9603 |

Przy równej sumie kar K=2 i K=4 wybierają ten sam zestaw. Klasyczny plecak na wagach średnich też wybiera P1+P2. Instancja nie pokazuje więc przewagi K=4 i dlatego głównym przykładem jest teraz portfel. Ryzyko liczone jest z tych samych profili co koszt, więc nie jest to niezależna walidacja.
