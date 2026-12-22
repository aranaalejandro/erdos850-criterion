# Revisión adversaria — Erdős #850 (criterio exacto corregido, clase 4th-power-free, escaneo ≤10¹⁰)

- Fecha: 2026-12-22 · Revisor: asiento Adversario (Claude Mythos 5.2)
- Paquete revisado (versiones corregidas, congeladas al final de la revisión):
  `results/850.md` sha256 `0241c3ae73175b4c…d63c499` (00:37:00),
  `maps/850_lemas.md` `93e524788277cef2…f45ef0` (00:35:33),
  `checks/850_criterion.py` `f8016913f187f683…dd02` (00:30:18),
  `checks/850_scan.py` `3bb072ccc1ffe893…c7250` (00:38:30).
  No existe `research/lean/850.md` ni repo Lean para #850 (puerta 4 no aplicable; declarado en §6(iv)).
- Tipo de resultado revisado: parcial — teorema estructural elemental + cota de densidad de excepciones + certificado computacional hasta 10¹⁰. **No** prueba el enunciado oficial ni la conjetura auxiliar uniforme (9).
- Enunciado oficial verificado en `probs/850.html` / `candidates.json`: «Can there exist two distinct integers x and y such that x,y have the same prime factors, x+1,y+1 have the same prime factors, and x+2,y+2 also have the same prime factors?» (`verifiable`, 26-oct-2026; `epd_attempts.json`: PARTIAL 27-jul-2026). El paquete no lo implica; lo dice en la primera línea.
- Lo que he ejecutado yo mismo (sobre las versiones finales):
  - `python3 research/checks/850_criterion.py --self-test` → rc=0 (`VIOLATION: Lemma 1 ... m=997`, exit 10 en hijo; control exit 0; `regression n=6,80,512: OK`).
  - `python3 -O research/checks/850_criterion.py --self-test` → rc=0, salida idéntica (sin `assert`).
  - `python3 research/checks/850_criterion.py --limit 200000 --density` → rc=0; densidades 0.777373428768810 / 0.657777516650525; `G>1 for 66956 of 200000 n; max G = 399 at n=6858`; `[2, 8, 48]`; `min R/n=3.75 at n=8`.
  - `python3 research/checks/850_scan.py --self-test` → rc=0, `sha256(C_SOURCE)=1ad6b455…88aac`, control 0 / plantado 10 / cruce Python OK.
  - `python3 research/checks/850_scan.py --limit 10000000000 --block 4194304 --threads 8` → rc=0, 4:20.17, `count R<n: 0`, `checksum=04c89bb6d7e888d4 blocks=2385`, `exact Theorem-1 criterion mismatches/nondiv: 0`, `trial-division audit: 9540 checks, 0 failures`; coincide línea a línea con §5.2 del resultado.
  - Recomputación propia independiente (factorización por prueba de `n≤200000`): 0 fallos de `W·radT = δGT²`, 66 956 valores con `G>1` (0.33478), contraejemplos `n=6` (W=8 vs 4), `n=8` (24 vs 12), `n=512` (4608 vs 768).
  - Novedad con red (arXiv API, OEIS): sin colisión (detalles en «Frontera y novedad»).
- NO comprobado: formalización Lean (inexistente); auditoría de todos los 10¹⁰ radicales por división por prueba (el C audita 4 índices deterministas por bloque); búsqueda exhaustiva en GitHub; validez externa de la cota condicional de Hercher (no reabierta, citada del informe local).

## Veredicto
ACEPTAR CON OBJECIONES — 0 objeciones bloqueantes abiertas.

