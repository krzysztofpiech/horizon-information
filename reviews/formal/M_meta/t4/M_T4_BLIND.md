# M_T4_BLIND - D1-D7

Status: BLIND. Odpowiedzi D1 w wersjach M_T4_D1_BLIND_v1 i M_T4_D1_BLIND_v2 pozostają bez zmian. Poniżej kontynuacja D2-D7, bez dostępu do plików. Lean 4 nie jest użyty i nie deklaruję żadnej kompilacji, bo w tym czacie nie ma zweryfikowanego wykonawcy z ustaloną wersją Mathlib.

## Podsumowanie werdyktów

| Pozycja | Werdykt |
| --- | --- |
| D1, równania (13) i (14) w zapisie przekazanym | INCORRECT, przy czym (14) jest poprawne, a (13) ma odwrócony znak całego przyrostu splątania |
| D2, wierność (15) i Helstrom | CORRECT AS USED |
| D3, funkcja tworząca $G(z)$ | CORRECT WITH CAVEAT, tylko dla $0\le z<z_{\max}$ |
| D4, ogon $P(n>N)$ | CORRECT AS USED, przy $1<z<z_{\max}$ |
| D5, łagodny pomiar i obcięcie | CORRECT AS USED, dla wersji nieznormalizowanej $P\rho P$ |
| D6, zaburzenie $p_H$ | CORRECT AS USED |
| D7, symetria $C(-k,-l)$ | CORRECT AS USED, na gałęzi głównej z ${\rm Arg}(-x)=+\pi$ |

W każdej sekcji oddzielam kroki wykonane od kroków założonych.

## D2. Wierność jednomodowa i granica Helstroma

### Założenia precyzyjne

$\rho_E$ i $\rho_S$ są jednomodowymi stanami gaussowskimi o tych samych średnich, tutaj zerowych. Macierze $\sigma_E$, $\sigma_S$ są w konwencji $\sigma_{vac}=I$, czyli $[x,p]=i$. Zakładam, że są fizyczne: $\sigma>0$, $\det\sigma\ge 1$, $\sigma+i\Omega\ge 0$ przy $\Omega=\begin{pmatrix}0&1\\-1&0\end{pmatrix}$. Wzór (15) nie zawiera czynnika od różnicy średnich, więc poza równymi średnimi nie wolno go stosować bez dodatkowego czynnika.

Konwencja wierności w (15) to kwadratowa wierność Uhlmanna:

$$
F(\rho,\sigma)=\big({\rm Tr}|\sqrt\rho\sqrt\sigma|\big)^2.
$$

Odległość śladowa to

$$
D(\rho,\sigma)=\frac12\|\rho-\sigma\|_1,
$$

a dla równych szans a priori błąd Helstroma to

$$
p_H=\frac{1-D}{2}.
$$

### Wyprowadzenie, kroki wykonane

Wykonałem sprawdzenie na trzech rodzinach, które wykrywają błędy czynnika i znaku.

1. Stany identyczne. Niech $\sigma_E=\sigma_S=\sigma$, $d=\det\sigma$. Wtedy $\Delta=\det(2\sigma)=4d$, $\delta=(d-1)^2$, $\sqrt{\Delta+\delta}=d+1$, $\sqrt\delta=d-1$, więc mianownik to $2$ i $F=1$. Zgadza się.

2. Dwa stany termiczne. Niech $\sigma_i=(2\bar n_i+1)I$. Rozkład Focka to $p_n^{(i)}=(1+\bar n_i)^{-1}(\bar n_i/(1+\bar n_i))^n$. Dla stanów komutujących

$$
\sqrt F=\sum_n\sqrt{p_n^{(1)}p_n^{(2)}}=\frac1{b-a},\qquad b=\sqrt{(1+\bar n_1)(1+\bar n_2)},\quad a=\sqrt{\bar n_1\bar n_2},
$$

więc $F=1/(b-a)^2$. Wykonałem algebrę: przy $S=1+\bar n_1+\bar n_2$, $T=\bar n_1\bar n_2$ jest $\sqrt{\Delta+\delta}=2(2T+S)$, $\sqrt\delta=4ab$, a $2(2T+S)-4ab=2(b-a)^2$. Wzór (15) daje dokładnie $1/(b-a)^2$. Przykład: próżnia przeciw termicznemu $\bar n=1$ daje $F=1/2$, czyli $\langle 0|\rho_{th}|0\rangle$, a nie $\sqrt{1/2}$. To rozstrzyga, że (15) to wierność kwadratowa, nie pierwiastkowa.

