# Erdős #850 — Matemático-D: criterio exacto, clase 4th-power-free y escaneo hasta 10¹⁰

## Resultado en una frase

**Se prueba un criterio exacto corregido para la conjetura auxiliar del informe** —
\(R(n):=\operatorname{rad}(n(n+1)(n+2))\ge n \iff (\operatorname{rad}(T)/G)(n+1)(n+2)\ge\delta T^2\), con \(G=\prod_i\gcd(s_i,t_i)\) — y, con él, **\(R(n)\ge n\) para toda \(n\) en una clase densa y explícita**: si \(n,n+1,n+2\) son libres de cuartas potencias y \(n\) es impar o \(n\equiv2,4\pmod 8\) (densidad natural \(0.65777751665\ldots\)). Además se prueba que las excepciones tienen densidad \(0\) y son \(O(X^{2/3})\) hasta \(X\), y se verifica exactamente \(R(n)\ge n\) para todo \(n\le10^{10}\) (diez veces el frente anterior de \(10^9\)), con la lista completa de los pocos \(n\) de razón pequeña. La forma «simple» \(\operatorname{rad}(T)(n+1)(n+2)\ge\delta T^2\), usada en el borrador anterior, es solo una **condición necesaria** (su recíproco no está probado cuando \(G>1\)); queda degradada a conjetura computacional. **No se prueba la conjetura auxiliar uniforme ni se resuelve #850.**

## 1. Enunciado exacto, estado anterior y frontera (statement-check)

- **(a), enunciado oficial en caché** `probs/850.html` / `candidates.json`, citado en `dossiers/850.md`: «Can there exist two distinct integers \(x\) and \(y\) such that \(x,y\) have the same prime factors, \(x+1,y+1\) have the same prime factors, and \(x+2,y+2\) have the same prime factors?» Equivalente a \(\operatorname{rad}(x+i)=\operatorname{rad}(y+i)\) para \(i=0,1,2\). Base `verifiable`, actualizada 26-oct-2026; `epd_attempts.json` registra un único intento, `PARTIAL`, 27-jul-2026.
- **(a), informe local** `work_analisis/reports/850.html` (27-jul-2026), §2: para un par putativo \(1\le x<y\), con \(d=y-x\) y \(R=\operatorname{rad}(y(y+1)(y+2))\), se tiene \(R\mid d\) y por tanto \(R<y\); de ahí el criterio (2) del informe: si \(R(n)\ge n\) para todo \(n\le Y\), no hay solución con \(y\le Y\). El informe añade que \(y,y+1,y+2\) son todos no-libres-de-cuadrados y \(y-x=tR\).
- **(a), informe local** §3: escaneo exacto hasta \(y\le10^9\) con \(R(n)\ge3n\) en todo el rango (igualdad en \(n=2\)); no contó todas las igualdades.
- **(a), informe local** §5, ec. (9): «An exact sufficient lemma would be \(\operatorname{rad}(n(n+1)(n+2))\ge n\) for every positive \(n\)… Lemma (9) is structurally plausible from the computation but is unproved here and must not be treated as a theorem». Es éste el hueco que se ataca aquí.
- **(b), citas del informe / `prior_work/850.md`, no reabiertas en esta sesión:** Erdős 1963 (problema 60), Makowski 1968 (par de dos términos \(75,1215\)), Balasubramanian–Shorey–Waldschmidt 1989, Shorey–Tijdeman arXiv:1612.05438 Thm. 9.1 (bajo \(abc\) explícita de Baker), Lebowitz-Lockard arXiv:2507.09899 (14-jul-2025, problema de longitud tres sigue abierto), Hercher JIS 28 (2025) art. 25.8.5 / arXiv:2506.01099 (Thm. 1: clasificación de pares Benelux de primera especie \(<1.4\cdot10^{12}\)). **Nada de eso es contribución nuestra**; el informe ya excluía \(y<1.4\cdot10^{12}\) condicionado a Hercher, y aquí no se reclama esa cota.
- **(c), no verificado:** no se hizo búsqueda externa nueva en esta sesión; la posible novedad frente a literatura pública es solo **interna frente al informe local y la caché**.

