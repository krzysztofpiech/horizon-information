# M_T4_D1_BLIND_v2

M_T4_D1_BLIND_v1 pozostaje bez zmian. Poniżej tylko porównanie jej z przepisanymi równaniami (13) i (14). Nie szukałem recenzji i nie otwieram innych wyników.

## 0. Oznaczenia z v1

$$
N_0=\sinh^2 s,\qquad K_0=\sinh s\cosh s,\qquad 2\sinh 2s=4K_0
$$

$$
S_2=|\alpha|^2+|\alpha'|^2+|\beta|^2+|\beta'|^2,\qquad A=\alpha\alpha'+\beta\beta',\qquad F=\alpha^*\beta'+\beta^*\alpha'.
$$

Wyniki v1, które porównuję:

$$
\begin{aligned} \sigma_{xx}^S&=1+2n_U+2N_0S_2+4N_0{\rm Re}\,A,\\ \sigma_{pp}^S&=1+2n_U+2N_0S_2-4N_0{\rm Re}\,A,\\ \sigma_{xp}^S&=4N_0{\rm Im}\,A, \end{aligned}
$$

$$
\begin{aligned} \Delta_{xx}&:=\sigma_{xx}^E-\sigma_{xx}^S=+4K_0{\rm Re}\,[F+\alpha\beta+\alpha'\beta'],\\ \Delta_{pp}&:=\sigma_{pp}^E-\sigma_{pp}^S=+4K_0{\rm Re}\,[F-(\alpha\beta+\alpha'\beta')],\\ \Delta_{xp}&:=\sigma_{xp}^E-\sigma_{xp}^S=+4K_0{\rm Im}\,(\alpha\beta+\alpha'\beta'). \end{aligned}
$$

## 1. Przełożenie $L$ i $M$ na oznaczenia v1

Z definicji $A_{plus}=\alpha+(\alpha')^*$, $B_{plus}=\beta+(\beta')^*$, $A_{minus}=\alpha-(\alpha')^*$, $B_{minus}=\beta-(\beta')^*$:

$$
\begin{aligned} |A_{plus}|^2&=|\alpha|^2+|\alpha'|^2+2{\rm Re}\,(\alpha\alpha'),\\ |B_{plus}|^2&=|\beta|^2+|\beta'|^2+2{\rm Re}\,(\beta\beta'),\\ |A_{minus}|^2&=|\alpha|^2+|\alpha'|^2-2{\rm Re}\,(\alpha\alpha'),\\ |B_{minus}|^2&=|\beta|^2+|\beta'|^2-2{\rm Re}\,(\beta\beta'). \end{aligned}
$$

Zatem

$$
L_{11}=S_2+2{\rm Re}\,A,\qquad L_{22}=S_2-2{\rm Re}\,A,\qquad L_{12}=2{\rm Im}\,A.
$$

Dla $M$:

$$
\begin{aligned} B_{plus}A_{plus} &=\alpha\beta+F^*+(\alpha'\beta')^*,\\ B_{minus}A_{minus} &=\alpha\beta-F^*+(\alpha'\beta')^*, \end{aligned}
$$

ponieważ $\alpha(\beta')^*+\beta(\alpha')^*=F^*$. Biorąc części rzeczywiste, ${\rm Re}\,z^*={\rm Re}\,z$, dostaję

$$
\begin{aligned} {\rm Re}\,(B_{plus}A_{plus})&={\rm Re}\,[F+\alpha\beta+\alpha'\beta'],\\ {\rm Re}\,(B_{minus}A_{minus})&={\rm Re}\,[\alpha\beta+\alpha'\beta'-F],\\ M_{11}&=-{\rm Re}\,[F+\alpha\beta+\alpha'\beta'],\\ M_{22}&=+{\rm Re}\,[\alpha\beta+\alpha'\beta'-F],\\ M_{12}&=-{\rm Im}\,(\alpha\beta+\alpha'\beta'). \end{aligned}
$$

## 2. Porównanie $\sigma_S$, równanie (14)

| Składowa | BLIND v1 | Artykuł (14) | Różnica |
| --- | --- | --- | --- |
| $\sigma_{xx}^S$ | $1+2n_U+2N_0S_2+4N_0{\rm Re}\,A$ | $1+2n_U+2N_0L_{11}=1+2n_U+2N_0S_2+4N_0{\rm Re}\,A$ | $0$ |
| $\sigma_{xp}^S$ | $4N_0{\rm Im}\,A$ | $2N_0L_{12}=4N_0{\rm Im}\,A$ | $0$ |
| $\sigma_{pp}^S$ | $1+2n_U+2N_0S_2-4N_0{\rm Re}\,A$ | $1+2n_U+2N_0L_{22}=1+2n_U+2N_0S_2-4N_0{\rm Re}\,A$ | $0$ |

Wniosek cząstkowy: (14) zgadza się z v1 we wszystkich trzech niezależnych składowych. Zgodność $\sigma_S$ dowodzi też, że interpretacja $A_{plus}$, $A_{minus}$, $B_{plus}$, $B_{minus}$ i sprzężeń $(\alpha')^*$, $(\beta')^*$ w porównaniu jest ta sama, co w v1. Gdyby błąd leżał w tych definicjach, $\sigma_S$ na ogół by się nie zgodziło.