## Objeciones
1. [MAYOR → RESUELTA] **La identidad del Teorema 1 era falsa en la versión entregada al iniciar la revisión** (`results/850.md` sha256 `bfbe4e02fbc76074…`, 18 177 B, 00:15): verificaba «\(s_i\) y \(t_i\) son coprimos», \(\operatorname{rad}(n+i)=s_i\operatorname{rad}(t_i)\) y \(W=\delta T^2/\operatorname{rad}(T)\), y a la vez declaraba «falsa» la identidad equivalente \(R=N\operatorname{rad}(T)/(\delta T^2)\) con el mismo contraejemplo \(n=6\). Evidencia reproducible: en \(n=6\), \(8=2\cdot2^2\) → \(g_2=\gcd(s_2,t_2)=2\), \(G=2\), \(W=336/42=8\), mientras \(\delta T^2/\operatorname{rad}(T)=2\cdot4/2=4\); en \(n=8\), \(W=24\) vs \(12\); en \(n=512\), \(4608\) vs \(768\); 66 956 de 200 000 \(n\) tienen \(G>1\) y fallan la identidad antigua. **Corregido en la versión final**: §2.1–2.2 introducen \(g_i=\gcd(s_i,t_i)\), \(G=\prod g_i\), Lema 1 y \(W=\delta G T^2/\operatorname{rad}(T)\), boxed (2) \((\operatorname{rad}(T)/G)Q\ge\delta T^2\); §2.2 retira explícitamente la identidad falsa con tabla \(n=6,80,512\); `850_criterion.py` incluye `regression_checks()`. Reverificado con mi factorización independiente (0 fallos de la identidad corregida hasta 200 000) y con la corrida de \(10^{10}\).
2. [MAYOR → DECLARADA EN EL ENVÍO] **El recíproco de la desigualdad simple sigue abierto (H6).** \(A(n):=\operatorname{rad}(T)Q/(\delta T^2)=G\,R(n)/n\); \(R(n)\ge n\iff A(n)\ge G\), pero \(A(n)\ge1\) solo es condición necesaria cuando \(G>1\). Evidencia: `results/850.md` §2.3 («no se ha probado su recíproco»), mapa fila `T1c` y agujero `H6`; salida `simple inequality A(n)>=1 failures: 0 (necessary condition only…)`. DECLARADA correctamente: no presentar la forma sin \(G\) como criterio exacto.
3. [MAYOR → DECLARADA EN EL ENVÍO] **El Teorema 2 no cubre \(n\equiv0,6\pmod8\)** incluso dentro de la clase A, y la clase B (una sola \(p^4\)) es solo observación computacional. Evidencia: `results/850.md` §3 «Hueco declarado», §6 agujeros (i),(iii); mapa `H1`,`H3`; `--limit 200000` no prueba la clase A completa. La prueba de (i)–(iii) es válida y no usa el Lema 1 falso: usa Lema A (\(m=ab^2c^3\), \(m/\operatorname{rad}=bc^2\le m^{2/3}\)) y Lema B (\(R(2u)=\operatorname{rad}(u)\operatorname{rad}(u+1)\operatorname{rad}(2u+1)\)), ambos verificados aquí en casos límite. DECLARADA.
4. [MENOR → RESUELTA] **Deriva del paquete durante la revisión.** Cuatro ficheros se modificaron a las 00:30–00:38 (criterion, scan, mapa, results) mientras se ejecutaban las puertas; por el protocolo §1 se repitieron todas las puertas sobre los hashes finales arriba y la salida de `850_scan.py` de §5.2 coincide exactamente con mi ejecución (`1ad6b455…`, `04c89bb6d7e888d4`).
5. [MENOR → DECLARADA EN EL ENVÍO] **Sin Lean y sin búsqueda externa nueva por el autor.** Novedad declarada «interna frente a `reports/850.html`» (§1, §6, mapa H4); no se envía nada. Yo verifiqué arXiv/OEIS (ver abajo): no hay colisión, pero la contribución es modesta y no debe presentarse como prioridad mundial.