**Este paquete no implica el enunciado oficial diretamente**: da condiciones necesarias nuevas para un hipotético par de tres términos y extiende el frente computacional, pero el problema sigue abierto.

## 2. Criterio exacto corregido (Teorema 1)

### 2.1 Definiciones corregidas: el factor \(g_i\)

Para \(n\ge1\), escriba \(n+i=s_i t_i^2\) con \(s_i\) libre de cuadrados y
\(t_i=\prod_p p^{\lfloor v_p(n+i)/2\rfloor}\) (\(i=0,1,2\)). **No** es cierto que \(s_i\) y \(t_i\) sean coprimos: comparten exactamente los primos cuya valoración en \(n+i\) es impar y \(\ge3\). Defina

\[
g_i:=\gcd(s_i,t_i)=\prod_{v_p(n+i)\ {\rm impar},\ \ge3}p,\qquad
G:=g_0g_1g_2,
\]
\[
T:=t_0t_1t_2,\qquad \operatorname{rad}(T)=\operatorname{rad}(t_0)\operatorname{rad}(t_1)\operatorname{rad}(t_2),
\qquad \delta:=\begin{cases}2,& n\text{ par},\\1,&n\text{ impar},\end{cases}
\]
\[
N:=n(n+1)(n+2),\qquad R(n):=\operatorname{rad}(N),\qquad W(n):=N/R(n),\qquad Q:=(n+1)(n+2).
\]

Los \(t_i\) **sí** son coprimos dos a dos: si \(p\mid t_i,t_j\) con \(i\ne j\), entonces \(p^2\mid n+i\) y \(p^2\mid n+j\), luego \(p^2\mid j-i\in\{1,2\}\), imposible. Por tanto \(\operatorname{rad}(T)=\prod_i\operatorname{rad}(t_i)\).

**Lema 1 (propio, prueba primo a primo).** Para cada \(i\),
\[
\operatorname{rad}(n+i)=\frac{s_i\operatorname{rad}(t_i)}{g_i},\qquad
\frac{n+i}{\operatorname{rad}(n+i)}=\frac{t_i^2g_i}{\operatorname{rad}(t_i)}.
\tag{1}
\]
*Prueba.* Fije \(p\) con \(a=v_p(n+i)\). En \(s_i\) aparece si \(a\) es impar; en \(t_i\) aparece con exponente \(\lfloor a/2\rfloor\); en \(g_i\) aparece si \(a\) es impar y \(\ge3\). El exponente de \(p\) en \(s_i\operatorname{rad}(t_i)/g_i\) es \([a\ {\rm impar}]+[a\ge2]-[a\ {\rm impar},\ge3]=[a\ge1]\), que es el de \(\operatorname{rad}(n+i)\). El exponente en \(t_i^2g_i/\operatorname{rad}(t_i)\) es \(2\lfloor a/2\rfloor+[a\ {\rm impar},\ge3]-[a\ge2]\), que vale \(0\) si \(a=1\) y \(a-1\) si \(a\ge2\). \(\square\)

### 2.2 Teorema 1: identidad y criterio exactos

**Teorema 1 (propio, elemental; corregido).** Para todo \(n\ge1\), \(G\mid\operatorname{rad}(T)\) y

\[
W(n)=\delta\,\frac{G\,T^2}{\operatorname{rad}(T)},\qquad
\boxed{\ R(n)\ge n\iff \frac{\operatorname{rad}(T)}{G}\,(n+1)(n+2)\ \ge\ \delta\,T^2.\ }
\tag{2}
\]