## 3. Porównanie $\sigma_E$, równanie (13)

Artykuł daje $\Delta^{art}=2\sinh 2s\,M=4K_0M$. Porównuję sam przyrost splątania:

| Składowa | BLIND v1 | Artykuł (13) | Różnica: artykuł minus BLIND |
| --- | --- | --- | --- |
| $\Delta_{xx}$ | $+4K_0{\rm Re}\,[F+\alpha\beta+\alpha'\beta']$ | $-4K_0{\rm Re}\,[F+\alpha\beta+\alpha'\beta']$ | $-8K_0{\rm Re}\,[F+\alpha\beta+\alpha'\beta']$ |
| $\Delta_{xp}$ | $+4K_0{\rm Im}\,(\alpha\beta+\alpha'\beta')$ | $-4K_0{\rm Im}\,(\alpha\beta+\alpha'\beta')$ | $-8K_0{\rm Im}\,(\alpha\beta+\alpha'\beta')$ |
| $\Delta_{pp}$ | $+4K_0{\rm Re}\,[F-(\alpha\beta+\alpha'\beta')]$ | $-4K_0{\rm Re}\,[F-(\alpha\beta+\alpha'\beta')]$ | $-8K_0{\rm Re}\,[F-(\alpha\beta+\alpha'\beta')]$ |

Czyli nie jest to błąd w jednej składowej:

$$
\Delta^{art}=-\Delta^{BLIND},\qquad \sigma_E^{art}=2\sigma_S-\sigma_E^{BLIND}.
$$

Wszystkie trzy znaki $M$ są odwrócone względem v1: $M_{11}$, $M_{12}$ i $M_{22}$.

## 4. Pierwsze miejsce rozbieżności

Rozbieżność nie powstaje w wyrazach $N_0$, $n_U$, $S_2$ ani $A$, bo te dają zgodne $\sigma_S$. Powstaje dopiero przy wejściu $K=\langle ab\rangle$:

- w $\langle d^\dagger d\rangle$ przez $2{\rm Re}\,[K^*F]$,
- w $\langle d^2\rangle$ przez $2K\alpha\beta+2K^*\alpha'\beta'$.

Niezależna kontrola znaku $K$ metodą Heisenberga, odrębna od rozwinięcia Schmidta w v1: dla $U=\exp[s(a^\dagger b^\dagger-ab)]$ jest

$$
\frac{d}{ds}U^\dagger aU=U^\dagger b^\dagger U,\qquad \frac{d}{ds}U^\dagger b^\dagger U=U^\dagger aU,
$$

więc $U^\dagger aU=a\cosh s+b^\dagger\sinh s$. Stąd

$$
\langle ab\rangle_E =\langle 0|U^\dagger abU|0\rangle =\cosh s\sinh s\,\langle 0|aa^\dagger|0\rangle =+\sinh s\cosh s.
$$

Znak $+$ jest wymuszony przez $+s$ w wykładniku w (5) i przez $\langle 0|aa^\dagger|0\rangle=+1$.

Diagnostyka na prostym przypadku $d=(a+b)/\sqrt2$, gdzie $F=0$, $A=0$:

- v1: $\sigma_E^{BLIND}={\rm diag}(e^{2s},e^{-2s})$, czyli $x_d$ jest antyściśnięta, $p_d$ ściśnięta.
- artykuł: $\sigma_E^{art}={\rm diag}(e^{-2s},e^{2s})$, czyli odwrotnie.

Bezpośredni rachunek z $K>0$ daje $\langle (X_a+X_b)^2\rangle=e^{2s}$ i $\langle (P_a+P_b)^2\rangle=e^{-2s}$, a $x_d=(X_a+X_b)/\sqrt2$, $p_d=(P_a+P_b)/\sqrt2$. Artykuł wymagałby $K<0$, czyli stanu z $-s$.

## 5. Konwencja bazy a rzeczywista zmiana

| Transformacja | $\sigma_S$ | $\Delta$ | Czy zachowuje parę? |
| --- | --- | --- | --- |
| Jednoczesna zmiana faz modów $a,b$ i odpowiadająca zmiana współczynników $d$, tak by $d$ się nie zmieniło | bez zmian | bez zmian | tak, czysta konwencja |
| Tylko detektor: $(\beta,\beta')\to(-\beta,-\beta')$, stan bez zmian | bez zmian | znak odwrócony | nie, inny detektor |
| Tylko przygotowanie: $s\to -s$, czyli faza ściskania $\theta\to\theta+\pi$, detektor bez zmian | bez zmian | znak odwrócony | nie, inny stan splątany o tych samych marginalach |
| Obrót kwadratur $d\to e^{i\chi}d$ | obraca się | obraca się | zachowuje ${\rm Tr}\,\sigma$, $\det\sigma$ i wartości własne, ale nie daje globalnego minusa |
| Zamiana $x\leftrightarrow p$ | zamienia $xx$ z $pp$, odwraca $xp$ | zamienia $\Delta_{xx}$ z $\Delta_{pp}$, odwraca $\Delta_{xp}$ | nie jest globalnym minusem, poza przypadkiem szczególnym |

