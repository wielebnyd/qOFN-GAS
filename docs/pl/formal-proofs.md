# Dowody formalne dla schodkowych skierowanych liczb rozmytych (qOFN) w Grover Adaptive Search

Dokument dowodzi pięciu stwierdzeń i podaje zakres każdego z nich:

1. próbkowanie OFN na K poziomach dokładnie zachowuje algebrę;
2. wyrocznia jest odwracalna i czyści rejestry robocze;
3. prawdopodobieństwo sukcesu Grovera oraz ograniczenie błędu po obcięciu AQFT;
4. co gwarantuje dopuszczalność na siatce α przy wspólnym czynniku ryzyka i kiedy pomaga K≥3;
5. poziom szumu, powyżej którego wygrywa płytszy obwód.

Twierdzenia 3, 4 i 5 zastępują wersje opublikowane w wydaniu 1.0.0. W każdej sekcji podano, co wycofano i dlaczego.

qOFN ma tę samą przestrzeń liczb i te same działania co schodkowe skierowane liczby rozmyte (SOFN) Kosińskiego i współautorów [7, 8]; poniższe wyniki dotyczą ich użycia w wyroczni Grovera.

---

## 1. Poprawność algebraiczna qOFN (Homomorfizm z OFN Kosińskiego)

### Definicje wstępne

W oryginalnej teorii Witolda Kosińskiego, Piotra Prokopowicza i Dominika Ślęzaka (2002–2003), ciągła skierowana liczba rozmyta (OFN) to uporządkowana para funkcji ciągłych na przedziale jednostkowym:

```math
A = (f_A, g_A) \in \mathcal{O} \coloneqq C([0,1]) \times C([0,1])
```

gdzie $`f_A \colon [0,1] \to \mathbb{R}`$ opisuje część wznoszącą, a $`g_A \colon [0,1] \to \mathbb{R}`$ opisuje część opadającą. Działania algebraiczne $`+_{\text{OFN}}, -_{\text{OFN}}, \cdot_{\text{OFN}}`$ w przestrzeni $`\mathcal{O}`$ zdefiniowane są punktowo dla każdego $`\alpha \in [0,1]`$:

```math
(A \star_{\text{OFN}} B)(\alpha) = \big(f_A(\alpha) \star f_B(\alpha), \; g_A(\alpha) \star g_B(\alpha)\big), \qquad \star \in \{+, -, \cdot\}
```

**Definicja 1 (Przestrzeń schodkowych skierowanych liczb rozmytych $`\mathbb{F}_K`$).**
Niech $`G_K = \{\alpha_0, \alpha_1, \dots, \alpha_{K-1}\} \subset [0,1]`$ będzie ustaloną siatką $`K \ge 2`$ poziomów przynależności ($`0 \le \alpha_0 < \alpha_1 < \dots < \alpha_{K-1} = 1`$). Schodkowa skierowana liczba rozmyta $`A^{(K)} \in \mathbb{F}_K`$ to para wektorów:

```math
A^{(K)} = (\mathbf{f}_A, \mathbf{g}_A) = \Big((f_{A,0}, \dots, f_{A,K-1}), \; (g_{A,0}, \dots, g_{A,K-1})\Big) \in \mathbb{R}^K \times \mathbb{R}^K
```

z działaniami zdefiniowanymi po współrzędnych:

```math
A^{(K)} \oplus B^{(K)} = (\mathbf{f}_A + \mathbf{f}_B, \; \mathbf{g}_A + \mathbf{g}_B), \quad A^{(K)} \ominus B^{(K)} = (\mathbf{f}_A - \mathbf{f}_B, \; \mathbf{g}_A - \mathbf{g}_B), \quad A^{(K)} \otimes B^{(K)} = (\mathbf{f}_A \circ \mathbf{f}_B, \; \mathbf{g}_A \circ \mathbf{g}_B)
```