*Prueba.* Si \(n\) es impar, \(n,n+1,n+2\) son coprimos dos a dos; si \(n\) es par, el único factor común es \(2\), que divide a \(n\) y \(n+2\), con \(\gcd(n,n+2)=2\). En ambos casos
\(R(n)=\operatorname{rad}(n)\operatorname{rad}(n+1)\operatorname{rad}(n+2)/\delta\). Usando (1),
\[
W(n)=\frac{N}{R(n)}=\delta\prod_{i=0}^2\frac{t_i^2g_i}{\operatorname{rad}(t_i)}
=\delta\frac{G\,T^2}{\operatorname{rad}(T)}.
\]
Cada \(g_i\mid\operatorname{rad}(t_i)\) y los \(\operatorname{rad}(t_i)\) son coprimos, luego \(G\mid\operatorname{rad}(T)\). Como \(n=N/Q\), se tiene \(R(n)\ge n\iff W(n)\le Q\), que junto con la identidad anterior y \(G\mid\operatorname{rad}(T)\) da (2). \(\square\)

**Forma canónica en términos de \(N\) únicamente.** Defina \(T_*:=\prod_p p^{\lfloor E_p/2\rfloor}\) y \(G_N:=\prod_{E_p\ {\rm impar},\ge3}p\), donde \(E_p=v_p(N)\). Entonces
\[
W(n)=\frac{T_*^2G_N}{\operatorname{rad}(T_*)}.
\]
Se verifica \(T_*=\varepsilon T\), con \(\varepsilon=2\) si y solo si \(n\) es par y \(v_2(n),v_2(n+2)\) son ambos impares (si no \(\varepsilon=1\)); \(\operatorname{rad}(T_*)=\operatorname{rad}(T)\) y \(\delta G=\varepsilon^2G_N\). Las dos formas son equivalentes; la (2) es la que usan los scripts.

**Retirada explícita de la identidad falsa.** La versión anterior de este documento afirmaba
\(W=\delta T^2/\operatorname{rad}(T)\) y \(\operatorname{rad}(n+i)=s_i\operatorname{rad}(t_i)\). Ambas son falsas cuando algún \(g_i>1\):

| \(n\) | \((t_0,t_1,t_2)\) | \((g_0,g_1,g_2)\) | \(G\) | \(W=N/R\) | \(\delta T^2/\operatorname{rad}(T)\) | \(R\ge n\) | criterio exacto (2) |
|---:|---|---|---:|---:|---:|---|---|
| 6 | (1,1,2) | (1,1,2) | 2 | 8 | 4 | sí | sí |
| 80 | (4,9,1) | (1,1,1) | 1 | 432 | 432 | sí | sí |
| 512 | (16,3,1) | (2,3,1) | 6 | 4608 | 768 | sí | sí |

En \(n=6\): \(6=6\cdot1^2,\ 7=7\cdot1^2,\ 8=2\cdot2^2\), luego \(T=2\), \(\operatorname{rad}(T)=2\), \(\delta=2\), \(W=336/42=8\) pero \(\delta T^2/\operatorname{rad}(T)=4\). En \(n=80\) la vieja identidad **coincide numéricamente** porque \(G=1\); el fallo estaba en la prueba, no en el valor. El tamiz propio cuenta \(66\,956\) valores de \(n<2\cdot10^5\) con \(G>1\) (donde la vieja identidad falla), fracción \(0.33478\), y el script incluye un test de regresión exacto para \(n=6,80,512\).

### 2.3 La desigualdad simple queda degradada

Defina \(A(n):=\operatorname{rad}(T)Q/(\delta T^2)\). Por (2), \(A(n)=G\,R(n)/n\) y
\[
R(n)\ge n\iff A(n)\ge G.
\]
Como \(G\ge1\), la desigualdad **simple** \(A(n)\ge1\), equivalente a \(\operatorname{rad}(T)Q\ge\delta T^2\), es una **condición necesaria** de \(R(n)\ge n\) (su fallo demuestra \(R(n)<n\)), pero **no se ha probado su recíproco** cuando \(G>1\). Solo cuando \(G=1\) ambas son equivalentes. En el tamiz hasta \(2\cdot10^5\), \(A(n)\ge3\) siempre (mínimo en \(n=2\)) y la desigualdad simple no falla, pero eso no demuestra nada sobre el recíproco: en todo ese rango tampoco existe ningún \(n\) con \(R(n)<n\). Por honestidad, el criterio simple queda como **condición necesaria / conjetura computacional**, no como criterio exacto; el criterio exacto es (2).

