# Formalne dowody matematyczne dla schodkowych skierowanych liczb rozmytych (qOFN) w algorytmie Grovera (qOFN-GAS)

Niniejszy dokument zawiera kompletny zestaw pięciu ścisłych twierdzeń i dowodów matematycznych uzasadniających:

1. **Poprawność algebraiczną** schodkowych skierowanych liczb rozmytych (**qOFN**) względem oryginalnej teorii OFN Kosińskiego,
2. **Unitarną odwracalność** wyroczni kwantowej bez pozostawiania splątania resztkowego oraz niezależność szerokości rejestru kubitowego od liczby poziomów $`K`$,
3. **Zachowanie kwadratowego przyspieszenia** algorytmu Grovera ($`O(\sqrt{N/M})`$) oraz granicę stabilności pod kompresją przybliżonej transformaty Fouriera (**AQFT**),
4. **Ścisłą przewagę decyzyjną** wielopoziomowego qOFN-GAS ($`K \ge 3`$) nad klasycznym algorytmem Grovera oraz liniowymi wektorowymi vOFN ($`K=2`$) w warunkach nieliniowego ryzyka i dynamiki trendu,
5. **Odporność na szum depolaryzujący** dzięki mechanizmowi adaptacyjnego wyostrzania parametrów qOFN.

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

### Twierdzenie 1 (Homomorfizm algebr i brak rozszerzania niepewności)

**Treść:** Odwzorowanie

```math
\Pi_K \colon (\mathcal{O}, +_{\text{OFN}}, -_{\text{OFN}}, \cdot_{\text{OFN}}) \to (\mathbb{F}_K, \oplus, \ominus, \otimes)
```

jest dokładnym homomorfizmem pierścieni przemiennych. Ponadto $`(\mathbb{F}_K, \oplus)`$ jest grupą abelową wolną od efektu rozszerzania nośnika (uncertainty swelling).

**Dowód:**
Niech $`\star \in \{+, -, \cdot\}`$ oznacza dowolne działanie w ciele $`\mathbb{R}`$, a $`\star_{\mathbb{F}_K}`$ jego odpowiednik po współrzędnych w $`\mathbb{F}_K`$. Z definicji arytmetyki punktowej Kosińskiego dla każdego poziomu $`\alpha_k \in G_K`$ zachodzi:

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

Istnienie jednoznacznego elementu przeciwnego $`\ominus A^{(K)} = (-\mathbf{f}_A, -\mathbf{g}_A)`$ gwarantuje, że wielokrotne sumowanie i odejmowanie w obwodzie kwantowym nie rozszerza sztucznie nośnika niepewności (w przeciwieństwie do klasycznej arytmetyki przedziałowej, gdzie $`[a,b] - [a,b] = [a-b, b-a] \neq [0,0]`$). $`\blacksquare`$

---

## 2. Unitarna odwracalność wyroczni qOFN i niezmienniczość kubitowa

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

przy całkowitej liczbie kubitów $`Q = O\big(n + \log_2(K \cdot n W_{\max})\big)`$ niezależnej liniowo od $`K`$.

**Dowód:**
Dla każdego z $`2K`$ kroków $`(k, \gamma) \in \{0, \dots, K-1\} \times \{f, g\}`$ sekwencyjny operator akumulacji ma postać $`\hat{U}_{k,\gamma} = \hat{V}_{k,\gamma}^\dagger \hat{P}_{>0} \hat{M}_{k,\gamma} \hat{P}_{>0} \hat{V}_{k,\gamma}`$.

1. Operator sumatora QFT $`\hat{V}_{k,\gamma}`$ oblicza nadwyżkę $`w_{k,\gamma}(\mathbf{x}) = \gamma_{\mathcal{W},k}(\mathbf{x}) - W_{\max}`$ w rejestrze $`\mathcal{H}_W`$. Przy braku przepełnienia operator progowy $`\hat{P}_{>0}`$ (realizujący predykat $`\neg w_{b_w-1} \oplus \prod_{j=0}^{b_w-1}\neg w_j`$) ustawia flagę $`\mathcal{H}_F`$ na $`|1\rangle \iff w_{k,\gamma}(\mathbf{x}) > 0`$.
2. Kontrolowany sumator $`\hat{M}_{k,\gamma}`$ dodaje $`p_k \max(0, w_{k,\gamma}(\mathbf{x}))`$ do akumulatora $`\mathcal{H}_C`$.
3. Ponowne zastosowanie $`\hat{P}_{>0}`$ oraz $`\hat{V}_{k,\gamma}^\dagger`$ zeruje rejestry $`\mathcal{H}_F \mapsto |0\rangle_F`$ i $`\mathcal{H}_W \mapsto |0\rangle_W`$.

