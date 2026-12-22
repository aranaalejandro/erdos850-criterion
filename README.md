# Erdős #850 — an exact criterion for rad(n(n+1)(n+2)) ≥ n, and an exact scan to 10¹⁰

**Status: verified partial result. This repository does not solve Erdős problem #850.**
It proves an exact, elementary criterion that decides `R(n) ≥ n` in terms of the square
parts of `n, n+1, n+2`, proves that `R(n) ≥ n` holds on an explicit set of natural density
0.6577…, bounds the exceptional set by `O(X^{2/3})`, and certifies `R(n) ≥ n` for every
`n ≤ 10^10` with a reproducible segmented sieve.

Author: **J. Alejandro Arana**. Prepared with Claude (Anthropic) as a formal/verification
assistant; every computation in this repository was re-run independently by the author.

---

## 1. The official problem (literal statement)

> Can there exist two distinct integers *x* and *y* such that *x*, *y* have the same prime
> factors, *x*+1, *y*+1 have the same prime factors, and *x*+2, *y*+2 have the same prime
> factors?

(Erdős problem #850, <https://www.erdosproblems.com/850>; status `verifiable`, catalogue
update 2026-10-26. Equivalently: `rad(x+i) = rad(y+i)` for `i = 0,1,2`, where `rad` is the
product of the distinct prime divisors.)

**This repository does not answer that question.** It develops necessary conditions and a
computational frontier for it.

## 2. Why `R(n) ≥ n` is the relevant quantity

For a putative pair `1 ≤ x < y` put `d = y − x` and `R = rad(y(y+1)(y+2))`. Then `R | d`,
hence `R ≤ d < y`. Consequently, if `R(n) = rad(n(n+1)(n+2)) ≥ n` holds for every `n ≤ Y`,
there is no solution with `y ≤ Y`. *(This reduction is not new here: it is the criterion (2)
of the earlier local report of 2026-07-27, which also recorded a scan to `10^9`.)*

## 3. Results proved here

Notation: `n + i = s_i t_i²` with `s_i` squarefree, `t_i = ∏_p p^⌊v_p(n+i)/2⌋`,
`g_i := gcd(s_i, t_i) = ∏_{v_p(n+i) odd, ≥3} p`, `G := g_0 g_1 g_2`, `T := t_0 t_1 t_2`,
`δ := 2` if `n` is even and `1` if `n` is odd, `N := n(n+1)(n+2)`, `R(n) := rad(N)`,
`W(n) := N/R(n)`, `Q := (n+1)(n+2)`.

**Lemma 1** (proved prime by prime). `rad(n+i) = s_i·rad(t_i)/g_i` and
`(n+i)/rad(n+i) = t_i²·g_i/rad(t_i)`.

**Theorem 1** (exact criterion; proved). For every `n ≥ 1`, `G | rad(T)` and

```
W(n) = δ · G · T² / rad(T),

R(n) ≥ n   ⟺   (rad(T)/G) · (n+1)(n+2)  ≥  δ · T².
```

*Correction note.* An earlier draft of this work claimed the same identity without the
factor `G` (i.e. `W = δT²/rad(T)`, `rad(n+i) = s_i·rad(t_i)`). **That is false** whenever
`gcd(s_i,t_i) > 1`, which happens exactly when some `v_p(n+i)` is odd and `≥ 3`: at `n = 6`
one has `W = 336/42 = 8` while `δT²/rad(T) = 4`. The correction was found in adversarial
review before any publication and is documented in [`REVIEW.md`](REVIEW.md). The
`G`-free form `rad(T)·Q ≥ δT²` is only a **necessary** condition (its converse is open
when `G > 1`); it is counted, never used as a criterion, by the code here.

**Theorem 2** (proved, six residue classes). If `n, n+1, n+2` are all fourth-power-free
and `n` is odd or `n ≡ 2, 4 (mod 8)`, then `R(n) ≥ n`. The natural density of that set is

```
0.657777516650525…  =  (11/16) · ∏_{p odd} (1 − 3/p⁴).
```

**Proposition 3** (proved). With `E(X) = {1 ≤ n ≤ X : R(n) < n}`,
`#E(X) ≤ 3(2^{1/6} X^{2/3} + √(X+2))`; in particular the exceptions have density zero.

**Certified scan** (computed, not a theorem). `R(n) ≥ n` for every `1 ≤ n ≤ 10^10`. Moreover
`R(n) < 4n` only for `n ∈ {2, 8}` and `R(n) < 5n` only for `n ∈ {2, 8, 48}`; the minimum of
`R(n)/n` for `n ≥ 3` is `3.75` at `n = 8`.

## 4. What is NOT claimed