## 3. La clase libre de cuartas potencias (Teorema 2)

### 3.1 Lema de radical para exponentes \(\le3\)

**Lema A (propio, elemental).** Si \(m\) es libre de cuartas potencias (\(v_p(m)\le3\) para todo \(p\)), escriba \(m=a b^2 c^3\) con \(a,b,c\) libres de cuadrados y coprimos dos a dos. Entonces \(\operatorname{rad}(m)=abc\) y

\[
\frac{m}{\operatorname{rad}(m)}=bc^2\le m^{2/3},\qquad \operatorname{rad}(m)\ge m^{1/3}.
\tag{3}
\]

*Prueba.* \((bc^2)^3=b^3c^6\le a^2b^4c^6=m^2\) porque \(a^2b\ge1\); y \((abc)^3=a^3b^3c^3\ge ab^2c^3=m\) porque \(a^2b^2\ge1\). \(\square\)

### 3.2 Identidad par

**Lema B (propio, elemental).** Para \(u\ge1\),

\[
R(2u)=\operatorname{rad}(u)\operatorname{rad}(u+1)\operatorname{rad}(2u+1).
\tag{4}
\]

*Prueba.* \(\operatorname{rad}(2u)\operatorname{rad}(2u+2)=2\operatorname{rad}(u)\operatorname{rad}(u+1)\): si \(u\) es impar, \(\operatorname{rad}(2u)=2\operatorname{rad}(u)\) y \(u+1\) es par, luego \(\operatorname{rad}(2u+2)=\operatorname{rad}(u+1)\); si \(u\) es par, \(\operatorname{rad}(2u)=\operatorname{rad}(u)\) y \(u+1\) es impar, luego \(\operatorname{rad}(2u+2)=2\operatorname{rad}(u+1)\). Dividiendo por \(\delta=2\) y multiplicando por \(\operatorname{rad}(2u+1)\) (coprimo a los otros dos) da (4). \(\square\)

### 3.3 Teorema 2

Sea **clase A** el conjunto de \(n\ge1\) tales que ningún \(n,n+1,n+2\) es divisible por \(p^4\) para ningún primo \(p\).

**Teorema 2 (propio; probado en las seis clases de residuos).** Si \(n\in A\) y \(n\) es impar o \(n\equiv2,4\pmod8\), entonces \(R(n)\ge n\).

*Prueba.*

*(i) \(n\) impar.* Aquí \(\delta=1\), \(W=\prod_i (n+i)/\operatorname{rad}(n+i)\le [n(n+1)(n+2)]^{2/3}\) por (3). Como \(N=n(n+1)(n+2)\) y \((n+1)(n+2)\ge n^2\),
\[
N^2=n^2(n+1)^2(n+2)^2\le (n+1)^3(n+2)^3,
\]
luego \(N^{2/3}\le(n+1)(n+2)\); por tanto \(W\le(n+1)(n+2)\) y \(R\ge n\).

*(ii) \(n=2u\), \(u\equiv1\pmod4\) (equivalente a \(n\equiv2\bmod8\)).* Escriba \(u+1=2z\) con \(z\) impar. Por (3), \(\operatorname{rad}(u)^3\ge u\), \(\operatorname{rad}(u+1)^3=8\operatorname{rad}(z)^3\ge8z=4(u+1)\) y \(\operatorname{rad}(2u+1)^3\ge2u+1\). Con (4),
\[
R(n)^3\ge4u(u+1)(2u+1)\ge8u^3=(2u)^3=n^3,
\]
porque \((u+1)(2u+1)=2u^2+3u+1\ge2u^2\). Luego \(R(n)\ge n\).

*(iii) \(n=2u\), \(u\equiv2\pmod4\) (equivalente a \(n\equiv4\bmod8\)).* Escriba \(u=2w\) con \(w\) impar. Entonces \(\operatorname{rad}(u)^3=8\operatorname{rad}(w)^3\ge8w=4u\), y de nuevo \(\operatorname{rad}(u+1)^3\ge u+1\), \(\operatorname{rad}(2u+1)^3\ge2u+1\). El mismo cálculo da \(R^3\ge4u(u+1)(2u+1)\ge8u^3=n^3\). \(\square\)

