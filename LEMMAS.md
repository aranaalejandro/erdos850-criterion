# Mapa de lemas — Erdős #850 (Matemático-D, cierre de sesión)

**Objetivo del paquete:** un resultado parcial nuevo y verificable sobre el lema auxiliar (9) del informe del 27-jul-2026, \(\operatorname{rad}(n(n+1)(n+2))\ge n\). **No** cierra #850 ni prueba (9) uniformemente.

Convenciones de estado: `propio` = demostrado en `research/results/850.md` en esta sesión; `citado-local` = ya demostrado en `work_analisis/reports/850.html`; `computacional` = certificado por script reproducible de esta sesión; `observación` = evidencia computacional sin prueba; `agujero` = no demostrado. Ninguna fila está revisada por el Adversario ni formalizada en Lean.

| id | lema / afirmación | tipo | prueba o fuente (local) | estado |
|---|---|---|---|---|
| D0 | Enunciado #850: existen \(x<y\) con \(\operatorname{rad}(x+i)=\operatorname{rad}(y+i)\), \(i=0,1,2\) | definición | `probs/850.html`; `dossiers/850.md`; `epd_attempts.json` (PARTIAL 27-jul-2026) | citado-local |
| D1 | \(R(n)=\operatorname{rad}(n(n+1)(n+2))\), \(N=n(n+1)(n+2)\), \(W=N/R\), \(Q=(n+1)(n+2)\); \(n+i=s_it_i^2\), \(g_i=\gcd(s_i,t_i)\), \(G=g_0g_1g_2\), \(T=t_0t_1t_2\), \(\delta=2\) si \(n\) par y \(1\) si impar | definición | `results/850.md` §2.1 | propio (definición) |
| L0 | Para un par putativo, \(R=\operatorname{lcm}(r_0,r_1,r_2)=\operatorname{rad}(y(y+1)(y+2))\), \(R\mid y-x\) y \(R<y\) | citado-local | informe §2, lema de divisibilidad (1) | citado-local |
| L1 | Cada \(y+i\) es no-libre-de-cuadrados; \(y-x=tR\) con \(t\ge1\) | citado-local | informe §2, consecuencias de (1) | citado-local |
| L2 | Si \(R(n)\ge n\) para todo \(n\le Y\), no hay solución con \(y\le Y\) | citado-local | informe §2, ec. (2) | citado-local |
| L3 | Escaneo exacto \(y\le10^9\): \(R(n)\ge3n\), igualdad en \(n=2\); sin recuento de igualdades | citado-local (computacional) | informe §3 | citado-local |
| L4 | \(R<y<1.4\cdot10^{12}\) excluido módulo Hercher, Thm. 1 | citado-local | informe §4; `prior_work/850.md` | citado-local (no reabierto) |
| L5 | Los \(t_i\) son coprimos dos a dos y \(\operatorname{rad}(T)=\prod_i\operatorname{rad}(t_i)\); **Lema 1 corregido:** \(\operatorname{rad}(n+i)=s_i\operatorname{rad}(t_i)/g_i\) y \((n+i)/\operatorname{rad}(n+i)=t_i^2g_i/\operatorname{rad}(t_i)\), con \(g_i=\gcd(s_i,t_i)\) | propio | prueba primo a primo por valoraciones; \(p^2\mid n+i,n+j\Rightarrow p^2\mid(j-i)\in\{1,2\}\); `results/850.md` §2.1 | propio |
| T1 | **Criterio exacto corregido:** \(W=\delta G T^2/\operatorname{rad}(T)\), \(G\mid\operatorname{rad}(T)\), y \(R(n)\ge n\iff (\operatorname{rad}(T)/G)(n+1)(n+2)\ge\delta T^2\) | propio | L5 + \(n=N/Q\); `results/850.md` Teorema 1 | propio |
| T1b | **Identidad falsa retirada:** \(W=\delta T^2/\operatorname{rad}(T)\) falla si algún \(g_i>1\) (\(n=6\): \(W=8\) vs \(4\); \(n=512\): \(4608\) vs \(768\)). También es falsa \(R=N\operatorname{rad}(T)/(\delta T^2)\) (\(n=6\): 84 vs 42). En \(n=80\) la vieja identidad coincide porque \(G=1\) | propio (contraejemplo) | `results/850.md` §2.2; regresión \(n=6,80,512\) en `850_criterion.py` | propio |
| T1c | \(A(n):=\operatorname{rad}(T)Q/(\delta T^2)=G\,R(n)/n\). La desigualdad simple \(A(n)\ge1\) es **condición necesaria** de \(R(n)\ge n\); el recíproco solo está probado cuando \(G=1\), y es **agujero** para \(G>1\) | propio + agujero | \(A=GR/n\) por T1; `results/850.md` §2.3 | parcial: necesario probado, recíproco abierto |
| L6 | Si \(m\) es libre de cuartas potencias, \(m/\operatorname{rad}(m)\le m^{2/3}\) y \(\operatorname{rad}(m)\ge m^{1/3}\) | propio | \(m=ab^2c^3\), \(m/\operatorname{rad}=bc^2\); `results/850.md` Lema A | propio |
| L7 | \(R(2u)=\operatorname{rad}(u)\operatorname{rad}(u+1)\operatorname{rad}(2u+1)\) | propio | \(\operatorname{rad}(2u)\operatorname{rad}(2u+2)=2\operatorname{rad}(u)\operatorname{rad}(u+1)\); `results/850.md` Lema B | propio |
| T2 | Si \(n,n+1,n+2\) son libres de cuartas potencias y \(n\) es impar o \(n\equiv2,4\pmod8\), entonces \(R(n)\ge n\) | propio | L6 + L7; casos (i)–(iii) en `results/850.md` Teorema 2 | propio; **no cubre \(n\equiv0,6\bmod8\)** |
| T3 | Densidades: \(\mathbb P(A)=\prod_p(1-3/p^4)=0.777373428768810\); clase probada \(=(11/16)\prod_{p\ \mathrm{impar}}(1-3/p^4)=0.657777516650525\) | propio (producto de Euler) + computacional | independencia por TCR; `850_criterion.py --density`; recuento 131557/155481 = 11/13 en A hasta \(2\cdot10^5\) | propio; cola \(<1.3\cdot10^{-19}\) |
| P3 | \(\#\{n\le X:R(n)<n\}\le9.101X^{2/3}+17.741X^{1/2}=O(X^{2/3})\); densidad cero | propio | si \(R<n\), \(W>Q\ge n^2\) y \(W=\delta GT^2/\operatorname{rad}(T)\le\delta T^2\Rightarrow T>n/\sqrt2\); en cada bloque diádico \(N\le n<2N\) algún \(t_i>N^{1/3}/2^{1/6}\) y se cuentan múltiplos de \(t_i^2\); `results/850.md` Prop. 3 (prueba corregida 22-dic-2026) | propio; corregida tras objeción cruzada |
| C1 | Todo \(y\) posible cumple: (i) densidad cero y \(O(Y^{2/3})\) hasta \(Y\); (ii) \(y\equiv0,6\bmod8\) o alguna \(p^4\mid y+i\); (iii) algún \(t_i^2\mid y+i\) con \(t_i^2>y^{2/3}/2^{1/3}\); (iv) la desigualdad contraria del criterio exacto T1, \((\operatorname{rad}(T)/G)(y+1)(y+2)<\delta T^2\) | propio | L0 + T2 + P3 | propio (condiciones necesarias, no suficientes) |
| K1 | Escaneo exacto nuevo hasta \(10^{10}\): \(R(n)\ge n\) en todo el rango; \(R=3n\) solo \(n=2\); \(R<4n\) solo \(n=2,8\); \(R<5n\) solo \(n=2,8,48\); \(\min_{n\ge3}R/n=15/4\) en \(n=8\) | computacional | `checks/850_scan.py` (C incrustado, SHA-256 `1ad6b4…588aac`), `logs/850_scan.out`; 8 hilos | computacional; `RESULT OK`, exit 0 |
| K2 | En \(1\le n\le10^{10}\): clase A \(7\,773\,734\,281\) (0.7773734281), exactamente una \(p^4\) \(2\,143\,202\,480\) (0.2143202480), \(\ge2\) \(83\,063\,239\) (0.0083063239); \(0\) fallos de \(R\ge n\) en A y A∪B | computacional | misma corrida K1 | computacional; A∪B = 9 916 936 761 (0.9916936761) |
| K3 | Criterio exacto T1 verificado en los \(10^{10}\) valores: 0 discrepancias y 0 no-divisibilidades; auditoría por división por prueba: 9540 bloques, 0 fallos | computacional | `850_scan.py`; `logs/850_scan.out` | computacional |
| K4 | La desigualdad simple \(A(n)\ge1\) no falla en \(10^{10}\) valores, pero al cumplirse también \(R(n)\ge n\) en todo el rango el dato **no discrimina** entre ambas: no prueba el recíproco de T1c | computacional | salida `simple inequality … failures: 0`; `850_scan.py` | computacional (no concluyente) |
| S1 | `--self-test` de `850_criterion.py`: violación plantada \(\operatorname{rad}(997)\mapsto1\) da exit 10; control restaurado exit 0; regresión \(n=6,80,512\) OK | computacional | salida real en `results/850.md` §5.3 | computacional; comprobado |
| S2 | `--self-test` de `850_scan.py`: build `PLANT_VIOLATION` (corrupción en \(n=1000\)) exit 10 con `count R<n=1`; control exit 0; cruce con Python en \(n\le2\cdot10^4\) | computacional | salida real en `results/850.md` §5.3 | computacional; comprobado |
| H1 | \(R(n)\ge n\) en clase A para \(n\equiv0,6\pmod8\) | **agujero declarado** | el bound \(m/\operatorname{rad}(m)\le m^{2/3}\) pierde un factor \(2^{1/3}\) o más; sin prueba | agujero; solo verificado hasta \(10^{10}\) |
| H2 | Lema uniforme (9) para todo \(n\) | **agujero declarado** | no probado; el informe ya lo marcaba abierto | agujero |
| H3 | Clase B (a lo sumo una \(p^4\)) satisface \(R\ge n\) | **observación** | 0 fallos hasta \(10^{10}\); no hay prueba | observación, no teorema |
| H4 | Novedad frente a literatura pública; revisión ciega; Lean | **no verificado** | sin red ni revisión cruzada en esta sesión; solo novedad interna frente al informe local | no verificado |
| H5 | Estructura fina de la clase C (\(\ge2\) cuartas potencias) y exclusión de familias concretas de \(y\) | **no abordado** | el escaneo cuenta C pero no clasifica sus patrones | no abordado |
| H6 | Recíproco de la desigualdad simple: \(A(n)\ge1\Rightarrow R(n)\ge n\) cuando \(G>1\) | **agujero declarado** | \(A=GR/n\), así que equivale a \(R/n\ge1/G\); no probado; el escaneo no lo discrimina porque \(R\ge n\) en todo el rango | agujero; degradado a conjetura computacional |

## Ruta viable / estado de rutas

- **Ruta T1 (criterio exacto):** cerrada; depende de L5 y de la factorización de \(N\). Es la formulación que debe citarse, no la identidad antigua.
- **Ruta T2 (clase A con residuos):** cerrada para \(n\) impar y \(n\equiv2,4\bmod8\). Dependencias: L5, L6, L7. Es la parte que puede ir a Lean con poco trabajo (aritmética entera y casos de paridad).
- **Ruta H1 (\(n\equiv0,6\bmod8\)):** abierta. La identidad L7 reduce el problema a \(\operatorname{rad}(u)\operatorname{rad}(u+1)\operatorname{rad}(2u+1)\ge2u\); el bound término a término pierde \(2^{1/3}\) (caso \(n\equiv0\)) o \(2^{4/3}\) (caso \(n\equiv6\)). Se necesitaría explotar la estructura conjunta de \(u,u+1,2u+1\), no solo sus radicales individuales.
- **Ruta P3/C1:** cerrada como teorema; da restricciones necesarias pero no excluye ningún \(y\) concreto.
- **Ruta computacional:** K1–K4 cerrada hasta \(10^{10}\). Para ampliar, el C tarda ~25 min a \(10^{11}\) con el mismo bloque (extrapolación lineal); no ejecutado.

## Riesgos de auditoría

1. K1–K4 son certificados por programa; el C usa `uint64` para radicales (corregido de un `uint32` que truncaba en \(2^{32}\)) y `__uint128_t` para todos los productos comparados. Cualquier auditor debe ejecutar `--self-test` y la corrida completa; el checksum permite comparar.
2. T2 y P3 son elementales, pero la densidad T3 usa independencia por TCR y productos de Euler truncados; la cola está acotada por \(1/B^3\).
3. H1 y H6 son los puntos débiles matemáticos: el Teorema 2 no es la clase A completa y el recíproco de la desigualdad simple no está probado. No debe citarse «criterio simple exacto» ni «clase A probada».
4. H3 (clase B) es solo observación; no usar como lema.
5. La palabra «nuevo» significa únicamente no contenido en `reports/850.html`; no se hizo búsqueda externa nueva.