3. Stany czyste. Wtedy $\det\sigma_E=\det\sigma_S=1$, $\delta=0$, a (15) daje $F=2/\sqrt{\det(\sigma_E+\sigma_S)}$. To jest znana całka gaussowska na nakładanie dwóch czystych stanów gaussowskich: $|\langle\psi_E|\psi_S\rangle|^2=1/\sqrt{\det((\sigma_E+\sigma_S)/2)}$. Przykład: próżnia przeciw ściśniętej próżni daje $F=1/\cosh r$.

### Krok założony

Pełny dowód ogólnego wzoru Mariana dla dowolnej pary jednomodowej, z niezmiennikami $\det\sigma_E$, $\det\sigma_S$, $\det(\sigma_E+\sigma_S)$, przyjmuję jako lemat. Wykonane kontrole obejmują przypadek identyczny, termiczny i czysty oraz granicę $\bar n\to\infty$ i $r\to\infty$, w których $F\to 0$. Nie wykonuję tu pełnego dowodu z całek symplektycznych, tylko weryfikację, która ustala normalizację i postać $\delta$.

### Helstrom, krok wykonany

Niech $\Lambda=\rho_E-\rho_S$ i $\Pi_+$ rzutuje na dodatnią część widmową $\Lambda$. Pomiar Helstroma $\{\Pi_+,I-\Pi_+\}$ daje sukces $(1+D)/2$ i błąd

$$
p_H=\frac{1-D}{2}.
$$

Dla równych szans jest to optymalne. W szczególności $D\in[0,1]$, więc $p_H\in[0,1/2]$. Granice: stany identyczne dają $D=0$, $p_H=1/2$, czyli zgadywanie. Stany ortogonalne dają $D=1$, $p_H=0$.

### Werdykt D2: CORRECT AS USED

Wzór (15) jest poprawny przy równych średnich i w konwencji $\sigma_{vac}=I$, przy wierności kwadratowej. Gdyby w dalszych krokach $F$ traktować jako wierność pierwiastkową, nierówności Fuchsa-van de Graafa musiałyby zmienić postać.

## D3. Funkcja tworząca $G(z)={\rm Tr}[\rho z^{\hat n}]$

### Założenia precyzyjne

$\rho$ jest jednomodowym stanem gaussowskim o zerowych średnich, $\sigma$ w konwencji $\sigma_{vac}=I$. $z\ge 0$ jest rzeczywiste. $p_n=\langle n|\rho|n\rangle$, więc formalnie $G(z)=\sum_n p_n z^n$. Operator $z^{\hat n}$ jest ograniczony dla $0\le z\le 1$ i nieograniczony dla $z>1$. Równość śladowa ma sens tylko tam, gdzie szereg jest zbieżny.

### Wyprowadzenie, kroki wykonane i założone

Założony lemat: operator $z^{\hat n}$ ma wignerowską funkcję gaussowską, a nakładanie dwóch funkcji gaussowskich daje całkę gaussowską, której wynikiem jest wyznacznik w (D3). Wykonałem natomiast sprawdzenie tego wyznacznika na przypadkach rozstrzygających oraz analizę dodatniości macierzy.

Niech

$$
M(z)=(1-z)\sigma+(1+z)I.
$$

Dla $0\le z\le 1$ jest $M(z)>0$, bo to kombinacja macierzy dodatnich o dodatnich współczynnikach. Wzór

$$
G(z)=\frac{2}{\sqrt{\det M(z)}}
$$

daje:

- $z=1$: $M=2I$, $\det M=4$, $G=1$, czyli ${\rm Tr}\,\rho=1$.
- $z=0$: $G=2/\sqrt{\det(\sigma+I)}$, czyli $p_0=\langle 0|\rho|0\rangle$. Dla termicznego $\sigma=(2\bar n+1)I$ daje $1/(\bar n+1)$. Dla czystej ściśniętej próżni $\sigma={\rm diag}(e^{2r},e^{-2r})$ daje $1/\cosh r$. Oba wyniki zgadzają się z bezpośrednim rachunkiem w bazie Focka.
- Stan termiczny: $M(z)=2(1+\bar n-\bar n z)I$, więc $G(z)=1/(1+\bar n-\bar n z)$, zgodnie z sumą geometryczną $\sum_n p_n z^n$.

### Zakres $z>1$ i $z_{\max}$