**Densidad.** Los eventos \(A_p=\{p^4\mid n+i \text{ para algún }i\in\{0,1,2\}\}\) tienen densidad \(3/p^4\) para todo \(p\) (para \(p=2\): \(n\equiv0,14,15\bmod16\)) y son independientes entre primos por el teorema chino del resto. Por tanto la densidad de A es

\[
\mathbb P(A)=\prod_p\left(1-\frac3{p^4}\right)=0.777373428768810\ldots
\]

Dentro de las clases de residuo probadas, la condición 2-ádica es automática salvo en \(n\equiv7\bmod8\), donde excluye la mitad de la clase; los primos impares permanecen independientes y uniformes. Así la densidad de la clase probada por el Teorema 2 es

\[
\frac{11}{16}\prod_{p\ \mathrm{impar}}\left(1-\frac3{p^4}\right)
=\frac{11}{13}\,\mathbb P(A)=0.657777516650\ldots
\]

El script `850_criterion.py --density` reproduce ambos números con cota de cola \(1/B^3\) (\(B=2\cdot10^6\), cola \(<1.3\cdot10^{-19}\)). La comprobación empírica a \(n\le2\cdot10^5\): A tiene 155 481 elementos (0.777405) y 131 557 de ellos (0.657785) están en las clases probadas, en acuerdo con \(11/13=0.846154\).

**Hueco declarado.** El Teorema 2 **no** cubre \(n\equiv0,6\pmod8\), que son justamente las dos clases donde una potencia de 2 alta está repartida entre \(n\) y \(n+2\). El intento de aplicar (3) a los tres factores falla allí por un factor \(2^{1/3}\) o peor; no se presenta prueba para esas clases. El cálculo de la sección 5 verifica que tampoco fallan hasta \(10^{10}\), pero eso es evidencia finita, no teorema.

## 4. Las excepciones son escasas (Proposición 3)

**Proposición 3 (propia, elemental).** Sea \(E(X)=\{1\le n\le X: R(n)<n\}\). Entonces

\[
\#E(X)\le 9.101\,X^{2/3}+17.741\,X^{1/2}=O(X^{2/3}),
\]

en particular las excepciones a la conjetura auxiliar tienen densidad natural \(0\).

*Prueba (corregida el 22-dic-2026 tras la revisión cruzada; la versión anterior omitía el intervalo \(n^{1/3}/2^{1/6}<t_i\le X^{1/3}/2^{1/6}\)).* Si \(R(n)<n\), entonces \(W(n)=N/R(n)>Q\ge n^2\). Por (2), \(W=\delta G T^2/\operatorname{rad}(T)\le\delta T^2\) porque \(G\mid\operatorname{rad}(T)\); luego \(\delta T^2>n^2\) y, como \(\delta\le2\), \(T>n/\sqrt2\).

Descompóngase \([1,X]\) en bloques diádicos \(N\le n\le\min(2N-1,X)\), \(N=1,2,4,\dots\). En un bloque, \(T>n/\sqrt2\ge N/\sqrt2\), luego algún \(t_i>T^{1/3}>N^{1/3}/2^{1/6}=:L\). Fijados \(i\in\{0,1,2\}\) y un entero \(t>L\), la condición \(t^2\mid n+i\) con \(N\le n\le2N-1\) da a lo sumo \(N/t^2+1\) valores de \(n\) (los múltiplos de \(t^2\) en un intervalo de longitud \(N-1\)). Además \(t^2\le n+i\le2N+1\), así que \(t\le\sqrt{2N+1}\). Sumando sobre \(t\):

\[
\sum_{L<t\le\sqrt{2N+1}}\left(\frac{N}{t^2}+1\right)
\le \frac{N}{L}+\sqrt{2N+1}
=2^{1/6}N^{2/3}+\sqrt{2N+1}.
\]