gdzie $`\circ`$ oznacza iloczyn Hadamarda. Orientację (skierowanie) liczby $`A^{(K)}`$ określa wektor różnic $`\boldsymbol{\Delta}_A = \mathbf{g}_A - \mathbf{f}_A \in \mathbb{R}^K`$.

**Definicja 2 (Operator próbkowania schodkowego $`\Pi_K`$).**
Odwzorowanie $`\Pi_K \colon \mathcal{O} \to \mathbb{F}_K`$ rzutuje ciągłą liczbę Kosińskiego na siatkę poziomów $`G_K`$:

```math
\Pi_K(A) \coloneqq \Big(\big(f_A(\alpha_k)\big)_{k=0}^{K-1}, \; \big(g_A(\alpha_k)\big)_{k=0}^{K-1}\Big)
```

### Twierdzenie 1 (Homomorfizm algebr i dokładne odejmowanie)

**Treść:** Odwzorowanie

```math
\Pi_K \colon (\mathcal{O}, +_{\text{OFN}}, -_{\text{OFN}}, \cdot_{\text{OFN}}) \to (\mathbb{F}_K, \oplus, \ominus, \otimes)
```

jest dokładnym homomorfizmem pierścieni przemiennych. Ponadto $`(\mathbb{F}_K, \oplus)`$ jest grupą abelową, więc $`A^{(K)} \ominus A^{(K)} = \mathbf{0}`$ i $`(A^{(K)} \oplus B^{(K)}) \ominus B^{(K)} = A^{(K)}`$.

**Dowód:**
Niech $`\star \in \{+, -, \cdot\}`$ oznacza dowolne działanie w $`\mathbb{R}`$, a $`\star_{\mathbb{F}_K}`$ jego odpowiednik po współrzędnych w $`\mathbb{F}_K`$. Z definicji arytmetyki punktowej Kosińskiego dla każdego poziomu $`\alpha_k \in G_K`$ zachodzi:

```math
(A \star_{\text{OFN}} B)(\alpha_k) = \big(f_A(\alpha_k) \star f_B(\alpha_k), \; g_A(\alpha_k) \star g_B(\alpha_k)\big)
```

Aplikując operator dyskretyzacji $`\Pi_K`$ do wyniku działania w przestrzeni ciągłej $`\mathcal{O}`$, otrzymujemy:

```math
\Pi_K(A \star_{\text{OFN}} B) = \Big(\big(f_A(\alpha_k) \star f_B(\alpha_k)\big)_{k=0}^{K-1}, \; \big(g_A(\alpha_k) \star g_B(\alpha_k)\big)_{k=0}^{K-1}\Big)
```

Z drugiej strony, wykonując najpierw dyskretyzację składników $`\Pi_K(A) = (\mathbf{f}_A, \mathbf{g}_A)`$ i $`\Pi_K(B) = (\mathbf{f}_B, \mathbf{g}_B)`$, gdzie $`f_{A,k} = f_A(\alpha_k)`$ oraz $`g_{A,k} = g_A(\alpha_k)`$, a następnie aplikując działanie $`\star_{\mathbb{F}_K}`$ bezpośrednio w $`\mathbb{F}_K`$, dostajemy:

```math
\Pi_K(A) \star_{\mathbb{F}_K} \Pi_K(B) = \Big(\big(f_{A,k} \star f_{B,k}\big)_{k=0}^{K-1}, \; \big(g_{A,k} \star g_{B,k}\big)_{k=0}^{K-1}\Big) = \Pi_K(A \star_{\text{OFN}} B)
```

Ponieważ równość zachodzi tożsamościowo na każdej współrzędnej $`k \in \{0, \dots, K-1\}`$, $`\Pi_K`$ jest ścisłym homomorfizmem bez błędu aproksymacji. Dla $`B = A`$ pod działaniem odejmowania otrzymujemy:

```math
A^{(K)} \ominus A^{(K)} = (\mathbf{f}_A - \mathbf{f}_A, \; \mathbf{g}_A - \mathbf{g}_A) = (\mathbf{0}, \mathbf{0}) = \Pi_K(0_{\mathcal{O}})
```

Istnienie jednoznacznego elementu przeciwnego $`\ominus A^{(K)} = (-\mathbf{f}_A, -\mathbf{g}_A)`$ gwarantuje, że odjęcie wcześniej dodanego składnika dokładnie przywraca poprzednią wartość (w arytmetyce przedziałowej tak nie jest: dla $`a < b`$ mamy $`[a,b] - [a,b] = [a-b, b-a] \neq [0,0]`$). $`\blacksquare`$

**Zakres.** Nie wynika z tego, że odejmowanie różnych liczb nigdy nie poszerza wyniku: przy przeciwnych skierowaniach różnica jest tak szeroka jak w arytmetyce przedziałowej. Dokładny wzór podaje Twierdzenie 2 formalnej teorii qOFN [9].

---

## 2. Unitarna odwracalność wyroczni qOFN i liczba kubitów

Rozważmy przestrzeń decyzyjną $`\mathcal{X} = \{0,1\}^n`$ ($`N = 2^n`$) oraz funkcję celu $`C \colon \{0,1\}^n \to \mathbb{Z}`$ opartą na schodkowym qOFN:

```math
C(\mathbf{x}) = -\sum_{i=0}^{n-1} v_i x_i + \lambda \Phi_{\text{dir}}(\mathbf{x}) + \sum_{k=0}^{K-1} p_k \Big( \max\big(0, f_{\mathcal{W},k}(\mathbf{x}) - W_{\max}\big) + \max\big(0, g_{\mathcal{W},k}(\mathbf{x}) - W_{\max}\big) \Big)
```

Układ kwantowy działa w przestrzeni Hilberta:

```math
\mathcal{H} = \mathcal{H}_X^{\otimes n} \otimes \mathcal{H}_W^{\otimes b_w} \otimes \mathcal{H}_C^{\otimes b_c} \otimes \mathcal{H}_F \otimes \mathcal{H}_A
```

gdzie $`\mathcal{H}_W`$ i $`\mathcal{H}_C`$ to rejestry arytmetyczne w kodzie uzupełnień do dwóch (U2), $`\mathcal{H}_F`$ to kubit flagi przekroczenia limitu, a $`\mathcal{H}_A`$ jest zainicjalizowany w stanie $`|-\rangle = \frac{1}{\sqrt{2}}(|0\rangle - |1\rangle)`$.

### Twierdzenie 2 (Odwracalność wyroczni bez splątania resztkowego i złożoność pamięciowa)

**Treść:** Jeżeli szerokości bitowe $`b_w, b_c`$ spełniają warunki braku przepełnienia:

```math
b_w \ge \left\lceil \log_2\Big(\max_{\mathbf{x},k,\gamma}|\gamma_{\mathcal{W},k}(\mathbf{x}) - W_{\max}| + 1\Big)\right\rceil + 1, \qquad b_c \ge \left\lceil \log_2\Big(\max_{\mathbf{x}}|C(\mathbf{x}) - y_{\text{best}}| + 1\Big)\right\rceil + 1
```

wówczas operator wyroczni dany wzorem:

```math
\hat{O}_{\text{qOFN}}(y_{\text{best}}) = \hat{\mathcal{C}}(y_{\text{best}})^\dagger \; \mathrm{CNOT}_{C_{b_c-1} \to A} \; \hat{\mathcal{C}}(y_{\text{best}})
```

działa na dowolny stan bazowy $`|\mathbf{x}\rangle_X |0\rangle_{\text{anc}} |-\rangle_A`$ bez pozostawiania splątania w rejestrach pomocniczych (clean ancilla):