- The official problem #850 remains **open**: no pair `x < y` is produced and none is excluded.
- The uniform auxiliary conjecture `R(n) ≥ n` for all `n` is **not proved**; Theorem 2 covers
  a density-0.6578 class and Theorem 4 a finite range.
- The converse of `A(n) ≥ 1`, where `A(n) := rad(T)Q/(δT²) = G·R(n)/n`, is **not proved** for
  `G > 1`. Only `A(n) ≥ G ⟺ R(n) ≥ n` is exact.
- Theorem 2 does **not** cover the residues `n ≡ 0, 6 (mod 8)` inside the fourth-power-free
  class; for those the statement is a computational observation (verified up to `10^10`).
- The class "at most one prime `p⁴` divides some `n+i`" is an **observation**, not a theorem.
- The bound `y < 1.4·10^12` that follows from Hercher's classification (arXiv:2506.01099,
  JIS 28 (2025) 25.8.5) is **not** re-derived here and is not claimed.
- No Lean formalisation is provided in this repository.

## 5. How to verify

Requirements: `python3` (3.9+), a C compiler (`cc`, `gcc` or `clang`). No packages, no network.

```sh
# 1. Corrected criterion: planted-violation drill + restored control + regressions
python3 checks/850_criterion.py --self-test
#    → "SELFTEST_OK: planted violation -> exit 10, restored control -> exit 0, regression OK"

# 2. Criterion, densities and small cases up to 2·10^5
python3 checks/850_criterion.py --limit 200000 --density
#    → "RESULT OK: all invariants hold for 1 <= n <= 200000"

# 3. Segmented exact scan: control run and planted corruption
python3 checks/850_scan.py --self-test
#    → "SELFTEST_OK: control -> 0, planted violation -> 10, Python cross-check OK"

# 4. Exact scan (fast smoke test; ~2 s on 8 threads)
python3 checks/850_scan.py --limit 10000000 --block 1048576 --threads 8
#    → "count R<n (VIOLATIONS): 0" ... "RESULT OK"

# 5. The full certified run (≈ 4 min 39 s on 8 threads)
python3 checks/850_scan.py --limit 10000000000 --block 4194304 --threads 8
#    → "count R<n (VIOLATIONS): 0", "checksum=04c89bb6d7e888d4 blocks=2385",
#      "exact Theorem-1 criterion mismatches/nondiv: 0", "RESULT OK"
```

Exit codes: `0` = all invariants hold, `10` = structured violation (also the planted drill),
`1` = usage/compilation failure. The embedded C source is pinned by
`sha256 = 1ad6b4554b06a580350242efe6edcf03472df7cc41984ac1102fec4024588aac` and printed by
every run.

Recorded outputs of the runs above are in [`logs/`](logs/).

## 6. Files

| Path | Contents |
|---|---|
| `PAPER.md` | Full write-up with complete proofs (in Spanish): Lemma 1, Theorem 1, Lemma A, Lemma B, Theorem 2, Proposition 3, frontier of novelty and limits. |
| `LEMMAS.md` | Lemma map: every claim tagged as definition / cited / own-with-proof / declared gap. |
| `REVIEW.md` | Adversarial review, including the false-identity objection that forced the `G` correction. |
| `checks/850_criterion.py` | Criterion, densities, regressions, self-test. |
| `checks/850_scan.py` | Exact segmented sieve in C (128-bit comparisons), self-test with planted violation. |
| `logs/` | Literal outputs of the runs quoted above. |

## 7. References

- P. Erdős, problem #850, <https://www.erdosproblems.com/850>.
- A. Makowski (1968): the two-term pair `75, 1215`.
- R. Balasubramanian, T. N. Shorey, M. Waldschmidt (1989).
- T. N. Shorey, R. Tijdeman, arXiv:1612.05438, Thm. 9.1 (conditional on an explicit `abc`).
- N. Lebowitz-Lockard, arXiv:2507.09899 (2025-07-14): the length-three problem remains open.
- B. Hercher, arXiv:2506.01099 / JIS 28 (2025) 25.8.5: Benelux pairs of the first kind below
  `1.4·10^12`.
- OEIS A343101 (Benelux pairs of the second kind, two terms).

## 8. AI use and authorship

The mathematics and code were developed in a human-directed, multi-agent workflow in which
Claude (Anthropic) seats acted as explorer, prover, Lean engineer, adversarial reviewer and
editor, with **J. Alejandro Arana** directing, cross-checking and owning the result. The
adversarial review that caught the missing `G` factor, and the independent recomputation of
the criterion by trial division, are both part of that workflow and are reproduced in
`REVIEW.md` and `logs/`. Nothing here was submitted elsewhere before this repository.

## License

MIT — see [`LICENSE`](LICENSE).