Niech $\mu_{\max}$ będzie największą wartością własną $\sigma$ w zwykłym sensie. Wartości własne $M(z)$ to $(1-z)\mu_i+(1+z)$. Zero pojawia się dla $\mu_i>1$ przy

$$
z_i=\frac{\mu_i+1}{\mu_i-1}.
$$

Najmniejsze takie $z$ to

$$
z_{\max}=\frac{\mu_{\max}+1}{\mu_{\max}-1}\quad\text{gdy }\mu_{\max}>1.
$$

Przykłady wykonane:

- próżnia: $\sigma=I$, $\mu_{\max}=1$, $z_{\max}=+\infty$, $G(z)=1$ dla wszystkich $z$;
- termiczny: $\mu_{\max}=2\bar n+1$, $z_{\max}=1+1/\bar n$;
- czysta ściśnięta próżnia: $\mu_{\max}=e^{2r}$, $z_{\max}=\coth r$, zgodnie z asymptotyką $p_{2k}\sim (\tanh^2 r)^k/\sqrt k$.

Dla $0\le z<z_{\max}$ jest $M(z)>0$ i wzór jest równością śladową. W $z=z_{\max}$ szereg rozbiega się, $G\to+\infty$. Dla $z>z_{\max}$ jest ${\rm Tr}[\rho z^{\hat n}]=+\infty$, bo ogon $p_n$ nie tłumi $z^n$. Wzór z pierwiastkiem głównym z wyznacznika daje wtedy wartość urojoną, gdy $\det M(z)<0$, albo wartość $|\cdot|$, gdy wyznacznik znów stanie się dodatni. Nie jest to więc wartość śladu. Poprawna interpretacja poza $z_{\max}$ to co najwyżej przedłużenie analityczne funkcji wymiernej, a nie ślad operatora dodatniego.

### Werdykt D3: CORRECT WITH CAVEAT

Wzór jest poprawny dla $0\le z<z_{\max}$, z $z_{\max}=+\infty$ dla próżni. Bez dopisania zakresu $z<z_{\max}$ zapis dla wszystkich $z\ge 0$ jest niepełny i dla $z>z_{\max}$ błędny jako równość śladowa.

## D4. Ogon $P(n>N)$

### Założenia

$1<z<z_{\max}$, więc $G(z)={\rm Tr}[\rho z^{\hat n}]$ jest skończone z D3. $p_n\ge 0$, $\sum_n p_n=1$. $P(n>N)=\sum_{n>N}p_n=\sum_{n\ge N+1}p_n$.

### Wyprowadzenie, w całości wykonane

Dla $n\ge N+1$ i $z>1$ jest $z^n\ge z^{N+1}$, więc

$$
1\le \frac{z^n}{z^{N+1}}.
$$

Stąd

$$
\begin{aligned} P(n>N)&=\sum_{n>N}p_n\\ &\le \sum_{n>N}p_n\frac{z^n}{z^{N+1}}\\ &=\frac1{z^{N+1}}\sum_{n>N}p_nz^n\\ &\le \frac1{z^{N+1}}\sum_{n\ge 0}p_nz^n =\frac{G(z)}{z^{N+1}}. \end{aligned}
$$

To jest nierówność Markowa dla zmiennej $z^{\hat n}$. Krok $\sum_{n>N}\le\sum_{n\ge 0}$ wykorzystuje $p_nz^n\ge 0$.

### Testy graniczne

- $N\to\infty$: prawa strona dąży do $0$ przy ustalonym $z>1$ i skończonym $G(z)$, zgodnie z $P(n>N)\to 0$.
- $z\to 1^+$: prawa strona dąży do $1$, nierówność staje się trywialna $P(n>N)\le 1$.
- $N=-1$: $P(n>-1)=1\le G(z)$, co jest prawdą, bo dla $z>1$ jest $G(z)\ge G(1)=1$.
- $z\to z_{\max}^-$: $G(z)\to+\infty$, oszacowanie staje się bezużyteczne, ale pozostaje prawdziwe. Optymalizacja po $z$ w $(1,z_{\max})$ jest więc istotna.

### Werdykt D4: CORRECT AS USED

Przy założeniu $1<z<z_{\max}$ dowód jest kompletny. Bez $z<z_{\max}$ nie wolno używać $G(z)$ jako skończonej wartości oczekiwanej.

## D5. Łagodny pomiar i obcięcie do $n\le N$

### Założenia precyzyjne