```math
\hat{O}_{\text{qOFN}}(y_{\text{best}}) |\mathbf{x}\rangle_X |0\rangle_{\text{anc}} |-\rangle_A = (-1)^{\mathbb{I}(C(\mathbf{x}) < y_{\text{best}})} |\mathbf{x}\rangle_X |0\rangle_{\text{anc}} |-\rangle_A
```

przy całkowitej liczbie kubitów $`Q = O\big(n + \log_2(K \cdot n W_{\max})\big)`$, czyli rosnącej tylko logarytmicznie z $`K`$.

**Dowód:**
Dla każdego z $`2K`$ kroków $`(k, \gamma) \in \{0, \dots, K-1\} \times \{f, g\}`$ sekwencyjny operator akumulacji ma postać $`\hat{U}_{k,\gamma} = \hat{V}_{k,\gamma}^\dagger \hat{P}_{>0} \hat{M}_{k,\gamma} \hat{P}_{>0} \hat{V}_{k,\gamma}`$.

1. Operator sumatora QFT $`\hat{V}_{k,\gamma}`$ oblicza nadwyżkę $`w_{k,\gamma}(\mathbf{x}) = \gamma_{\mathcal{W},k}(\mathbf{x}) - W_{\max}`$ w rejestrze $`\mathcal{H}_W`$. Przy braku przepełnienia operator progowy $`\hat{P}_{>0}`$ (realizujący predykat $`\neg w_{b_w-1} \oplus \prod_{j=0}^{b_w-1}\neg w_j`$) ustawia flagę $`\mathcal{H}_F`$ na $`|1\rangle \iff w_{k,\gamma}(\mathbf{x}) > 0`$.
2. Kontrolowany sumator $`\hat{M}_{k,\gamma}`$ dodaje $`p_k \max(0, w_{k,\gamma}(\mathbf{x}))`$ do akumulatora $`\mathcal{H}_C`$.
3. Ponowne zastosowanie $`\hat{P}_{>0}`$ oraz $`\hat{V}_{k,\gamma}^\dagger`$ zeruje rejestry $`\mathcal{H}_F \mapsto |0\rangle_F`$ i $`\mathcal{H}_W \mapsto |0\rangle_W`$.

Po przejściu wszystkich $`2K`$ kroków rejestr $`\mathcal{H}_C`$ zawiera wartość $`(C(\mathbf{x}) - y_{\text{best}}) \bmod 2^{b_c}`$. W reprezentacji U2 najstarszy bit $`C_{b_c-1} = 1 \iff C(\mathbf{x}) - y_{\text{best}} < 0`$. Bramka $`\mathrm{CNOT}_{C_{b_c-1} \to A}`$ na stanie $`|-\rangle_A`$ wywołuje *phase kickback* czynnikiem $`(-1)^{\mathbb{I}(C(\mathbf{x}) < y_{\text{best}})}`$. Ponieważ $`\hat{\mathcal{C}}(y_{\text{best}})`$ jest operatorem unitarnym diagonalnym względem $`\mathcal{H}_X`$, operator sprzężony $`\hat{\mathcal{C}}(y_{\text{best}})^\dagger`$ przywraca $`\mathcal{H}_C \mapsto |0\rangle_C`$. Dzięki recyklingowi rejestru $`\mathcal{H}_W`$ jego szerokość $`b_w = O(\log_2(n W_{\max}))`$ nie zależy od $`K`$, a $`b_c = O(\log_2(K \cdot n W_{\max}))`$, skąd całkowita liczba kubitów wynosi $`Q = n + b_w + b_c + 2 = O(n + \log_2(K \cdot n W_{\max}))`$. $`\blacksquare`$

---

## 3. Prawdopodobieństwo sukcesu Grovera i obcięcie AQFT

Niech $`M = |\{\mathbf{x} : C(\mathbf{x}) < y_{\text{best}}\}| > 0`$, $`N = 2^n`$ oraz $`\sin^2\theta = M/N`$.

### Twierdzenie 3 (prawdopodobieństwo sukcesu i błąd obcięcia)

