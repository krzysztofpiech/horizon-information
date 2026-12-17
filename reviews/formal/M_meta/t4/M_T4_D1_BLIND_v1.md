# M_T4_D1_BLIND_v1

**Status:** wynik BLIND, recenzent M, dla arXiv:2512.24424v2. Wyprowadzenie wyłącznie z definicji podanych w poleceniu. Nie korzystałem z formuł porównawczych z publikacji i nie zakładałem poprawności żadnego jej równania wynikowego.

## 0. Notacja i założenia

$[a,a^\dagger]=[b,b^\dagger]=1$, pozostałe komutatory między $a,b$ znikają. Zapis $z^*$ oznacza sprzężenie zespolone $z$, a $\alpha'$, $\beta'$ to pełne nazwy współczynników, nie pochodne. W szczególności $(\alpha')^*$ to sprzężenie $\alpha'$.

$$
|E\rangle=\frac{1}{\cosh s}\sum_{n\ge 0}(\tanh s)^n|n,n\rangle ,\qquad s\ge 0\ {\rm rzeczywiste}
$$

Stan $S$ to iloczyn dwóch termicznych stanów zredukowanych stanu $E$. Pozostałe mody są w próżni Minkowskiego w obu stanach.

$$
x=\frac{d+d^\dagger}{\sqrt2},\qquad p=\frac{d-d^\dagger}{i\sqrt2},\qquad \sigma_{ij}=\langle X_iX_j+X_jX_i\rangle
$$

$$
d=\alpha a+\alpha' a^\dagger+\beta b+\beta' b^\dagger+d_\perp
$$

Zakładam $[d,d^\dagger]=1$ oraz $\langle d\rangle=0$, co będzie sprawdzone poniżej. Konwencja próżni: dla mody w próżni $\sigma=I$.

Ważna uwaga warunkowa. Momenty $d_\perp$ nie są wyznaczone przez same $\alpha,\alpha',\beta,\beta'$. Wprowadzam

$$
P:=\langle d_\perp^\dagger d_\perp\rangle ,\qquad Q:=\langle d_\perp^2\rangle
$$

w stanie, w którym pozostałe mody są w próżni. Ponieważ stan całkowity jest iloczynem stanu modów $a,b$ i próżni pozostałych modów, $P$ i $Q$ są takie same dla $E$, $S$ i pełnej próżni, a wyrazy mieszane $a,b$ z $d_\perp$ znikają po uśrednieniu. Najpierw podam wzory ogólne z $P,Q$, potem użyję podanej własności próżni do ich eliminacji.

## 1. Momenty drugiego rzędu dla stanu splątanego $E$

Niech

$$
c=\cosh s,\qquad t=\tanh s,\qquad N_0=\sinh^2 s,\qquad K_0=\sinh s\cosh s.
$$

Wtedy $1-t^2=1/c^2$ oraz dla $|r|<1$

$$
\sum_{n\ge 0} r^n=\frac1{1-r},\qquad \sum_{n\ge 0} n r^n=\frac{r}{(1-r)^2}.
$$

Amplitudy Schmidta to $c_n=t^n/c$.

### 1.1 Momenty liniowe i diagonalne

$a|n,n\rangle=\sqrt n\,|n-1,n\rangle$ jest ortogonalne do każdego $|m,m\rangle$, bo pierwsza liczba obsadzenia $n-1$ nie równa się drugiej $n$. Zatem

$$
\langle a\rangle_E=\langle a^\dagger\rangle_E=\langle b\rangle_E=\langle b^\dagger\rangle_E=0.
$$

Podobnie

$$
\langle a^\dagger a\rangle_E=\frac1{c^2}\sum_n n t^{2n} =\frac1{c^2}\frac{t^2}{(1-t^2)^2} =\frac1{c^2}t^2c^4=t^2c^2=\sinh^2 s.
$$

Ten sam rachunek dla $b$ daje

$$
\langle a^\dagger a\rangle_E=\langle b^\dagger b\rangle_E=\sinh^2 s=:N_0.
$$

Z komutatora:

$$
\langle aa^\dagger\rangle_E=\langle a^\dagger a\rangle_E+1=\cosh^2 s,
$$

$$
\langle bb^\dagger\rangle_E=\cosh^2 s.
$$

### 1.2 Anomalny korelator $\langle ab\rangle$

$$
ab|n,n\rangle=n|n-1,n-1\rangle .
$$

Zatem tylko $m=n-1$ przyczynia się do wartości oczekiwanej:

$$
\begin{aligned} \langle ab\rangle_E &=\sum_{n\ge 1}c_{n-1}^*c_n\,n \\ &=\frac1{c^2}\sum_{n\ge 1}n t^{2n-1} \\ &=\frac1{c^2}\frac1t\sum_{n\ge 1}n(t^2)^n \\ &=\frac1{c^2}\frac1t\frac{t^2}{(1-t^2)^2} \\ &=\frac1{c^2}t\,c^4=t c^2=\sinh s\cosh s. \end{aligned}
$$

Czyli, dla $s$ rzeczywistego,

$$
\langle ab\rangle_E=K_0=\frac12\sinh 2s\ge 0,\qquad  \langle a^\dagger b^\dagger\rangle_E=\langle ab\rangle_E^*=K_0.
$$

Znak jest dodatni, a nie ujemny: wynika wprost z dodatnich amplitud $t^n/c$ w rozwinięciu Schmidta przy $s\ge 0$.

### 1.3 Znikające momenty

$$
a^\dagger b|n,n\rangle=\sqrt{n+1}\sqrt n\,|n+1,n-1\rangle,
$$

co nigdy nie jest proporcjonalne do $|m,m\rangle$, bo $n+1\ne n-1$. Zatem

$$
\langle a^\dagger b\rangle_E=0,\qquad \langle ab^\dagger\rangle_E=0.
$$

Analogicznie, $a^2|n,n\rangle\propto|n-2,n\rangle$, $a^{\dagger 2}|n,n\rangle\propto|n+2,n\rangle$, itd., więc

$$
\langle a^2\rangle_E=\langle a^{\dagger 2}\rangle_E= \langle b^2\rangle_E=\langle b^{\dagger 2}\rangle_E=0.
$$

Zbierając wszystkie potrzebne jednomiany drugiego rzędu, dla $E$:

| moment | wartość |
| --- | --- |
| $\langle a^\dagger a\rangle$, $\langle b^\dagger b\rangle$ | $\sinh^2 s$ |
| $\langle aa^\dagger\rangle$, $\langle bb^\dagger\rangle$ | $\cosh^2 s$ |
| $\langle ab\rangle$, $\langle a^\dagger b^\dagger\rangle$ | $\sinh s\cosh s$ |
| $\langle a^\dagger b\rangle$, $\langle ab^\dagger\rangle$ | $0$ |
| $\langle a^2\rangle$, $\langle a^{\dagger 2}\rangle$, $\langle b^2\rangle$, $\langle b^{\dagger 2}\rangle$ | $0$ |

Wygodnie wprowadzić $K:=\langle ab\rangle$. Dla $E$ przy $s$ rzeczywistym $K=K_0$ jest rzeczywiste. Wersję zespoloną $K$ omówię w sekcji 7, bo tam sprzężenia $K$ i $K^*$ przestają się pokrywać.

## 2. Momenty dla stanu separowalnego $S$

Ślad częściowy po $b$:

$$
{\rm Tr}_b|E\rangle\langle E| =\sum_n \frac{t^{2n}}{c^2}|n\rangle\langle n|.
$$

Jest to stan termiczny o rozkładzie geometrycznym $p_n=(1-t^2)t^{2n}$ i średnim obsadzeniu $t^2/(1-t^2)=\sinh^2 s$. Stan $S$ to $\rho_a^{th}\otimes\rho_b^{th}$, więc

$$
\langle a^\dagger a\rangle_S=\langle b^\dagger b\rangle_S=\sinh^2 s,
$$

$$
\langle aa^\dagger\rangle_S=\langle bb^\dagger\rangle_S=\cosh^2 s,
$$

a wszystkie momenty liniowe i kwadratowe $a^2$, $a^{\dagger 2}$ itd. znikają jak dla stanu termicznego.

Kluczowa różnica: dla iloczynu

$$
\langle ab\rangle_S=\langle a\rangle_S\langle b\rangle_S=0,
$$

$$
\langle a^\dagger b^\dagger\rangle_S=0,
$$

$$
\langle a^\dagger b\rangle_S=\langle a\rangle_S^*\langle b\rangle_S=0.
$$

Zatem $E$ i $S$ mają **identyczne** wszystkie momenty zachowujące liczbę cząstek, a różnią się wyłącznie anomalnymi korelatorami

$$
K_E=\sinh s\cosh s,\qquad K_S=0.
$$

To jest jedyne źródło różnicy $\sigma^E-\sigma^S$ w dalszych wzorach.

## 3. Macierz $\sigma$ przez $\langle d^\dagger d\rangle$ i $\langle d^2\rangle$

Z definicji $x,p$ i $[d,d^\dagger]=1$, czyli $dd^\dagger=d^\dagger d+1$:

$$
\begin{aligned} x^2&=\tfrac12\big(d^2+d^{\dagger 2}+dd^\dagger+d^\dagger d\big) =\tfrac12\big(d^2+d^{\dagger 2}+2d^\dagger d+1\big),\\ p^2&=-\tfrac12\big(d-d^\dagger\big)^2 =\tfrac12\big(-d^2-d^{\dagger 2}+2d^\dagger d+1\big). \end{aligned}
$$

Dalej

$$
\begin{aligned} xp&=\frac1{2i}\big(d^2-d^{\dagger 2}-1\big),\\ px&=\frac1{2i}\big(d^2-d^{\dagger 2}+1\big), \end{aligned}
$$

więc jedynki $\mp1$ kasują się w sumie:

$$
xp+px=\frac1i\big(d^2-d^{\dagger 2}\big).
$$

Ponieważ $\sigma_{xx}=2\langle x^2\rangle$, $\sigma_{pp}=2\langle p^2\rangle$, $\sigma_{xp}=\langle xp+px\rangle$, dostaję bez żadnych dodatkowych założeń o stanie, poza $\langle d\rangle=0$ i $[d,d^\dagger]=1$:

$$
\begin{aligned} \sigma_{xx}&=1+2\langle d^\dagger d\rangle+2\,{\rm Re}\,\langle d^2\rangle,\\ \sigma_{pp}&=1+2\langle d^\dagger d\rangle-2\,{\rm Re}\,\langle d^2\rangle,\\ \sigma_{xp}&=2\,{\rm Im}\,\langle d^2\rangle. \end{aligned}
$$

W szczególności dla próżni $\langle d^\dagger d\rangle=0$, $\langle d^2\rangle=0$ daje $\sigma=I$, zgodnie z konwencją. Czynnik $2$ przed ${\rm Re}$ i ${\rm Im}$ pochodzi z definicji $\sigma$ przez antykomutator, a $+1$ pochodzi z komutatora. Pominięcie któregokolwiek z nich jest błędem o czynnik lub przesunięcie.

## 4. $\langle d^\dagger d\rangle$ i $\langle d^2\rangle$ przez $\alpha,\alpha',\beta,\beta'$

Niech $d_{ab}=\alpha a+\alpha' a^\dagger+\beta b+\beta' b^\dagger$, więc $d=d_{ab}+d_\perp$. Wyrazy mieszane znikają, bo $\langle d_\perp\rangle=0$ i stan się faktoryzuje:

$$
\langle d^\dagger d\rangle=\langle d_{ab}^\dagger d_{ab}\rangle+P,\qquad \langle d^2\rangle=\langle d_{ab}^2\rangle+Q.
$$

### 4.1 $\langle d_{ab}^\dagger d_{ab}\rangle$

W bazie $(a,a^\dagger,b,b^\dagger)$ macierz $\langle v_i^\dagger v_j\rangle$ dla obu stanów, przy $N_0=\sinh^2 s$, to

$$
\begin{pmatrix} N_0 & 0 & 0 & K^*\\ 0 & N_0+1 & K & 0\\ 0 & K^* & N_0 & 0\\ K & 0 & 0 & N_0+1 \end{pmatrix}.
$$

Mnożąc przez współczynniki $u=(\alpha,\alpha',\beta,\beta')$:

$$
\begin{aligned} \langle d_{ab}^\dagger d_{ab}\rangle &=N_0\big(|\alpha|^2+|\alpha'|^2+|\beta|^2+|\beta'|^2\big) +|\alpha'|^2+|\beta'|^2\\ &\quad+K^*\big(\alpha^*\beta'+\beta^*\alpha'\big) +K\big((\alpha')^*\beta+(\beta')^*\alpha\big). \end{aligned}
$$

Dwa ostatnie wyrazy są wzajemnie sprzężone. Wprowadzam

$$
S_2:=|\alpha|^2+|\alpha'|^2+|\beta|^2+|\beta'|^2,\qquad F:=\alpha^*\beta'+\beta^*\alpha',
$$

wtedy

$$
\langle d_{ab}^\dagger d_{ab}\rangle =N_0S_2+|\alpha'|^2+|\beta'|^2+2\,{\rm Re}\,[K^*F].
$$

Uwaga o sprzężeniach: w $F$ występuje $\alpha^*$ razy $\beta'$ bez sprzężenia oraz $\beta^*$ razy $\alpha'$ bez sprzężenia. Zamiana $K\leftrightarrow K^*$ albo pominięcie sprzężeń w $F$ zmienia znak części zależnej od splątania, gdy współczynniki są zespolone.

### 4.2 $\langle d_{ab}^2\rangle$

Macierz $\langle v_iv_j\rangle$ to

$$
\begin{pmatrix} 0 & \cosh^2 s & K & 0\\ \sinh^2 s & 0 & 0 & K^*\\ K & 0 & 0 & \cosh^2 s\\ 0 & K^* & \sinh^2 s & 0 \end{pmatrix}.
$$

Stąd

$$
\begin{aligned} \langle d_{ab}^2\rangle &=\alpha\alpha'(\cosh^2 s+\sinh^2 s) +\beta\beta'(\cosh^2 s+\sinh^2 s)\\ &\quad+2K\alpha\beta+2K^*\alpha'\beta'. \end{aligned}
$$

Ponieważ $\cosh^2 s+\sinh^2 s=\cosh 2s$, przy

$$
A:=\alpha\alpha'+\beta\beta'
$$

mam

$$
\langle d_{ab}^2\rangle=A\cosh 2s+2K\alpha\beta+2K^*\alpha'\beta'.
$$

Zauważ asymetrię: $\alpha\beta$ mnoży $K$, a $\alpha'\beta'$ mnoży $K^*$. To nie jest pomyłka typograficzna, to konsekwencja kolejności operatorów $a,b$ kontra $a^\dagger,b^\dagger$.

### 4.3 Eliminacja $P,Q$ z podanej własności próżni

W pełnej próżni Minkowskiego $N_0=0$, $K=0$, więc

$$
\langle d^\dagger d\rangle_{\rm vac}=|\alpha'|^2+|\beta'|^2+P,\qquad \langle d^2\rangle_{\rm vac}=\alpha\alpha'+\beta\beta'+Q.
$$

Podana własność $\sigma_{\rm vac}=(1+2n_U)I$ oznacza, z wzorów z sekcji 3,

$$
1+2\langle d^\dagger d\rangle_{\rm vac}=(1+2n_U),\qquad {\rm Re}\,\langle d^2\rangle_{\rm vac}=0,\qquad {\rm Im}\,\langle d^2\rangle_{\rm vac}=0,
$$

czyli

$$
\langle d^\dagger d\rangle_{\rm vac}=n_U,\qquad \langle d^2\rangle_{\rm vac}=0.
$$

Zatem

$$
P=n_U-|\alpha'|^2-|\beta'|^2,\qquad Q=-\alpha\alpha'-\beta\beta'=-A.
$$

Podstawiam to do wzorów ogólnych. Wyrazy $|\alpha'|^2+|\beta'|^2$ kasują się w $\langle d^\dagger d\rangle$, a $A\cosh 2s-A=A(\cosh 2s-1)=2N_0A$. Ostatecznie, dla dowolnego $K$ (na razie zespolonego):

$$
\begin{aligned} \langle d^\dagger d\rangle &=n_U+N_0S_2+2\,{\rm Re}\,[K^*F],\\ \langle d^2\rangle &=2N_0A+2K\alpha\beta+2K^*\alpha'\beta'. \end{aligned}
$$

To jest forma, w której $d_\perp$ nie wnosi już żadnego nieznanego parametru poza $n_U$.

## 5. Wzory końcowe dla $E$ i $S$

Dla zadania $s$ jest rzeczywiste, więc $K_E$ jest rzeczywiste i $K_E^*=K_E$. Wtedy:

**Stan $E$: $K=K_0=\sinh s\cosh s$, $N_0=\sinh^2 s$**

$$
\begin{aligned} \langle d^\dagger d\rangle_E&=n_U+N_0S_2+2K_0\,{\rm Re}\,F,\\ \langle d^2\rangle_E&=2N_0A+2K_0(\alpha\beta+\alpha'\beta'). \end{aligned}
$$

**Stan $S$: $K=0$**

$$
\begin{aligned} \langle d^\dagger d\rangle_S&=n_U+N_0S_2,\\ \langle d^2\rangle_S&=2N_0A. \end{aligned}
$$

Podstawiając do sekcji 3:

$$
\begin{aligned} \sigma_{xx}^E&=1+2n_U+2N_0S_2+4K_0\,{\rm Re}\,F+4N_0\,{\rm Re}\,A+4K_0\,{\rm Re}\,(\alpha\beta+\alpha'\beta'),\\ \sigma_{pp}^E&=1+2n_U+2N_0S_2+4K_0\,{\rm Re}\,F-4N_0\,{\rm Re}\,A-4K_0\,{\rm Re}\,(\alpha\beta+\alpha'\beta'),\\ \sigma_{xp}^E&=4N_0\,{\rm Im}\,A+4K_0\,{\rm Im}\,(\alpha\beta+\alpha'\beta'), \end{aligned}
$$

$$
\begin{aligned} \sigma_{xx}^S&=1+2n_U+2N_0S_2+4N_0\,{\rm Re}\,A,\\ \sigma_{pp}^S&=1+2n_U+2N_0S_2-4N_0\,{\rm Re}\,A,\\ \sigma_{xp}^S&=4N_0\,{\rm Im}\,A. \end{aligned}
$$

Różnice, czyli czysta sygnatura splątania w macierzy kowariancji:

$$
\begin{aligned} \Delta\sigma_{xx}&=4K_0\,{\rm Re}\,[F+\alpha\beta+\alpha'\beta'],\\ \Delta\sigma_{pp}&=4K_0\,{\rm Re}\,[F-(\alpha\beta+\alpha'\beta')],\\ \Delta\sigma_{xp}&=4K_0\,{\rm Im}\,(\alpha\beta+\alpha'\beta'), \end{aligned}\qquad \Delta:=\sigma^E-\sigma^S.
$$

Wszystkie trzy różnice są proporcjonalne do $K_0$. Gdyby w artykule lub w obliczeniu pojawił się wyraz proporcjonalny do $N_0$ w $\Delta$, byłby to sygnał błędu, bo momenty zachowujące liczbę cząstek są w $E$ i $S$ identyczne.

## 6. Sprawdzenia

### 6.1 $s=0$

$N_0=0$, $K_0=0$, więc $\langle d^\dagger d\rangle=n_U$, $\langle d^2\rangle=0$ dla obu stanów i

$$
\sigma^E=\sigma^S=(1+2n_U)I.
$$

Jest to zgodne z tym, że dla $s=0$ stan $E$ to $|0,0\rangle$, a $S$ to iloczyn dwóch próżni. Kontrola spójności przechodzi.

### 6.2 $d=(a+b)/\sqrt2$

Tu $\alpha=\beta=1/\sqrt2$, $\alpha'=\beta'=0$, $d_\perp=0$. Wtedy $n_U=0$ z sekcji 4.3, bo $P=0$ i $|\alpha'|^2+|\beta'|^2=0$. Ponadto $S_2=1$, $A=0$, $F=0$, $\alpha\beta+\alpha'\beta'=1/2$. Zatem

$$
\langle d^\dagger d\rangle_E=\langle d^\dagger d\rangle_S=\sinh^2 s,
$$

$$
\langle d^2\rangle_E=\sinh s\cosh s,\qquad \langle d^2\rangle_S=0.
$$

Stąd

$$
\begin{aligned} \sigma_{xx}^E&=1+2\sinh^2 s+2\sinh s\cosh s=\cosh 2s+\sinh 2s=e^{2s},\\ \sigma_{pp}^E&=\cosh 2s-\sinh 2s=e^{-2s},\\ \sigma_{xp}^E&=0, \end{aligned}
$$

$$
\sigma_{xx}^S=\sigma_{pp}^S=1+2\sinh^2 s=\cosh 2s,\qquad \sigma_{xp}^S=0.
$$

Dla $E$ wyznacznik $\sigma_{xx}^E\sigma_{pp}^E=1$, czyli moda $d$ jest czysta i ściśnięta. Dla $S$ wyznacznik to $\cosh^2 2s>1$ dla $s>0$, czyli moda jest mieszana i izotropowa. Różnica $\Delta\sigma_{xx}=+\sinh 2s$, $\Delta\sigma_{pp}=-\sinh 2s$ jest bezpośrednią sygnaturą splątania.

### 6.3 Własny przykład zespolony z zachowanym komutatorem

Wybieram współczynniki zespolone, celowo tak, by $A\ne 0$, $F\ne 0$ i $\sigma_{xp}\ne 0$ już dla $S$:

$$
\alpha=\frac{1+i}{2},\quad \alpha'=\frac{1+i\sqrt3}{4},\quad \beta=\frac{\sqrt3-i}{4},\quad \beta'=\frac{i}{4}.
$$

Wtedy

$$
|\alpha|^2=\tfrac12,\quad |\alpha'|^2=\tfrac14,\quad |\beta|^2=\tfrac14,\quad |\beta'|^2=\tfrac1{16},
$$

$$
|\alpha|^2-|\alpha'|^2+|\beta|^2-|\beta'|^2=\tfrac7{16}.
$$

Dla $d_\perp$ biorę jedną dodatkową modę $c$, $d_\perp=\gamma c+\delta c^\dagger$, z $\delta=1/2$ rzeczywistym. Warunek próżni wymaga $Q=-A$, a komutator wymaga $[d_\perp,d_\perp^\dagger]=1-7/16=9/16$. Obliczam

$$
A=\alpha\alpha'+\beta\beta'=\frac{3-2\sqrt3}{16}+i\,\frac{2+3\sqrt3}{16},
$$

więc $|A|^2=13/64$. Kładę $P=|\delta|^2=1/4$, wtedy $|Q|^2/P=13/16$ i $|\gamma|^2-|\delta|^2=9/16$, zgodnie z wymaganym komutatorem. Jawnie

$$
\gamma=\frac{Q}{\delta}=\frac{2\sqrt3-3}{8}-i\,\frac{2+3\sqrt3}{8},\qquad Q=-A.
$$

Zatem $[d,d^\dagger]=7/16+9/16=1$, a $n_U=P+|\alpha'|^2+|\beta'|^2=9/16$.

Dodatkowo

$$
S_2=\frac{17}{16},\qquad  F=(\alpha')^*\beta+(\beta')^*\alpha=\frac18-\frac{3i}{8},\quad {\rm Re}\,F=\frac18,
$$

$$
\alpha\beta+\alpha'\beta'=\frac{2+\sqrt3}{16}+i\,\frac{2\sqrt3-1}{16}.
$$

Biorę wygodną wartość $s={\rm arsinh}\,1$, czyli $N_0=1$, $K_0=\sqrt2$. Wtedy

$$
\langle d^\dagger d\rangle_S=\frac{13}{8},\qquad \langle d^\dagger d\rangle_E=\frac{13}{8}+\frac{\sqrt2}{4},
$$

$$
\langle d^2\rangle_S=\frac{3-2\sqrt3}{8}+i\,\frac{2+3\sqrt3}{8},
$$

$$
\langle d^2\rangle_E= \frac{3-2\sqrt3+2\sqrt2+\sqrt6}{8} +i\,\frac{2+3\sqrt3-\sqrt2+2\sqrt6}{8}.
$$

Numerycznie: $\langle d^2\rangle_S\approx -0.0580+0.8995i$, $\langle d^2\rangle_E\approx 0.6016+1.3351i$. Stąd

$$
\begin{aligned} \sigma^S&\approx \begin{pmatrix} 4.134 & 1.799\\ 1.799 & 4.366 \end{pmatrix},\\ \sigma^E&\approx \begin{pmatrix} 6.160 & 2.670\\ 2.670 & 3.754 \end{pmatrix}. \end{aligned}
$$

Dokładnie: $\sigma_{xx}^S=5-\sqrt3/2$, $\sigma_{pp}^S=(7+\sqrt3)/2$, $\sigma_{xp}^S=(2+3\sqrt3)/4$; $\sigma_{xx}^E=(20-2\sqrt3+4\sqrt2+\sqrt6)/4$, $\sigma_{pp}^E=(14+2\sqrt3-\sqrt6)/4$, $\sigma_{xp}^E=(2+3\sqrt3-\sqrt2+2\sqrt6)/4$.

Różnice: $\Delta\sigma_{xx}=\sqrt2+\sqrt6/4\approx 2.026$, $\Delta\sigma_{pp}=-\sqrt6/4\approx -0.612$, $\Delta\sigma_{xp}=(-\sqrt2+2\sqrt6)/4\approx 0.871$.

Ten przykład pokazuje dwie rzeczy. Po pierwsze, wzory działają dla współczynników zespolonych i z nietrywialnym $d_\perp$. Po drugie, $\sigma_{xp}^S\ne 0$, więc sama niezerowa korelacja $xp$ nie dowodzi splątania. Dopiero pełne porównanie $E$ z $S$ albo niezmienniki z sekcji 7 są rozstrzygające.

## 7. Faza ściskania, względna faza sektorów detektora, obrót kwadratur

### 7.1 Faza ściskania

Uogólniam stan do fazy $\theta$:

$$
|E_\theta\rangle\propto\sum_n\big(e^{i\theta}\tanh s\big)^n|n,n\rangle.
$$

Wtedy $\langle a^\dagger a\rangle$ się nie zmienia, a

$$
K=e^{i\theta}\sinh s\cosh s,\qquad K^*=e^{-i\theta}\sinh s\cosh s.
$$

Wzory ogólne z sekcji 4, bez zakładania $K$ rzeczywistego, to

$$
\langle d^\dagger d\rangle=n_U+N_0S_2+2\,{\rm Re}\,[K^*F],
$$

$$
\langle d^2\rangle=2N_0A+2K\alpha\beta+2K^*\alpha'\beta'.
$$

Faza $\theta$ nie jest sama w sobie obserwowalna. Wchodzą tylko kombinacje względne: $\arg K+\arg(\alpha\beta)$, $-\arg K+\arg(\alpha'\beta')$ oraz $-\arg K+\arg F$. Zmiana $\theta$ o $\Delta$ jest równoważna jednoczesnej zmianie faz współczynników detektora w przeciwną stronę. W szczególności przyjęcie $K$ rzeczywistego i dodatniego w zadaniu to wybór konwencji fazowej dla $s$ rzeczywistego, a nie dowód, że faza ściskania nie ma znaczenia w ogóle.

### 7.2 Względna faza sektorów detektora

Przekształcenie $(\beta,\beta')\to e^{i\varphi}(\beta,\beta')$ przy stałych $(\alpha,\alpha')$ zachowuje $S_2$ i $|\beta'|^2$, ale zmienia

$$
A_\varphi=\alpha\alpha'+e^{i\varphi}\beta\beta',
$$

$$
F_\varphi=e^{i\varphi}(\alpha')^*\beta+e^{-i\varphi}(\beta')^*\alpha,
$$

$$
(\alpha\beta+\alpha'\beta')_\varphi=e^{i\varphi}(\alpha\beta+\alpha'\beta').
$$

Zatem już stan separowalny $S$ zależy od $\varphi$ przez ${\rm Re}\,A_\varphi$ i ${\rm Im}\,A_\varphi$. Jest to interferencja wkładów z sektorów $a$ i $b$ w jednej modzie $d$, a nie efekt splątania. Sygnatura splątania $\Delta\sigma$ też zależy od $\varphi$, bo $F$ i $\alpha\beta+\alpha'\beta'$ zależą od $\varphi$. Wniosek: nie można porównywać $\sigma^E$ i $\sigma^S$ przy różnych $\varphi$ ani zakładać $\varphi=0$ bez sprawdzenia definicji współczynników.

Podobnie względna faza wewnątrz sektora, np. $\alpha'\to e^{i\psi}\alpha'$ przy stałym $\alpha$, zmienia $A$, $F$ i $|\langle d^2\rangle|$, a więc fizyczną zawartość ściśnięcia i termiki mody $d$. Nie jest to obrót kwadratur.

### 7.3 Obrót kwadratur

Całkowita faza $d\to d_\chi=e^{i\chi}d$, czyli $(\alpha,\alpha',\beta,\beta')\to e^{i\chi}(\alpha,\alpha',\beta,\beta')$, daje

$$
x_\chi=\cos\chi\,x-\sin\chi\,p,\qquad p_\chi=\sin\chi\,x+\cos\chi\,p,
$$

$$
\sigma\mapsto R(\chi)\,\sigma\,R(\chi)^T.
$$

Wtedy $\langle d^\dagger d\rangle$ się nie zmienia, a $\langle d^2\rangle\to e^{2i\chi}\langle d^2\rangle$. Niezmienniki obrotu to

$$
{\rm Tr}\,\sigma=2\big(1+2\langle d^\dagger d\rangle\big),
$$

$$
\det\sigma=\big(1+2\langle d^\dagger d\rangle\big)^2-4|\langle d^2\rangle|^2,
$$

$$
\lambda_\pm=\big(1+2\langle d^\dagger d\rangle\big)\pm 2|\langle d^2\rangle|,
$$

gdzie $\lambda_\pm$ to wartości własne $\sigma$. Wybierając $\chi=-\tfrac12\arg\langle d^2\rangle$ można wyzerować $\sigma_{xp}$. Zatem pojedynczy $\sigma_{xp}\ne 0$ jest zależny od bazy kwadratur i nie jest niezmienniczą miarą splątania. Niezmiennicza treść to para $(\langle d^\dagger d\rangle,|\langle d^2\rangle|)$, a ściśnięcie poniżej poziomu stanu $S$ widać w $\lambda_-$.

W przykładzie z sekcji 6.3: $\lambda_-^S\approx 2.447$, $\lambda_-^E\approx 2.029$, więc splątanie obniża najmniejszą wartość własną i podnosi największą. W przykładzie $d=(a+b)/\sqrt2$: $\lambda_-^E=e^{-2s}$, $\lambda_-^S=\cosh 2s$.

## 8. Podsumowanie i lista pułapek

Wynik końcowy: $E$ i $S$ różnią się tylko przez $K$, a wszystkie współczynniki liczbowe, znaki i sprzężenia są podane w sekcji 5. Najczęstsze miejsca błędu, których wyprowadzenie powyżej rozstrzyga wprost:

- brak czynnika $2$ w $\sigma$ z definicji antykomutatorowej;
- brak $+1$ z $[d,d^\dagger]=1$ przy przejściu $\langle aa^\dagger\rangle=\langle a^\dagger a\rangle+1$;
- utożsamienie $\langle a^\dagger b^\dagger\rangle$ z $\langle ab\rangle$ bez sprzężenia, gdy $K$ jest zespolone;
- pomylenie $K$ z $K^*$ w $\langle d^2\rangle$: $\alpha\beta$ idzie z $K$, $\alpha'\beta'$ z $K^*$;
- pominięcie wyrazu $F$ w $\langle d^\dagger d\rangle$, czyli interferencji $(\alpha')^*\beta+(\beta')^*\alpha$;
- potraktowanie $d_\perp$ jako zera albo jako dowolnego szumu: jego wkład jest ustalony przez podaną izotropię próżni, $P=n_U-|\alpha'|^2-|\beta'|^2$, $Q=-A$;
- uznanie $\sigma_{xp}\ne 0$ za dowód splątania, mimo że $S$ może mieć $\sigma_{xp}^S=4N_0\,{\rm Im}\,A\ne 0$;
- uznanie $\langle d^2\rangle_{\rm vac}=0$ za tożsamość dla dowolnego trybu Bogoliubova: jest to konsekwencja podanego założenia o izotropii próżni dla tego konkretnego $d$, a nie ogólny fakt.

Jeżeli podana izotropia próżni miałaby nie obowiązywać, należy użyć wersji warunkowej z sekcji 4, z jawnymi $P$ i $Q$, zamiast wzorów końcowych z sekcji 5.