$P=\sum_{n=0}^N|n\rangle\langle n|$ jest rzutnikiem na $n\le N$. Dla $i=1,2$:

$$
\varepsilon_i={\rm Tr}[(I-P)\rho_i]=1-{\rm Tr}[P\rho_i],\qquad 0\le\varepsilon_i\le 1.
$$

$D$ dla operatorów hermitowskich, także podznormalizowanych, to $D(A,B)=\frac12\|A-B\|_1$. W nierówności występuje $P\rho_iP$, a nie znormalizowana wersja $P\rho_iP/{\rm Tr}[P\rho_i]$.

### Lemat użyty, wersja dokładna

Lemat o łagodnym pomiarze, wersja rzutnikowa: jeżeli $\rho$ jest stanem, $P$ rzutnikiem i ${\rm Tr}[P\rho]\ge 1-\varepsilon$, to

$$
\frac12\|\rho-P\rho P\|_1\le\sqrt\varepsilon,\qquad\text{czyli}\qquad \|\rho-P\rho P\|_1\le 2\sqrt\varepsilon.
$$

Dowód wykonany w zapisie blokowym. Niech $Q=I-P$ i w rozkładzie $P,Q$ będzie $\rho=\begin{pmatrix}A&B\\B^\dagger&C\end{pmatrix}$. Wtedy ${\rm Tr}\,C=\varepsilon$, ${\rm Tr}\,A=1-\varepsilon$, a

$$
\rho-P\rho P=\begin{pmatrix}0&B\\B^\dagger&C\end{pmatrix}.
$$

Z dodatniości $\rho$ jest $B=A^{1/2}XC^{1/2}$ dla pewnego $X$ o normie operatorowej co najwyżej $1$, więc $\|B\|_1\le\sqrt{{\rm Tr}\,A\,{\rm Tr}\,C}=\sqrt{\varepsilon(1-\varepsilon)}$. Stąd

$$
\|\rho-P\rho P\|_1\le {\rm Tr}\,C+2\|B\|_1 \le\varepsilon+2\sqrt{\varepsilon(1-\varepsilon)}\le 2\sqrt\varepsilon,
$$

gdzie ostatnia nierówność to $\sqrt\varepsilon+2\sqrt{1-\varepsilon}\le 2$ dla $0\le\varepsilon\le 1$.

### Wyprowadzenie nierówności, wykonane

Z odwrotnej nierówności trójkąta:

$$
\begin{aligned} |D(\rho_1,\rho_2)-D(P\rho_1P,P\rho_2P)| &\le \frac12\|(\rho_1-P\rho_1P)-(\rho_2-P\rho_2P)\|_1\\ &\le \frac12\|\rho_1-P\rho_1P\|_1+\frac12\|\rho_2-P\rho_2P\|_1\\ &\le \sqrt{\varepsilon_1}+\sqrt{\varepsilon_2}. \end{aligned}
$$

### Renormalizacja, omówienie

$P\rho P$ ma ślad $1-\varepsilon$, więc nie jest stanem. Jeżeli dalej użyta jest znormalizowana wersja $\rho^P=P\rho P/(1-\varepsilon)$, to powyższa nierówność nie przenosi się automatycznie. Wtedy

$$
\frac12\|\rho-\rho^P\|_1\le \sqrt\varepsilon+\frac{\varepsilon}{2},
$$

bo dochodzi koszt renormalizacji $\|P\rho P-\rho^P\|_1/2=\varepsilon/2$. Dla pary dałoby to $\sqrt{\varepsilon_1}+\sqrt{\varepsilon_2}+(\varepsilon_1+\varepsilon_2)/2$. W zapisie z D5 renormalizacja nie występuje, więc dodatkowy wyraz nie jest potrzebny, ale trzeba go dopisać, gdy tylko $D$ jest liczone między znormalizowanymi stanami obciętymi.

### Testy graniczne

- $\varepsilon_1=\varepsilon_2=0$: obie strony są zerowe, bo $P\rho_iP=\rho_i$.
- $\varepsilon_i=1$: prawa strona to $2$, lewa co najwyżej $1$, bo $D\le 1$ dla stanów i $D(P\rho_1P,P\rho_2P)=0$. Oszacowanie jest prawdziwe, ale luźne.
- Małe $\varepsilon$: dominuje $\sqrt\varepsilon$, a nie $\varepsilon$. Jest to ostre co do rzędu, co widać na czystym stanie $\sqrt{1-\varepsilon}|0\rangle+\sqrt\varepsilon|1\rangle$.