**(a)** Dla dokładnej wyroczni i $`r = \lfloor \pi/(4\theta) \rfloor`$ iteracji

```math
P_{\text{succ}}(r) = \sin^2\big((2r+1)\theta\big) \ge 1 - \frac{M}{N}
```

**(b)** Niech $`\Phi`$ będzie sumą wartości bezwzględnych kątów wszystkich rotacji kontrolowanych pominiętych w jednym egzemplarzu $`\hat{\mathcal{C}}`$. Dla dowolnej liczby iteracji $`r`$ prawdopodobieństwo sukcesu $`\tilde P`$ obwodu obciętego spełnia

```math
|\tilde P_{\text{succ}}(r) - P_{\text{succ}}(r)| \le 4 r \Phi
```

**Dowód.** (a) Stan pozostaje w płaszczyźnie rozpiętej przez stany oznaczone i nieoznaczone i obraca się w każdej iteracji o $`2\theta`$. Wybór $`r`$ daje $`|(2r+1)\theta - \pi/2| \le \theta`$, więc prawdopodobieństwo porażki wynosi najwyżej $`\sin^2\theta = M/N`$.

(b) Pominięcie rotacji kontrolowanej o kąt $`\varphi`$ zmienia operator w normie najwyżej o $`|e^{i\varphi}-1| \le |\varphi|`$. Błędy iloczynu operatorów unitarnych się sumują, więc $`\|\tilde{\mathcal{C}} - \mathcal{C}\| \le \Phi`$. Wyrocznia zawiera $`\mathcal{C}`$ i $`\mathcal{C}^\dagger`$, zatem jej błąd wynosi najwyżej $`2\Phi`$, a po $`r`$ iteracjach stan różni się najwyżej o $`2r\Phi`$. Prawdopodobieństwa tego samego wyniku dla dwóch wektorów jednostkowych różnią się najwyżej o podwojoną odległość między nimi. $`\blacksquare`$

**Uwagi.**

- GAS nie zna $`M`$. Przy losowanej i stopniowo zwiększanej liczbie iteracji oczekiwana liczba zapytań na jedną poprawę nadal wynosi $`O(\sqrt{N/M})`$ dla dokładnej wyroczni; to znany wynik dla algorytmu Grovera.
- **Wycofano** próg $`m_{\max} > b_c - \log_2 \delta_{\min}`$. W GAS $`y_{\text{best}}`$ jest kosztem znalezionego już stanu, więc $`\delta_{\min} = 0`$. Ponadto obcięta AQFT daje superpozycję, a nie przesuniętą liczbę, więc znak jest poprawny tylko z pewnym prawdopodobieństwem.
- **Poprawiono:** $`r = \lfloor \frac{\pi}{4}\sqrt{N/M} \rfloor`$ nie gwarantuje ograniczenia z punktu (a). Dla $`N=16, M=9`$ daje 0,316 zamiast co najmniej 0,4375.

---

## 4. Wspólny czynnik ryzyka: co gwarantuje siatka α

Niech wszystkie wagi zależą od jednego scenariusza $`(\gamma, \alpha)`$: gałęzi $`\gamma \in \{f, g\}`$ i poziomu $`\alpha \in [\alpha_0, 1]`$. W przykładzie portfela gałąź jest kierunkiem zmiany stopy, a α jej skalą. Łączna waga w scenariuszu wynosi

```math
\mathcal{W}_\gamma(\mathbf{x}, \alpha) = \sum_i x_i\, \gamma_i(\alpha)
```

To dokładnie dodawanie OFN: ten sam poziom i ta sama gałąź. Z Twierdzenia 1 wyrocznia zna $`\mathcal{W}_\gamma(\mathbf{x}, \alpha_k)`$ bez błędu.

### Twierdzenie 4 (gwarancja siatki)

Niech $`\mathcal{W}_\gamma(\mathbf{x}, \alpha_k) \le W_{\max}`$ dla każdego poziomu i obu gałęzi, a $`\Delta`$ będzie największym odstępem sąsiednich poziomów.