Kluczowy argument przeciw tłumaczeniu rotacją: obrót zachowuje ${\rm Tr}\,\Delta=8K_0{\rm Re}\,F$, a globalny minus odwraca ten ślad. Dla ${\rm Re}\,F\ne 0$ żadna rotacja nie zamieni v1 w artykuł. Dla ${\rm Re}\,F=0$, na przykład w przypadku $d=(a+b)/\sqrt2$, odwrócenie znaku naśladuje rotację o $\pi/2$, ale to jest przypadek szczególny, nie dowód ogólny.

Podobnie $x\leftrightarrow p$ nie tłumaczy wyniku ogólnego, bo wymagałoby $\Delta_{pp}^{BLIND}=-\Delta_{xx}^{BLIND}$, czyli ${\rm Re}\,F=0$.

Wniosek: rozbieżność nie jest konwencją bazy. Jest albo rzeczywistym błędem znaku w członie splątania, albo niezgodnością konwencji $K$ ze współczynnikami $\beta,\beta'$: ta sama konwencja musi być użyta w (5) i w (10)-(12). Użycie $K$ z jedną konwencją i $\beta$ z przeciwną daje dokładnie globalny minus.

## 6. Co można, a czego nie można wywnioskować

Można wywnioskować:

- (14) jest poprawna w podanym zapisie.
- (13) w podanym zapisie odwraca kierunek ściśnięcia: która kwadratura jest ściśnięta, a która antyściśnięta, jest zamieniona.
- Moduły $|\Delta|$ są takie same, więc samo stwierdzenie $\sigma_E\ne\sigma_S$ przetrwa odwrócenie znaku, ale stwierdzenie o kierunku ściśnięcia nie.
- W przykładzie zespolonym z v1 różnica jest też ilościowa w niezmiennikach: dla $s={\rm arsinh}\,1$ jest ${\rm Tr}\,\sigma_E^{BLIND}\approx 9.914$, ${\rm Tr}\,\sigma_E^{art}\approx 7.086$, $\det\sigma_E^{BLIND}\approx 15.996$, $\det\sigma_E^{art}\approx 9.633$, przy ${\rm Tr}\,\sigma_S=8.5$. Dla $d=(a+b)/\sqrt2$ ślad i wyznacznik przypadkowo się pokrywają, więc ten przypadek nie wystarczy do rozstrzygnięcia ogólnego.

Nie można wywnioskować bez dalszych obliczeń:

- czy źródłem jest oryginalny PDF, czy błąd przepisywania w poleceniu;
- czy obliczenia numeryczne, wykresy i dalsze wnioski artykułu użyły znaku z (13), czy poprawnego znaku mimo literówki w tekście;
- czy artykuł definiuje w (5) $+s$ czy $-s$ w oryginalnym PDF, co zmieniłoby kwalifikację błędu;
- czy dalsze wielkości zależne od $\sigma_E$, na przykład najmniejsza wartość własna, czystość czy miara splątania, zostały policzone ze znakiem poprawnym, czy z odwróconym.

## 7. Co sprawdzić w oryginalnym PDF

1. Znak w (5): $\exp[+s(a^\dagger b^\dagger-ab)]$ czy $\exp[-s(a^\dagger b^\dagger-ab)]$.
2. Znak w (13): $\sigma_E=\sigma_S+2\sinh 2s\,M$ czy $\sigma_E=\sigma_S-2\sinh 2s\,M$.
3. Znaki $M_{11}$, $M_{12}$, $M_{22}$ z osobna, a nie tylko łączny znak $\Delta$.
4. Definicje $A_{plus}$, $A_{minus}$, $B_{plus}$, $B_{minus}$: plus czy minus przed $(\alpha')^*$ i $(\beta')^*$.
5. Definicje $x,p$ i $\sigma_{ij}$ w (9): czy nie ma zamiany $x\leftrightarrow p$ albo znaku $p$.
6. Wszelkie zdanie lub wykres stwierdzające, że dla $d=(a+b)/\sqrt2$ ściśnięta jest $x$ czy $p$.
7. Dalsze równania korzystające z (13): wartości własne, niezmienniki, wnioski o splątaniu, czy są zgodne ze znakiem $+$ czy $-$.
8. Czy $s$ jest w artykule dopuszczone jako ujemne albo czy faza ściskania $\pi$ jest gdzieś jawnie wprowadzona.

## Werdykt dla D1: INCORRECT

Dla przepisanych równań (13) i (14) jako całości: (14) jest poprawna, (13) ma odwrócony znak całego przyrostu splątania. Ponieważ błąd odwraca kierunek ściśnięcia i na ogół zmienia ślad oraz wyznacznik $\sigma_E$, nie jest to tylko nieistotna konwencja. Zastrzeżenie: werdykt dotyczy zapisu podanego do porównania. Jeżeli w oryginalnym PDF znaki $M$ lub znak w (13) są przeciwne do przepisanych, werdykt dla PDF należy zmienić na CORRECT AS USED po weryfikacji z listy z sekcji 7.