### Werdykt D5: CORRECT AS USED

Dla nieznormalizowanych $P\rho_iP$ nierówność jest poprawna z lematem w wersji podanej powyżej. Uwaga o renormalizacji jest zastrzeżeniem interpretacyjnym, nie poprawką do zapisu z D5.

## D6. Zaburzenie $p_H$ przez zaburzenie obu stanów

### Założenia precyzyjne

Niech $(E,S)$ będzie parą pierwotną, a $(E',S')$ parą zaburzoną. $F$ to kwadratowa wierność Uhlmanna z D2. Zakładam, że $E',S'$ są prawidłowymi stanami. Jeżeli są wyznaczone przez zaburzone macierze kowariancji, to macierze muszą pozostać fizyczne i, gdy (15) ma być użyte do $F(E,E')$ i $F(S,S')$, środki muszą pozostać równe w każdej parze, inaczej potrzebny jest czynnik od przesunięcia.

$\Delta p_H$ oznacza różnicę $p_H(E,S)-p_H(E',S')$ w wartości bezwzględnej.

### Wyprowadzenie, wykonane poza standardowym lematem

Krok 1, Helstrom: $p_H=(1-D)/2$, więc

$$
|\Delta p_H|=\frac12|D(E,S)-D(E',S')|.
$$

Krok 2, nierówność trójkąta dla metryki $D$:

$$
|D(E,S)-D(E',S')|\le D(E,E')+D(S,S').
$$

Wykonałem obie strony przez $D(E,S)\le D(E,E')+D(E',S')\le D(E,E')+D(E',S)+D(S,S')$ i symetrycznie.

Krok 3, lemat Fuchsa-van de Graafa, wersja dla wierności kwadratowej, założony jako standardowy lemat:

$$
D(\rho,\rho')\le\sqrt{1-F(\rho,\rho')}.
$$

Złożenie daje

$$
|\Delta p_H|\le \frac{\sqrt{1-F(E,E')}+\sqrt{1-F(S,S')}}{2}.
$$

### Testy graniczne

- Brak zaburzenia: $F=1$, prawa strona $0$, lewa $0$.
- Zaburzenie do stanów ortogonalnych: $F=0$, prawa strona $1$, lewa co najwyżej $1/2$, bo $p_H\in[0,1/2]$. Oszacowanie jest prawdziwe, ale nie ostre. Jest to cena użycia osobnych oszacowań dla $E$ i $S$.
- Zaburzenie tylko jednego stanu: drugi wyraz znika i zostaje połowa pierwiastka dla tego stanu.

### Werdykt D6: CORRECT AS USED

Nierówność wynika z metryki $D$ i górnego oszacowania Fuchsa-van de Graafa. Nie wymaga gaussowskości ani równych średnich w samej nierówności, tylko w ewentualnym liczeniu $F$ wzorem (15).

## D7. Symetria sprzężenia dla $C(k,l)$

### Założenia precyzyjne

$k,l\in\mathbb R\setminus\{0\}$, $a>0$, $\kappa>0$, $\lambda>0$. Używam gałęzi głównej logarytmu: ${\rm Log}\,z=\ln|z|+i\,{\rm Arg}\,z$, ${\rm Arg}\,z\in(-\pi,\pi]$. W szczególności na ujemnej półosi rzeczywistej

$$
{\rm Arg}(-x)=+\pi\quad\text{dla }x>0,
$$

a nie $-\pi$. Potęga jest zdefiniowana przez tę gałąź:

$$
\left(\frac{l}{a}\right)^{ik/a}=\exp\left(\frac{ik}{a}{\rm Log}\frac{l}{a}\right).
$$

Dla $l<0$ jest ${\rm Log}(l/a)=\ln|l/a|+i\pi$. Funkcja $\Gamma$ jest użyta przy ${\rm Re}\,z=1>0$, więc nie ma bieguna.

Wzór:

$$
C(k,l)=\frac{i\,e^{\pi k/(2a)}\,(l/a)^{ik/a}\,[\operatorname{sgn}k+\operatorname{sgn}l]\,\Gamma(1-ik/a)}{4\pi\sqrt{|kl|}}.
$$

### Wyprowadzenie, w całości wykonane

Dla $k=\kappa$, $l=\lambda$ jest $\operatorname{sgn}k+\operatorname{sgn}l=2$, więc