Multiplicando por \(3\) (los tres índices \(i\)) y sumando sobre los bloques:

\[
\#E(X)\le 3\sum_{N} \left(2^{1/6}N^{2/3}+\sqrt{2N+1}\right)
\le 3\left(\frac{2^{1/6}}{1-2^{-2/3}}X^{2/3}
+\frac{\sqrt6}{\sqrt2-1}X^{1/2}\right),
\]

usando \(2^{2/3}-1=2^{2/3}(1-2^{-2/3})\) para la primera suma geométrica y \(\sqrt{2N+1}\le\sqrt3\,2^{k/2}\) para la segunda. Los coeficientes valen \(9.1000\ldots\) y \(17.7407\ldots\). \(\square\)

### Consecuencias nuevas para #850

Por el lema de divisibilidad del informe, todo par de tres términos con miembro mayor \(y\) satisface \(R(y)<y\), luego:

1. **(a) Densidad cero:** el conjunto de \(y\) posibles tiene densidad natural \(0\) y \(O(Y^{2/3})\) elementos hasta \(Y\). El informe solo tenía la condición puntual \(R<y\); la cuantificación es nueva aquí.
2. **(a) Potencia alta forzada:** el Teorema 2 implica que un \(y\) posible debe caer en \(y\equiv0,6\bmod8\) **o** tener alguna \(p^4\mid y+i\) (clase A fallida). Más aún, por la Proposición 3 algún \(i\) cumple \(t_i^2\mid y+i\) con \(t_i^2>(y/2)^{2/3}\), es decir, \(y+i\) tiene un divisor cuadrado \(>y^{2/3}/2^{1/3}\).
3. **(a) Criterio exacto:** el par debe satisfacer la desigualdad contraria del criterio exacto (2), es decir \((\operatorname{rad}(T)/G)(y+1)(y+2)<\delta T^2\); esto es una condición necesaria computable en \(O(\log y)\) desde los exponentes de \(y(y+1)(y+2)\), no una conjetura.

Ninguno de estos tres puntos cierra el salto uniforme: el informe ya señalaba que \(abc\) ordinaria solo da finitud y la \(abc\) explícita de Baker (Shorey–Tijdeman) da contradicción; aquí no se usa ninguna de ellas como prueba.

## 5. Verificación computacional nueva

### 5.1 Scripts

- `research/checks/850_criterion.py` — Python puro. Criba exacta de \(\operatorname{rad}\), descomposición \(n+i=s_it_i^2\), cálculo de \(g_i=\gcd(s_i,t_i)\) y \(G\), verificación del Lema 1 y del criterio exacto corregido (2), de la identidad par (4), de \(m/\operatorname{rad}(m)\le m^{2/3}\) y \(W\le N^{2/3}\) en la clase A, conteo de clases A/B/C y de la lista de razón pequeña, y productos de Euler para las densidades. Incluye **test de regresión** para \(n=6,80,512\) (valores esperados codificados) y `--self-test`.
- `research/checks/850_scan.py` — envuelve un programa C (fuente incrustada, SHA-256 `1ad6b4554b06a580350242efe6edcf03472df7cc41984ac1102fec4024588aac`) compilado en tiempo de ejecución con `clang`/`gcc`. Criba segmentada de radicales en `uint64`, productos comparados en `__uint128_t`, ocho hilos; audita cada bloque con división por prueba, comprueba el criterio exacto (2) en cada \(n\), cuenta las clases y cuenta por separado los fallos de la desigualdad simple. Tiene `--self-test`.

### 5.2 Ejecución completa (salida real, `research/logs/850_scan.out`)