## Frase de honestidad reescrita (ya aplicada en la versión final)
Borrador: «Se prueba un criterio exacto … \(R(n)\ge n\iff\operatorname{rad}(T)(n+1)(n+2)\ge\delta T^2\)».
Versión honesta (§5, línea 5): «Se prueba un criterio exacto corregido … \(R(n)\ge n\iff(\operatorname{rad}(T)/G)(n+1)(n+2)\ge\delta T^2\), con \(G=\prod_i\gcd(s_i,t_i)\); la forma sin \(G\) es solo condición necesaria».

## Frontera y novedad
- **Demostrado y verificado:** Lema 1, Teorema 1 (identidad y criterio exactos con \(G\)), Lema A, Lema B, Teorema 2 (clase A ∩ {impar o 2,4 mod 8}, densidad \(0.657777516650525\)), Proposición 3 (\(\#E(X)\le3(2^{1/6}X^{2/3}+\sqrt{X+2})\); la prueba corregida usa \(G\mid\operatorname{rad}(T)\)), y escaneo exacto \(R(n)\ge n\) hasta \(10^{10}\) con \(R<4n\) solo en 2,8 y \(R<5n\) solo en 2,8,48.
- **Adaptado / no nuevo:** enunciado, lema \(R\mid d\), \(R<y\), escaneo hasta \(10^9\), conjetura (9), cota \(1.4\cdot10^{12}\) vía Hercher y toda la bibliografía de §1 (Erdős 1963, Makowski 1968, Balasubramanian–Shorey–Waldschmidt 1989, Shorey–Tijdeman arXiv:1612.05438 Thm. 9.1, Lebowitz-Lockard arXiv:2507.09899, Hercher arXiv:2506.01099 / JIS 28 (2025) 25.8.5).
- **Novedad check en red (22-dic-2026):** arXiv API (`all:"Erdos-Woods"` → solo 1510.07997, corrigendum irrelevante; `all:"same prime divisors"` → sin trabajo de longitud tres) y OEIS A343101 (pares Benelux de dos términos, «Only one pair known not of this form (75,1215)»). Los abstracts de 1612.05438, 2507.09899 y 2506.01099 confirman que la longitud tres sigue abierta. No encontré colisión con el lema auxiliar ni con el frente \(10^{10}\); la novedad es interna y de alcance limitado, como declara el paquete.
- **Colisiones vivas:** ninguna de solución completa; `problems.yaml` `verifiable`, `epd_attempts.json` PARTIAL (27-jul-2026).
- **Punto exacto para la revisión cruzada de otra familia (§6):** re-derivar desde valoraciones primarias la identidad \(W=\delta G T^2/\operatorname{rad}(T)\) con \(g_i=\gcd(s_i,t_i)\), comprobar a mano \(n=6,8,512\) y que la forma boxeada (2) no se confunda con la antigua sin \(G\); auditar la criba segmentada en `uint64`/`__uint128_t` de `850_scan.py` y el cálculo de la densidad \((11/16)\prod_{p\ \mathrm{impar}}(1-3/p^4)\).

## Cierre
VEREDICTO: ACEPTAR CON OBJECIONES — 0 objeción(es) bloqueante(s).
¿Lo enviaría tal cual? sí, como PARTIAL con los agujeros H1/H6/H4 ya declarados en el texto; no como solución ni como «criterio exacto» sin el factor \(G\).

OBJETIVO: revisión adversaria a ciegas del paquete corregido de Erdős #850.
RESULTADO: ACEPTAR CON OBJECIONES (0 bloqueantes); identidad falsa antigua retirada y corregida con factor \(G\), resto verificado.
EVIDENCIA: `research/reviews/850.md`; `research/results/850.md`; `research/maps/850_lemas.md`; `research/checks/850_criterion.py`; `research/checks/850_scan.py`.
BLOQUEO: sin prueba para \(n\equiv0,6\bmod8\), recíproco de \(A\ge1\) abierto para \(G>1\), sin Lean; novedad solo interna.
SIGUIENTE: resolver H1/H6 o formalizar en Lean el Teorema 1 corregido antes de cualquier envío.