$$
C(\kappa,\lambda)=\frac{i\,e^{\pi\kappa/(2a)}\,(\lambda/a)^{i\kappa/a}\,\Gamma(1-i\kappa/a)}{2\pi\sqrt{\kappa\lambda}}.
$$

Dla $k=-\kappa$, $l=-\lambda$ jest $\operatorname{sgn}k+\operatorname{sgn}l=-2$. Obliczam czynniki po kolei:

- $e^{\pi k/(2a)}=e^{-\pi\kappa/(2a)}$;
- ${\rm Log}(-\lambda/a)=\ln(\lambda/a)+i\pi$, więc

$$
\left(-\frac{\lambda}{a}\right)^{-i\kappa/a} =\left(\frac{\lambda}{a}\right)^{-i\kappa/a} \exp\left(i\pi\left(-\frac{i\kappa}{a}\right)\right) =\left(\frac{\lambda}{a}\right)^{-i\kappa/a}e^{+\pi\kappa/a};
$$

- $\Gamma(1-ik/a)=\Gamma(1+i\kappa/a)$;
- $\sqrt{|kl|}=\sqrt{\kappa\lambda}$.

Zatem

$$
\begin{aligned} C(-\kappa,-\lambda) &=\frac{i\,e^{-\pi\kappa/(2a)}\,(\lambda/a)^{-i\kappa/a}\,e^{+\pi\kappa/a}\,(-2)\,\Gamma(1+i\kappa/a)}{4\pi\sqrt{\kappa\lambda}}\\ &=\frac{-i\,e^{+\pi\kappa/(2a)}\,(\lambda/a)^{-i\kappa/a}\,\Gamma(1+i\kappa/a)}{2\pi\sqrt{\kappa\lambda}}. \end{aligned}
$$

Sprzężenie $C(\kappa,\lambda)$: $\overline i=-i$, czynnik wykładniczy jest rzeczywisty, $\overline{(\lambda/a)^{i\kappa/a}}=(\lambda/a)^{-i\kappa/a}$, bo $\lambda/a>0$, a $\overline{\Gamma(1-i\kappa/a)}=\Gamma(1+i\kappa/a)$ z odbicia Schwarza, co dla ${\rm Re}\,z>0$ wynika wprost z całki $\Gamma(z)=\int_0^\infty t^{z-1}e^{-t}dt$ przez sprzężenie pod całką. Mianownik jest rzeczywisty. Zatem

$$
\overline{C(\kappa,\lambda)} =\frac{-i\,e^{+\pi\kappa/(2a)}\,(\lambda/a)^{-i\kappa/a}\,\Gamma(1+i\kappa/a)}{2\pi\sqrt{\kappa\lambda}} =C(-\kappa,-\lambda).
$$

### Testy graniczne i znaczenie gałęzi

- Moduły są równe: $|\Gamma(1+ix)|=|\Gamma(1-ix)|$, więc $|C(-\kappa,-\lambda)|=|C(\kappa,\lambda)|$.
- Dla $k$ i $l$ o przeciwnych znakach jest $\operatorname{sgn}k+\operatorname{sgn}l=0$, więc $C=0$. Sprawdzana tożsamość dotyczy tylko przypadku obu dodatnich przeciw obu ujemnym.
- Gdyby przyjąć ${\rm Arg}(-x)=-\pi$, czynnik $(-\lambda/a)^{-i\kappa/a}$ dostałby $e^{-\pi\kappa/a}$ zamiast $e^{+\pi\kappa/a}$, a wynik różniłby się od sprzężenia o czynnik $e^{-2\pi\kappa/a}$. Tożsamość zachodzi więc tylko przy jawnym wyborze ${\rm Arg}=+\pi$ na ujemnej półosi, czyli standardowej gałęzi głównej z przedziałem $(-\pi,\pi]$.

### Werdykt D7: CORRECT AS USED

Przy gałęzi głównej i ${\rm Arg}(-x)=+\pi$ tożsamość zachodzi dokładnie. Bez ustalenia gałęzi zapis $(l/a)^{ik/a}$ dla $l<0$ jest niejednoznaczny.

## Uwaga końcowa raportu

D1 pozostaje w wersjach v1 i v2. D2-D7 powyżej tworzą z nimi raport M_T4_BLIND. Żadna z sekcji D2-D7 nie zakłada poprawności (13) z D1 poza tym, że D2 używa $\sigma_E$ i $\sigma_S$ jako macierzy, a D5-D6 używają ogólnych własności $D$ i $F$.