**(a)** Jeżeli $`\mathcal{W}_\gamma(\mathbf{x}, \cdot)`$ spełnia warunek Lipschitza ze stałą $`L`$, to dla każdego $`\alpha \in [\alpha_0, 1]`$

```math
\mathcal{W}_\gamma(\mathbf{x}, \alpha) - W_{\max} \le \frac{L\Delta}{2}
```

więc przekroczenie nie większe niż $`\varepsilon`$ gwarantuje siatka o $`\Delta \le 2\varepsilon/L`$.

**(b)** Jeżeli profile są liniowe między sąsiednimi poziomami, limit nigdy nie jest przekroczony: $`R(\mathbf{x}) = 0`$ dla dowolnego rozkładu wspólnego scenariusza.

**Dowód.** (a) Najbliższy poziom leży w odległości najwyżej $`\Delta/2`$, a funkcja zmienia się na tym odcinku najwyżej o $`L\Delta/2`$. (b) Funkcja liniowa na przedziale nie przekracza większej z wartości na końcach, a te są nie większe niż $`W_{\max}`$. $`\blacksquare`$

**Weryfikacja maszynowa.** Twierdzenie 4, ostrość jego stałej i konieczność wspólnego czynnika są udowodnione w Rocq jako Twierdzenie 5 [formalnej teorii qOFN](https://github.com/wielebnyd/qOFN) [9] (numeracja w obu dokumentach jest niezależna).

### Stwierdzenie 4.1 (K=4 może wygrać z jedną wagą na przedmiot)

Istnieje instancja, w której optimum dla K=4 ma zerowe ryzyko i wyższy zysk niż każdy portfel o zerowym ryzyku uzyskany przez Grovera z wagami nominalnymi, średnimi lub najgorszymi przy dowolnym zapasie budżetu, a optimum dla K=2 ma ryzyko dodatnie.

**Dowód.** Instancja pięciu projektów z `rate_portfolio_benchmark.py`. Przegląd wszystkich 32 portfeli daje: K=4 wybiera A+B (zysk 23, ryzyko 0 z Twierdzenia 4(b)); najlepszy zysk bez ryzyka wynosi 14 dla wag nominalnych i 17 dla średnich lub najgorszych; K=2 wybiera C+D, który przy +2 pp wymaga 16 wobec budżetu 13. Testy w `tests/test_rate_portfolio.py` powtarzają ten przegląd. $`\blacksquare`$

**Zakres wyniku.**

- **Wycofano** tezę, że klasa problemów poprawnie rozwiązywanych dla K≥3 jest właściwym nadzbiorem klasy dla K=2 lub wag ostrych. Szczyt leżący między poziomami jest niewidoczny dla każdej ustalonej siatki.
- Dla profili monotonicznych najgorszy przypadek leży na krańcu, więc wystarcza K=2.
- Przy niezależnych czynnikach ryzyka twierdzenie nie działa, bo przedmioty mogą być w różnych scenariuszach. Losowe portfele pokazują, że lepszy jest wtedy Grover na wagach średnich.
- Twierdzenie dotyczy modelu decyzyjnego. Algorytm klasyczny minimalizujący ten sam koszt wybierze to samo.

---

## 5. Kiedy przy szumie wygrywa płytszy obwód

### Twierdzenie 5 (próg szumu dla dwóch obwodów)

Niech globalny szum depolaryzujący działa ze stopą $`\epsilon`$ na warstwę, tak że obwód o głębokości $`d`$ i idealnym prawdopodobieństwie sukcesu $`P`$ daje

```math
P_{\text{noisy}} = e^{-\epsilon d} P + (1 - e^{-\epsilon d})\, b, \qquad b = M/N
```

Dla obwodów o $`d_1 > d_2`$ i $`P_1, P_2 > b`$ płytszy obwód (2) jest lepszy wtedy i tylko wtedy, gdy

```math
\epsilon > \epsilon^* = \frac{1}{d_1 - d_2} \ln \frac{P_1 - b}{P_2 - b}
```

**Dowód.** Nierówność $`e^{-\epsilon d_2}(P_2 - b) > e^{-\epsilon d_1}(P_1 - b)`$ jest równoważna $`\epsilon(d_1 - d_2) > \ln\frac{P_1-b}{P_2-b}`$. $`\blacksquare`$

**Zakres wyniku.**

- Jeżeli $`P_1 \le P_2`$, to $`\epsilon^* \le 0`$: płytszy obwód wygrywa przy każdym dodatnim szumie i nie ma przejścia. Tak jest w dołączonej demonstracji 3-kubitowej, więc **nie** potwierdza ona przejścia.
- Demonstracja używa ręcznie zadanych profili fazowych, a nie wyroczni qOFN.
- Zmniejszenie K zmienia model decyzyjny. W przykładzie portfela K=2 wybiera portfel ryzykowny, więc wyższe prawdopodobieństwo sukcesu nie oznacza lepszej decyzji.
- **Wycofano** tezę, że adaptacyjne wyostrzanie zapewnia qOFN-GAS odporność na sprzęcie NISQ.

---

## Bibliografia

1. Kosiński, W., Prokopowicz, P., Ślęzak, D. (2003). *Ordered fuzzy numbers*. Bulletin of the Polish Academy of Sciences, Ser. Sci. Math., 51(3), 327–338.
2. Gilliam, A., Woerner, S., Gonciulea, C. (2021). *Grover Adaptive Search for Constrained Polynomial Binary Optimization*. Quantum, 5, 428. [DOI:10.22331/q-2021-04-08-428](https://doi.org/10.22331/q-2021-04-08-428)
3. Zarzycki, H., Żak, A., Czerniak, J.M. (2025). *A Novel Approach to the Vectorial Redefinition of Ordered Fuzzy Numbers for Improved Arithmetic and Directional Representation*. Applied Sciences, 15(13), 7427. [DOI:10.3390/app15137427](https://doi.org/10.3390/app15137427)
4. D'hooghe, B., Pykacz, J., Zapatrin, R.R. (2004). *Quantum Computation of Fuzzy Numbers*. International Journal of Theoretical Physics, 43, 1423–1432. [DOI:10.1023/B:IJTP.0000048625.57350.4f](https://doi.org/10.1023/B:IJTP.0000048625.57350.4f)
5. Gidney, C. (2018). *Halving the cost of quantum addition*. Quantum, 2, 74.
6. Nam, Y., Ross, N.J., Su, Y., Childs, A.M., Maslov, D. (2018). *Automated optimization of large quantum circuits with continuous parameters*. npj Quantum Information, 4, 23. [DOI:10.1038/s41534-018-0072-4](https://doi.org/10.1038/s41534-018-0072-4)
7. Kosiński, W., Węgrzyn-Wolska, K. (2012). *Step Fuzzy Numbers and Neural Networks in Defuzzification Functional Approximation*. In: Advances in Intelligent Modelling and Simulation, Springer, 25–41. [DOI:10.1007/978-3-642-30154-4_2](https://doi.org/10.1007/978-3-642-30154-4_2)
8. Kosiński, W.K., Kosiński, W., Kościeński, K. (2013). *Ordered Fuzzy Numbers Approach to an Investment Project Evaluation*. Management and Production Engineering Review, 4(2), 50–62. [DOI:10.2478/mper-2013-0015](https://doi.org/10.2478/mper-2013-0015)
9. Ewald, D. (2026). *qOFN: Stepwise Ordered Fuzzy Numbers — Formal Theory*. [DOI:10.5281/zenodo.25165169](https://doi.org/10.5281/zenodo.25165169), [GitHub](https://github.com/wielebnyd/qOFN)