```
$ python3 research/checks/850_scan.py --limit 10000000000 --block 4194304 --threads 8
sha256(C_SOURCE)=1ad6b4554b06a580350242efe6edcf03472df7cc41984ac1102fec4024588aac
LIMIT=10000000000 BLOCK=4194304 THREADS=8
count R<n (VIOLATIONS): 0
count R<2n: 0
count R<3n: 0
count R<4n: 2
count R<5n: 3
count R<6n: 3
count R=3n: 1
count 4R=15n: 1
list R<5n: 2 8 48
min R/n for n>=3: 3.750000000 at n=8
count rad(n)rad(n+1)<n: 1409
class A (all n+i 4th-power-free; Theorem 2): count=7773734281 fail=0 minR/n(n>=3)=3.750000000 at n=8
class B (<=1 prime p^4|some n+i; observation): count=2143202480 fail=0 minR/n(n>=3)=4.375000000 at n=48
simple inequality radT*Q>=delta*T^2 failures (necessary only): 0
exact Theorem-1 criterion mismatches/nondiv: 0
trial-division audit: 9540 checks, 0 failures
checksum=04c89bb6d7e888d4 blocks=2385
RESULT OK
```

Tiempo medido: **4 min 38.85 s** de reloj, 1476.23 s de usuario (Apple M1, 8 hilos), checksum `04c89bb6d7e888d4` sobre 2385 bloques. La etiqueta «class B» de la salida cuenta **exactamente una** cuarta potencia prima; la clase B del texto es A∪B, con \(7\,773\,734\,281+2\,143\,202\,480=9\,916\,936\,761\) elementos (densidad empírica \(0.9916936761\), predicha \(0.9916936667\)).

**Lectura honesta de las dos últimas líneas de criterio:** el criterio exacto corregido (2) no tuvo ni una discrepancia; la desigualdad simple tampoco falló, pero como \(R(n)\ge n\) en todos los \(10^{10}\) valores ese hecho **no prueba** que la simple implique \(R(n)\ge n\) cuando \(G>1\) (§2.3, agujero H6).

**Hechos nuevos frente al informe:** frente es de \(10^9\) a \(10^{10}\); se afirma ahora que \(R=3n\) solo en \(n=2\) y que \(R<4n\) solo en \(n=2,8\), \(R<5n\) solo en \(n=2,8,48\) (el informe no contó igualdades); se verifica el criterio exacto (2) en los \(10^{10}\) valores; y se certifican las densidades empíricas de A y A∪B.

### 5.3 Controles y self-tests (salidas reales)