Po przejściu wszystkich $`2K`$ kroków rejestr $`\mathcal{H}_C`$ zawiera wartość $`(C(\mathbf{x}) - y_{\text{best}}) \bmod 2^{b_c}`$. W reprezentacji U2 najstarszy bit $`C_{b_c-1} = 1 \iff C(\mathbf{x}) - y_{\text{best}} < 0`$. Bramka $`\mathrm{CNOT}_{C_{b_c-1} \to A}`$ na stanie $`|-\rangle_A`$ wywołuje *phase kickback* czynnikiem $`(-1)^{\mathbb{I}(C(\mathbf{x}) < y_{\text{best}})}`$. Ponieważ $`\hat{\mathcal{C}}(y_{\text{best}})`$ jest operatorem unitarnym diagonalnym względem $`\mathcal{H}_X`$, operator sprzężony $`\hat{\mathcal{C}}(y_{\text{best}})^\dagger`$ przywraca $`\mathcal{H}_C \mapsto |0\rangle_C`$. Dzięki recyklingowi rejestru $`\mathcal{H}_W`$ jego szerokość $`b_w = O(\log_2(n W_{\max}))`$ nie zależy od $`K`$, a $`b_c = O(\log_2(K \cdot n W_{\max}))`$, skąd całkowita liczba kubitów wynosi $`Q = n + b_w + b_c + 2 = O(n + \log_2(K \cdot n W_{\max}))`$. $`\blacksquare`$

---

## 3. Zachowanie kwadratowego przyspieszenia Grovera i granica kompresji AQFT

Niech $`\mathcal{M}(y_{\text{best}}) = \{\mathbf{x} \in \{0,1\}^n \colon C(\mathbf{x}) < y_{\text{best}}\}`$ oznacza podzbiór stanów poprawiających rekord o liczności $`M = |\mathcal{M}(y_{\text{best}})| > 0`$, a $`\hat{D}_X = \hat{H}^{\otimes n}(2|0\rangle\langle 0| - \hat{I})\hat{H}^{\otimes n}`$ będzie standardowym operatorem dyfuzji Grovera.

### Twierdzenie 3 (Złożoność zapytań $`O(\sqrt{N/M})`$ i niezmienniczość pod AQFT)

**Treść:** Niech $`\delta_{\min} = \min_{\mathbf{x} \in \{0,1\}^n} |C(\mathbf{x}) - y_{\text{best}}| \ge 1`$ oznacza minimalny margines decyzyjny od progu optymalizacji. Jeżeli wyrocznia zostanie skompilowana przy użyciu przybliżonej transformaty Fouriera $`\mathcal{F}_{b_c}^{(m_{\max})}`$ z rzędem obcięcia rotacji kontrolowanych spełniającym:

```math
m_{\max} > b_c - \log_2(\delta_{\min})
```

wówczas po $`r = \left\lfloor \frac{\pi}{4}\sqrt{N/M} \right\rfloor`$ iteracjach operatora $`\hat{G}^{(m_{\max})} = \hat{D}_X \hat{O}_{\text{qOFN}}^{(m_{\max})}(y_{\text{best}})`$ prawdopodobieństwo pomiaru stanu z $`\mathcal{M}(y_{\text{best}})`$ spełnia:

```math
P_{\text{succ}}(r) = \sin^2\!\left((2r+1)\arcsin\sqrt{\frac{M}{N}}\right) \ge 1 - \frac{M}{N}
```

zachowując asymptotyczne przyspieszenie kwadratowe $`O(\sqrt{N/M})`$.

**Dowód:**
W dokładnym sumatorze QFT faza na $`j`$-tym kubicie rejestru kosztu wynosi $`\phi_j(\mathbf{x}) = \frac{2\pi (C(\mathbf{x}) - y_{\text{best}})}{2^{b_c - j}}`$. Obcięcie dwukubitowych rotacji rzędu $`m > m_{\max}`$ wprowadza maksymalne zaburzenie fazy:

```math
|\Delta \phi_j(\mathbf{x})| \le \sum_{m=m_{\max}+1}^{b_c} \frac{2\pi}{2^m} < \frac{2\pi}{2^{m_{\max}}}
```

co po odwrotnej transformacie $`\big(\mathcal{F}_{b_c}^{(m_{\max})}\big)^\dagger`$ odpowiada błędowi arytmetycznemu $`|\Delta z(\mathbf{x})| < 2^{b_c - m_{\max}}`$. Z warunku $`m_{\max} > b_c - \log_2(\delta_{\min})`$ wynika:

```math
|\Delta z(\mathbf{x})| < 2^{\log_2(\delta_{\min})} = \delta_{\min} \le |C(\mathbf{x}) - y_{\text{best}}| \qquad \forall \mathbf{x} \in \{0,1\}^n
```

Oznacza to, że zaburzenie nie jest w stanie zmienić znaku liczby $`C(\mathbf{x}) - y_{\text{best}}`$, zatem bit znaku $`C_{b_c-1}`$ oraz faza wyroczni $`(-1)^{\mathbb{I}(C(\mathbf{x}) < y_{\text{best}})}`$ są identyczne jak w wyroczni dokładnej. Z Twierdzenia 2 rejestry pomocnicze pozostają niesplątane z $`\mathcal{H}_X`$, więc wektor stanu w $`\mathcal{H}_X`$ ewoluuje ściśle w dwuwymiarowej podprzestrzeni $`\mathrm{span}\{|\psi_{\text{good}}\rangle, |\psi_{\text{bad}}\rangle\}`$, obracając się w każdej iteracji o kąt $`2\theta`$ ($`\sin^2\theta = M/N`$), co dowodzi tezy. $`\blacksquare`$

---

## 4. Ścisła przewaga decyzyjna qOFN-GAS nad klasycznym Groverem i liniowym vOFN ($`K=2`$)

Porównajmy trzy modele decyzyjne na tej samej instancji problemu optymalizacji kombinatorycznej z niepewnymi wagami $`\tilde{W}_i`$:

1. **Klasyczny Grover / GAS ($`\mathcal{A}_{\text{crisp}}`$):** Optymalizuje $`\max_{\mathbf{x}} \sum v_i x_i`$ przy ostrym ograniczeniu nominalnym $`\sum w_i^{\text{nom}} x_i \le W_{\max}`$.
2. **Grover z liniowym vOFN ($`\mathcal{A}_{\text{vOFN}}`$, $`K=2`$):** [Zarzycki, Żak, Czerniak 2025](https://doi.org/10.3390/app15137427) — uwzględnia wyłącznie poziomy krańcowe $`\alpha_0`$ i $`\alpha_{K-1}`$ (linearyzując zbocza jako trapez).
3. **Grover ze schodkowym qOFN ($`\mathcal{A}_{\text{qOFN}}`$, $`K \ge 3`$):** Uwzględnia wszystkie pośrednie poziomy $`\alpha_k \in G_K`$ oraz skierowanie $`\boldsymbol{\Delta}`$.

### Twierdzenie 4 (Ścisła dominacja decyzyjna w obecności wypukłych profili ryzyka i dynamiki trendu)

**Treść:** Istnieje niepusta klasa instancji problemów optymalizacji kombinatorycznej z niepewnymi wagami o skośnych, nieliniowych rozkładach schodkowych, dla których rozwiązania zwracane przez klasycznego Grovera $`\mathbf{x}^*_{\text{crisp}}`$ oraz liniowego vOFN $`\mathbf{x}^*_{\text{vOFN}}`$ spełniają:

1. **Identyczność nominalną na krańcach:**
   ```math
   w^{\text{nom}}(\mathbf{x}^*_{\text{crisp}}) = w^{\text{nom}}(\mathbf{x}^*_{\text{vOFN}}) \le W_{\max}
   ```
   oraz równe wartości na poziomach krańcowych $`\alpha_0, \alpha_{K-1}`$.

2. **Ścisłą porażkę decyzyjną** w sensie ryzyka naruszenia ograniczeń $`R(\mathbf{x}) = \mathbb{P}(\tilde{\mathcal{W}}(\mathbf{x}) > W_{\max})`$ względem rozwiązania schodkowego qOFN $`\mathbf{x}^*_{\text{qOFN}}`$:
   ```math
   R(\mathbf{x}^*_{\text{qOFN}}) < R(\mathbf{x}^*_{\text{vOFN}}) = R(\mathbf{x}^*_{\text{crisp}})
   ```

   co oznacza, że klasa problemów poprawnie rozwiązywanych przez qOFN-GAS ($`K \ge 3`$) jest właściwym nadzbiorem klasy rozwiązywalnej przez klasycznego Grovera i vOFN ($`K=2`$).

**Dowód (konstruktywny):**
Rozważmy dwa dopuszczalne zestawy $`\mathbf{x}_A, \mathbf{x}_B \in \{0,1\}^n`$ o identycznym zysku nominalnym $`V(\mathbf{x}_A) = V(\mathbf{x}_B)`$ oraz identycznej wadze nominalnej w rdzeniu:

```math
f_{\mathcal{W}, K-1}(\mathbf{x}_A) = g_{\mathcal{W}, K-1}(\mathbf{x}_A) = f_{\mathcal{W}, K-1}(\mathbf{x}_B) = g_{\mathcal{W}, K-1}(\mathbf{x}_B) = W_{\max}
```

1. **Nierozróżnialność dla klasycznego Grovera:**
   Ponieważ $`V(\mathbf{x}_A) = V(\mathbf{x}_B)`$ oraz $`w^{\text{nom}}(\mathbf{x}_A) = w^{\text{nom}}(\mathbf{x}_B) \le W_{\max}`$, oba stany otrzymują tę samą fazę w wyroczni klasycznego Grovera ($`P(\mathbf{x}_A) = P(\mathbf{x}_B)`$), więc algorytm nie potrafi odfiltrować stanu bardziej ryzykownego (lub wybiera stan o wyższym zysku nominalnym przekraczającym $`W_{\max}`$ na zboczach).

2. **Błędny wybór dla liniowego vOFN ($`K=2`$):**
   Niech na poziomie krańcowym $`\alpha_0`$ wagi spełniają $`f_{\mathcal{W},0}(\mathbf{x}_A) = g_{\mathcal{W},0}(\mathbf{x}_A) = W_{\max}`$, podczas gdy dla $`\mathbf{x}_B`$ mamy $`f_{\mathcal{W},0}(\mathbf{x}_B) = W_{\max} + \eta`$ ($`\eta > 0`$) oraz $`g_{\mathcal{W},0}(\mathbf{x}_B) = W_{\max} - \eta`$ (ujemne, bezpieczne skierowanie). Dla modelu $`K=2`$ koszt stanu $`\mathbf{x}_A`$ wynosi $`C_{K=2}(\mathbf{x}_A) = -V(\mathbf{x}_A)`$ (zero kar i zero skierowania), podczas gdy $`C_{K=2}(\mathbf{x}_B) = -V(\mathbf{x}_B) + p_0 \eta - 2\lambda \eta`$. Dobierając $`p_0 > 2\lambda`$, uzyskujemy $`C_{K=2}(\mathbf{x}_B) > C_{K=2}(\mathbf{x}_A)`$, więc vOFN ($`K=2`$) wybiera ryzykowny zestaw $`\mathbf{x}_A`$.

3. **Wykrycie nieliniowego ryzyka przez schodkowy qOFN ($`K \ge 3`$):**
   Niech na poziomie pośrednim $`\alpha_m`$ ($`0 < m < K-1`$) profil $`\mathbf{x}_A`$ wykazuje wypukłe wybrzuszenie ryzyka $`g_{\mathcal{W},m}(\mathbf{x}_A) = W_{\max} + \Delta_m`$ ($`\Delta_m \gg \eta`$), podczas gdy profil $`\mathbf{x}_B`$ leży w całości w limicie: $`f_{\mathcal{W},m}(\mathbf{x}_B) = g_{\mathcal{W},m}(\mathbf{x}_B) = W_{\max}`$. Różnica kosztów w wyroczni qOFN ($`K \ge 3`$) wynosi wówczas:

   ```math
   C_K(\mathbf{x}_A) - C_K(\mathbf{x}_B) = p_m \Delta_m - p_0 \eta + \lambda \big(\Phi_{\text{dir}}(\mathbf{x}_A) - \Phi_{\text{dir}}(\mathbf{x}_B)\big) > 0
   ```

   Wyrocznia qOFN-GAS przypisuje ujemną fazę $`(-1)`$ wyłącznie stanowi $`\mathbf{x}_B`$, wzmacniając go w dyfuzji Grovera do prawdopodobieństwa $`P_{\text{succ}} \ge 1 - 1/N`$. Ponieważ w rozkładzie realizacji niepewnych wag $`\tilde{\mathcal{W}}(\mathbf{x})`$ masa prawdopodobieństwa na przedziale $`[\alpha_m, \alpha_{K-1}]`$ leży powyżej $`W_{\max}`$ dla $`\mathbf{x}_A`$ oraz poniżej $`W_{\max}`$ dla $`\mathbf{x}_B`$, zachodzi ostra nierówność $`R(\mathbf{x}_B) < R(\mathbf{x}_A)`$, co kończy dowód. $`\blacksquare`$

---

## 5. Odporność na szum depolaryzujący dzięki adaptacyjnemu wyostrzaniu qOFN

### Twierdzenie 5 (Krytyczny próg dekoherencji i optymalizacja kontrastu fazowego)

**Treść:** W modelu globalnego szumu depolaryzującego o efektywnej stopie błędu $`\epsilon \in (0,1)`$ na warstwę bramek, dla obwodu o głębokości $`d(K) = c_0 + c_1 K`$ ($`c_0, c_1 > 0`$) istnieje krytyczny próg szumu:

```math
\epsilon_{\text{crit}}(K) = \frac{1}{c_1 \big(P_{\text{ideal}}(K) - M/N\big)} \frac{\partial P_{\text{ideal}}(K)}{\partial K}
```

powyżej którego ($`\epsilon > \epsilon_{\text{crit}}`$) wyostrzenie profilu qOFN (redukcja aktywnych schodków $`K \to K_{\text{eff}} < K`$ i zwiększenie nachylenia zboczy) ściśle zwiększa prawdopodobieństwo sukcesu na sprzęcie NISQ ($`\partial P_{\text{noisy}} / \partial K < 0`$).

**Dowód:**
Stan wyjściowy zaszumionego układu po $`d(K)`$ warstwach bramek opisuje macierz gęstości:

```math
\rho(K) = e^{-\epsilon(c_0 + c_1 K)} |\psi_{\text{ideal}}(K)\rangle\langle\psi_{\text{ideal}}(K)| + \Big(1 - e^{-\epsilon(c_0 + c_1 K)}\Big)\frac{\hat{I}}{2^Q}
```

Rzutując $`\rho(K)`$ na podprzestrzeń stanów optymalnych $`\hat{\Pi}_{\mathcal{M}}`$, otrzymujemy prawdopodobieństwo pomiaru celu:

```math
P_{\text{noisy}}(K) = \operatorname{Tr}\big(\hat{\Pi}_{\mathcal{M}}\rho(K)\big) = e^{-\epsilon(c_0 + c_1 K)} P_{\text{ideal}}(K) + \Big(1 - e^{-\epsilon(c_0 + c_1 K)}\Big)\frac{M}{N}
```

Różniczkując $`P_{\text{noisy}}(K)`$ po parametrze $`K`$:

```math
\frac{\partial P_{\text{noisy}}(K)}{\partial K} = e^{-\epsilon(c_0 + c_1 K)} \left[ \frac{\partial P_{\text{ideal}}(K)}{\partial K} - \epsilon c_1 \left( P_{\text{ideal}}(K) - \frac{M}{N} \right) \right]
```

Ponieważ dla dowolnego działającego wyszukiwania kwantowego zachodzi $`P_{\text{ideal}}(K) > M/N`$ oraz $`e^{-\epsilon(c_0 + c_1 K)} > 0`$, wyrażenie w nawiasie kwadratowym jest ujemne wtedy i tylko wtedy, gdy $`\epsilon > \epsilon_{\text{crit}}(K)`$. Oznacza to, że adaptacyjne wyostrzanie liczby schodków $`K`$ pozwala dynamicznie stroić algorytm do poziomu szumu fizycznego procesora kwantowego, czego sztywny, binarny algorytm Grovera nie umożliwia. $`\blacksquare`$

---

## Bibliografia

1. **Kosiński, W., Prokopowicz, P., Ślęzak, D.** (2002–2003). *Skierowane Liczby Rozmyte (OFN)*. Bulletin of the Polish Academy of Sciences.
2. **Bulger, D., et al.** (2022). *Grover Adaptive Search for Constrained Polynomial Binary Optimization*. Quantum.
3. **Zarzycki, H., Żak, A., Czerniak, J.M.** (2025). *A Novel Approach to the Vectorial Redefinition of Ordered Fuzzy Numbers for Improved Arithmetic and Directional Representation*. **Applied Sciences, 15(13), 7427**. [DOI:10.3390/app15137427](https://doi.org/10.3390/app15137427) — **formalna definicja vOFN (baseline K=2 liniowy)**.
4. **Gidney, C.** (2018). *Halving the cost of quantum addition*. Quantum.
5. **Nam, Y., et al.** (2020). *Automated optimization of large quantum circuits with continuous parameters*. npj Quantum Information.