```
$ python3 research/checks/850_criterion.py --self-test
child[planted violation rad(997): 997 -> 1] exit=10: VIOLATION: Lemma 1 rad(m)=s_i rad(t_i)/g_i fails at m=997
child[restored control] exit=0: CONTROL_OK
regression n=6,80,512: OK
SELFTEST_OK: planted violation -> exit 10, restored control -> exit 0, regression OK

$ python3 research/checks/850_criterion.py --limit 200000 --density
density class A = 0.777373428768810
density class B = 0.991693666735213 (exactly one A_p: 0.214320237966403)
density class C = 0.008306333264787 (Euler-product tail bound 1.3e-19)
density Theorem-2 residues (n odd or n=2,4 mod 8) AND 4th-power-free = 0.657777516650525
limit=200000
class A (every n+i 4th-power-free): 155481 (0.777405); of these Theorem-2 residues: 131557
class B (exactly one p^4 | some n+i): 42861 (0.214305)
class C (>=2 primes p^4 | some n+i): 1658 (0.008290)
small-ratio list {n: R(n) < 5n} = [2, 8, 48]
min R(n)/n for n >= 3 = 3.75 at n=8
G>1 for 66956 of 200000 n; max G = 399 at n=6858
min A(n)=radT*Q/(delta*T^2) = 3.000000000 at n=2
simple inequality A(n)>=1 failures: 0 (necessary condition only; G>1: A>=G is the exact one)
RESULT OK: all invariants hold for 1 <= n <= 200000

$ python3 research/checks/850_scan.py --self-test
sha256(C_SOURCE)=1ad6b4554b06a580350242efe6edcf03472df7cc41984ac1102fec4024588aac
control: exit=0
planted violation: exit=10
SELFTEST_OK: control -> 0, planted violation -> 10, Python cross-check OK

(Las salidas completas están en `research/logs/850_criterion_selftest.out`,
`research/logs/850_criterion.out` y `research/logs/850_scan_selftest.out`; la
violación plantada del C corrompe \(R(1000)\) y el subproceso hijo sale con
código 10 con `count R<n (VIOLATIONS): 1` y una discrepancia del criterio exacto.)

**Nota de auditoría:** en una corrida interna intermedia se aplicó mal el factor 2-ádico (se excluía media clase \(n\equiv2\bmod8\) en vez de media clase \(n\equiv7\bmod8\)), dando 0.597979560591387. El fichero entregado ya usa el factor correcto \(11/16\); el valor \(0.657777516650525\) coincide con el recuento 131557/155481 ≈ \(11/13\) dentro de la clase A hasta \(2\cdot10^5\).

## 6. Frontera de novedad y límites

**No es nuevo:** enunciado, lema \(R\mid d\), \(R<y\), no-cuadrado-libre de los tres términos, brecha \(y-x=tR\), escaneo hasta \(10^9\), conjetura (9), cota \(1.4\cdot10^{12}\) vía Hercher, y toda la literatura de la §1.

**Nuevo respecto del informe local (y solo podemos afirmar novedad interna; sin búsqueda externa nueva):**
1. el criterio exacto corregido (2), el Lema 1 y la identidad par (4), con retirada documentada de la identidad falsa \(W=\delta T^2/\operatorname{rad}(T)\);
2. el Teorema 2 en la clase A intersectada con \(n\) impar o \(n\equiv2,4\bmod8\), con densidad \(0.65777751665\);
3. la Proposición 3 (excepciones \(O(X^{2/3})\), densidad cero) y las tres consecuencias para #850;
4. la extensión del certificado exacto a \(10^{10}\), con conteos de igualdad y de las clases A/A∪B.

**Agujeros declarados:** (i) \(R(n)\ge n\) queda sin probar para \(n\equiv0,6\bmod8\), incluso dentro de la clase A; (ii) la conjetura auxiliar uniforme (9) sigue abierta; (iii) la clase B (una sola cuarta potencia) es solo observación computacional; (iv) sin revisión ciega ni formalización Lean; (v) novedad externa no verificada; (vi) el recíproco de la desigualdad simple \(A(n)\ge1\Rightarrow R(n)\ge n\) no está probado cuando \(G>1\), y queda como conjetura computacional.

**No se envía ni se publica nada.**

## 7. Comandos de reproducción

```sh
cd /Users/alejandro/Documents/ChatGPT/Matematicas/work/mathmining/research/checks
python3 850_criterion.py --self-test
python3 850_criterion.py --limit 200000 --density
python3 850_scan.py --self-test
python3 850_scan.py --limit 10000000000 --block 4194304 --threads 8
```

El último comando tarda ~4 min y no usa red ni dependencias externas (solo `clang` o `gcc`). Para una corrida rápida: `python3 850_scan.py --limit 2000000 --block 1000000 --threads 4`.

RESULTADO: PARTIAL

OBJETIVO: resultado parcial nuevo y verificable para Erdős #850 posterior al informe del 27-jul-2026.
RESULTADO: PARTIAL — criterio exacto corregido probado; identidad falsa antigua retirada; \(R(n)\ge n\) probado en clase de densidad 0.6577775; excepciones \(O(X^{2/3})\); verificación exacta hasta \(10^{10}\); conjetura uniforme y problema abiertos.
EVIDENCIA: research/results/850.md; research/maps/850_lemas.md; research/checks/850_criterion.py; research/checks/850_scan.py; research/logs/850_scan.out; research/logs/850_criterion.out; research/logs/850_criterion_selftest.out; research/logs/850_scan_selftest.out.
BLOQUEO: sin prueba para \(n\equiv0,6\bmod8\) ni para la conjetura auxiliar uniforme; recíproco de la desigualdad simple abierto cuando \(G>1\); novedad externa no verificada; sin Lean ni revisión ciega.
SIGUIENTE: atacar las dos clases de residuo restantes y el recíproco de la desigualdad simple; llevar el criterio corregido al Ingeniero Lean y al Adversario.
