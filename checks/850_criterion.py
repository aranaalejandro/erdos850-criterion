#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Erdos #850 -- corrected exact square-part criterion and the 4th-power-free class.

CORRECTION (this version).  An earlier draft claimed
    W(n) = delta * T^2 / rad(T),          rad(n+i) = s_i * rad(t_i),
where n+i = s_i t_i^2 with s_i squarefree.  Both claims are FALSE when
gcd(s_i,t_i) > 1, which happens exactly when some v_p(n+i) is odd and >= 3.
Counterexample: n = 6: 6=6*1^2, 7=7*1^2, 8=2*2^2 (t_2=s_2=2, gcd=2);
W = 336/42 = 8, whereas delta*T^2/rad(T) = 2*4/2 = 4.
The corrected identities carry the factor g_i := gcd(s_i,t_i) and G := g_0g_1g_2.

Notation (n >= 1):
    n+i = s_i t_i^2,  s_i squarefree,  t_i = prod_p p^floor(v_p(n+i)/2)
    g_i := gcd(s_i,t_i) = prod_{v_p(n+i) odd, >=3} p          (squarefree)
    G   := g_0 g_1 g_2 = prod_{p: some v_p(n+i) is odd >=3} p
    T   := t_0 t_1 t_2,   radT := rad(t_0)rad(t_1)rad(t_2) = rad(T)
    delta := 2 if n is even else 1
    N := n(n+1)(n+2),  R(n) := rad(N),  W(n) := N/R(n),  Q := (n+1)(n+2)

Lemma 1 (proved, prime by prime): rad(n+i) = s_i rad(t_i)/g_i and
    (n+i)/rad(n+i) = t_i^2 g_i / rad(t_i).

Theorem 1 (exact criterion; proved):
    W(n) = delta * G * T^2 / radT,
    R(n) >= n  <=>  radT * (n+1)(n+2) >= delta * G * T^2
              <=>  (radT/G) * (n+1)(n+2) >= delta * T^2.        (G divides radT)

Canonical form in terms of N only: T_* := prod_p p^floor(v_p(N)/2),
G_N := prod_{p: v_p(N) odd >=3} p; then W = T_*^2 G_N / rad(T_*).
One has T_* = eps*T with eps = 2 iff n is even and v_2(n), v_2(n+2) are
both odd (else eps = 1), rad(T_*) = radT, and delta*G = eps^2 * G_N.

Simple inequality: A(n) := radT*Q/(delta*T^2) = G*R(n)/n.  By Theorem 1,
R(n) >= n <=> A(n) >= G.  Since G >= 1, A(n) >= 1 is a NECESSARY condition
for R(n) >= n (equivalently its failure proves R(n) < n); when G = 1 it is
equivalent.  For G > 1 the converse A(n) >= 1 => R(n) >= n is NOT proved.

Theorem 2 (4th-power-free class, proved for n odd or n = 2,4 mod 8).
Observation (computational, not proved): class A (all n+i 4th-power-free)
and class B (at most one prime with p^4 dividing some n+i) satisfy R(n)>=n
for every n <= limit, including the residues 0,6 mod 8.

Exit codes: 0 = all checks passed (or --self-test passed);
            10 = structured VIOLATION (also the planted-violation drill);
            1 = usage/internal failure.

Usage:
  python3 850_criterion.py --self-test
  python3 850_criterion.py --limit 200000 --density
"""
import argparse
import math
import os
import subprocess
import sys
from array import array

EXIT_VIOLATION = 10


def primes_upto(n):
    if n < 2:
        return []
    sieve = bytearray(b"\x01") * (n + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, math.isqrt(n) + 1):
        if sieve[i]:
            start = i * i
            sieve[start::i] = b"\x00" * (((n - start) // i) + 1)
    return [i for i in range(2, n + 1) if sieve[i]]


def rad_trial(m):
    """rad(m) by trial division (reference implementation)."""
    if m <= 0:
        return 0
    r = 1
    d = 2
    while d * d <= m:
        if m % d == 0:
            r *= d
            while m % d == 0:
                m //= d
        d += 1 if d == 2 else 2
    if m > 1:
        r *= m
    return r


def rad_sieve(limit):
    """Exact rad(m) for 0 <= m <= limit: divide by p for every power p^k, k>=2."""
    rad = array("Q", range(limit + 1))
    rad[0] = 0
    for p in primes_upto(math.isqrt(limit)):
        q = p * p
        while q <= limit:
            for m in range(q, limit + 1, q):
                rad[m] //= p
            if q > limit // p:
                break
            q *= p
    return rad


def square_parts(limit):
    """t[m] = prod p^floor(v_p(m)/2) (largest t with t^2 | m); s[m] = m/t[m]^2."""
    t = array("Q", [1]) * (limit + 1)
    t[0] = 0
    for p in primes_upto(math.isqrt(limit)):
        s = p * p
        while s <= limit:
            for m in range(s, limit + 1, s):
                t[m] *= p
            if s > limit // (p * p):
                break
            s *= p * p
    sq = array("Q", [0]) * (limit + 1)
    for m in range(1, limit + 1):
        sq[m] = m // (t[m] * t[m])
    return t, sq


def fourth_power_prime_count(limit):
    """c[n] = # { primes p : p^4 divides at least one of n, n+1, n+2 }."""
    c = bytearray(limit + 1)
    for p in primes_upto(int((limit + 2) ** 0.25) + 2):
        q = p ** 4
        if q > limit + 2:
            break
        for j in range(q, limit + 3, q):
            for k in (j, j - 1, j - 2):
                if 1 <= k <= limit:
                    c[k] += 1
    return c


# ---------------------------------------------------------------------------
# Regression test for n = 6 and n = 80 (and n = 512, where G = 6).
# All expected values are hard-coded from independent factorisation.
# ---------------------------------------------------------------------------
REGRESSION = {
    6: dict(t=(1, 1, 2), s=(6, 7, 2), g=(1, 1, 2), T=2, radT=2, G=2, delta=2,
            W=8, R=42, Q=56, naive=4, Rge=True, exact_ok=True, simple_ok=True),
    80: dict(t=(4, 9, 1), s=(5, 1, 82), g=(1, 1, 1), T=36, radT=6, G=1, delta=2,
             W=432, R=1230, Q=6642, naive=432, Rge=True, exact_ok=True, simple_ok=True),
    512: dict(t=(16, 3, 1), s=(2, 57, 514), g=(2, 3, 1), T=48, radT=6, G=6, delta=2,
              W=4608, R=29298, Q=263682, naive=768, Rge=True, exact_ok=True, simple_ok=True),
}


def factors_small(m):
    """Return list of (p, v) for m by trial division (for the regression test)."""
    out = []
    d = 2
    while d * d <= m:
        if m % d == 0:
            v = 0
            while m % d == 0:
                m //= d
                v += 1
            out.append((d, v))
        d += 1 if d == 2 else 2
    if m > 1:
        out.append((m, 1))
    return out


def regression_checks():
    """Explicit regression at n=6 and n=80 (plus n=512). Returns violations."""
    viol = []
    for n, exp in REGRESSION.items():
        ms = [n, n + 1, n + 2]
        facs = [factors_small(m) for m in ms]
        t = tuple(math.prod(p ** (v // 2) for p, v in f) for f in facs)
        s = tuple(math.prod(p ** (v % 2) for p, v in f) for f in facs)
        g = tuple(math.gcd(s[i], t[i]) for i in range(3))
        rad_m = tuple(math.prod(p for p, v in f) for f in facs)
        rad_t = tuple(math.prod(p for p, v in dict(f).items() if v >= 2) for f in facs)
        T = t[0] * t[1] * t[2]
        radT = rad_t[0] * rad_t[1] * rad_t[2]
        G = g[0] * g[1] * g[2]
        delta = 2 if n % 2 == 0 else 1
        N = ms[0] * ms[1] * ms[2]
        R = rad_m[0] * rad_m[1] * rad_m[2] // delta
        if N % R:
            viol.append("regression n=%d: R does not divide N" % n)
            continue
        W = N // R
        Q = (n + 1) * (n + 2)
        naive = delta * T * T // radT if (delta * T * T) % radT == 0 else None
        got = dict(t=t, s=s, g=g, T=T, radT=radT, G=G, delta=delta, W=W, R=R,
                   Q=Q, naive=naive, Rge=(R >= n),
                   exact_ok=(radT * Q >= delta * G * T * T),
                   simple_ok=(radT * Q >= delta * T * T))
        for key in exp:
            if got[key] != exp[key]:
                viol.append("regression n=%d: %s=%r expected %r" % (n, key, got[key], exp[key]))
        # Lemma 1 term by term
        for i in range(3):
            if rad_m[i] != s[i] * rad_t[i] // g[i]:
                viol.append("regression n=%d: rad(n+i)=s_i rad(t_i)/g_i fails at i=%d" % (n, i))
            if ms[i] // rad_m[i] != t[i] * t[i] * g[i] // rad_t[i]:
                viol.append("regression n=%d: W_i identity fails at i=%d" % (n, i))
        # Theorem 1 exact identity and criterion
        if W * radT != delta * G * T * T:
            viol.append("regression n=%d: W*radT != delta*G*T^2" % n)
        if (R >= n) != got["exact_ok"]:
            viol.append("regression n=%d: exact criterion disagrees with R>=n" % n)
        # The old (false) identity must be recognised as false whenever G>1
        if G == 1 and naive != W:
            viol.append("regression n=%d: naive identity should hold when G=1" % n)
        if G > 1 and naive == W:
            viol.append("regression n=%d: naive identity should fail when G>1" % n)
    return viol


def run_checks(limit, corrupt=None, verbose=True):
    """Return the list of violation strings (empty = all invariants hold)."""
    violations = []
    violations.extend(regression_checks())
    t, sq = square_parts(limit + 2)
    rad = rad_sieve(limit + 2)
    c4 = fourth_power_prime_count(limit)
    if corrupt:
        for m, val in corrupt.items():
            if 0 <= m < len(rad):
                rad[m] = val
    for m in sorted(set([1, 2, 3, 6, 7, 8, 48, 49, 75, 80, 81, 82, 512, 513, 514,
                         1000, 1215, limit // 2, limit])):
        if 1 <= m <= limit + 2 and rad[m] != rad_trial(m):
            violations.append("rad sieve mismatch at %d" % m)
    small5 = []
    min_ratio = None
    min_n = None
    classA = classA_proved = classB = classC = 0
    G_gt1 = 0
    Gmax = 1
    Gmax_n = 1
    simple_fail = 0
    min_A_num = None  # min of A=radT*Q/(delta*T^2) tracked as fraction
    for n in range(1, limit + 1):
        t0, t1, t2 = t[n], t[n + 1], t[n + 2]
        T = t0 * t1 * t2
        radT = rad[t0] * rad[t1] * rad[t2]
        g0 = math.gcd(sq[n], t0)
        g1 = math.gcd(sq[n + 1], t1)
        g2 = math.gcd(sq[n + 2], t2)
        G = g0 * g1 * g2
        s_prod = sq[n] * sq[n + 1] * sq[n + 2]
        N = n * (n + 1) * (n + 2)
        delta = 2 if n % 2 == 0 else 1
        if s_prod * T * T != N:
            violations.append("N = s_i-prod*T^2 fails at n=%d" % n)
        if T % radT != 0 or radT % G != 0:
            violations.append("divisibility radT|T, G|radT fails at n=%d" % n)
        for i, m in enumerate((n, n + 1, n + 2)):
            ti = (t0, t1, t2)[i]
            gi = (g0, g1, g2)[i]
            if rad[m] != sq[m] * rad[ti] // gi:
                violations.append("Lemma 1 rad(m)=s_i rad(t_i)/g_i fails at m=%d" % m)
            if m // rad[m] != ti * ti * gi // rad[ti]:
                violations.append("Lemma 1 (m/rad m) identity fails at m=%d" % m)
        prod = rad[n] * rad[n + 1] * rad[n + 2]
        if n % 2 == 0:
            prod //= 2
        R = prod
        if N % R:
            violations.append("R does not divide N at n=%d" % n)
            W = N // R
        else:
            W = N // R
            if W * radT != delta * G * T * T:
                violations.append("Theorem 1 identity W*radT=delta*G*T^2 fails at n=%d" % n)
        Q = (n + 1) * (n + 2)
        if n % 2 == 0:
            u = n // 2
            if prod != rad[u] * rad[u + 1] * rad[2 * u + 1]:
                violations.append("even identity R(2u)=rad(u)rad(u+1)rad(2u+1) fails at n=%d" % n)
        # Theorem 1: corrected exact criterion
        crit = radT * Q >= delta * G * T * T
        if (R >= n) != crit:
            violations.append("Theorem 1 exact criterion fails at n=%d (R=%d,T=%d,G=%d)" % (n, R, T, G))
        if radT * Q < delta * T * T:
            simple_fail += 1
        # track min A = radT*Q/(delta*T^2) as a fraction by cross-multiplication
        if min_A_num is None or radT * Q * min_A_num[1] < min_A_num[0] * delta * T * T:
            min_A_num = (radT * Q, delta * T * T, n)
        if G > 1:
            G_gt1 += 1
        if G > Gmax:
            Gmax, Gmax_n = G, n
        # Theorem 2: class A = every n+i is 4th-power-free
        k = c4[n]
        proved_class = (n % 2 == 1) or (n % 8 in (2, 4))
        if k == 0:
            classA += 1
            if proved_class:
                classA_proved += 1
            if R < n:
                violations.append("class-A observation violated at n=%d: R=%d<n" % (n, R))
            for m in (n, n + 1, n + 2):
                Wi = m // rad[m]
                if Wi ** 3 > m * m:
                    violations.append("W_i <= m^(2/3) fails at m=%d" % m)
            if W ** 3 > N * N:
                violations.append("W <= N^(2/3) fails (class A) at n=%d" % n)
        elif k == 1:
            classB += 1
            if R < n:
                violations.append("class-B observation violated at n=%d: R=%d<n" % (n, R))
        else:
            classC += 1
            if R < n:
                violations.append("R<n in class C at n=%d: R=%d" % (n, R))
        if prod < 5 * n:
            small5.append(n)
        if n >= 3:
            ratio = prod / n
            if min_ratio is None or ratio < min_ratio:
                min_ratio, min_n = ratio, n
    if limit >= 48 and small5 != [2, 8, 48]:
        violations.append("small-ratio list differs: %s" % (small5,))
    if limit >= 100 and (min_ratio is None or abs(min_ratio - 3.75) > 1e-12):
        violations.append("min R/n for n>=3 is %s, expected 15/4" % min_ratio)
    if verbose:
        print("limit=%d" % limit)
        print("class A (every n+i 4th-power-free): %d (%.6f); of these Theorem-2 residues: %d"
              % (classA, classA / limit, classA_proved))
        print("class B (exactly one p^4 | some n+i): %d (%.6f)" % (classB, classB / limit))
        print("class C (>=2 primes p^4 | some n+i): %d (%.6f)" % (classC, classC / limit))
        print("small-ratio list {n: R(n) < 5n} = %s" % (small5,))
        print("min R(n)/n for n >= 3 = %s at n=%s" % (min_ratio, min_n))
        if min_A_num:
            num, den, nn = min_A_num
            print("G>1 for %d of %d n; max G = %d at n=%d" % (G_gt1, limit, Gmax, Gmax_n))
            print("min A(n)=radT*Q/(delta*T^2) = %.9f at n=%d" % (num / den, nn))
            print("simple inequality A(n)>=1 failures: %d (necessary condition only; G>1: A>=G is the exact one)"
                  % simple_fail)
    return violations


def densities(prime_bound=2000000):
    """Densities of class A, class B and the Theorem-2 residues (Euler products)."""
    ps = primes_upto(prime_bound)
    logP0 = 0.0
    logQodd = 0.0
    S = 0.0
    for p in ps:
        logP0 += math.log1p(-3.0 / p ** 4)
        S += 3.0 / (p ** 4 - 3)
        if p != 2:
            logQodd += math.log1p(-3.0 / p ** 4)
    P0 = math.exp(logP0)
    P1 = P0 * S
    # 2-adic factor of class A is 1-3/16=13/16, so Q_odd = (16/13) P0;
    # the Theorem-2 residues {odd} U {2,4 mod 8} lose only half of n=7 mod 8.
    proved = (11.0 / 16.0) * math.exp(logQodd)
    return P0, P1, proved, 1.0 / prime_bound ** 3


def drill(limit, corrupt):
    viol = run_checks(limit, corrupt=corrupt, verbose=False)
    if viol:
        print("VIOLATION: %s" % viol[0])
        return EXIT_VIOLATION
    print("CONTROL_OK")
    return 0


def self_test():
    me = os.path.abspath(__file__)
    lim = 3000
    p1 = subprocess.run([sys.executable, me, "--_drill", "violation", "--limit", str(lim)],
                        stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    p2 = subprocess.run([sys.executable, me, "--_drill", "control", "--limit", str(lim)],
                        stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    print("child[planted violation rad(997): 997 -> 1] exit=%d: %s" % (p1.returncode, p1.stdout.strip()))
    print("child[restored control] exit=%d: %s" % (p2.returncode, p2.stdout.strip()))
    reg = regression_checks()
    print("regression n=6,80,512: %s" % ("OK" if not reg else reg))
    ok1 = p1.returncode == EXIT_VIOLATION and "VIOLATION:" in p1.stdout
    ok2 = p2.returncode == 0 and "CONTROL_OK" in p2.stdout
    ok3 = not reg
    if not (ok1 and ok2 and ok3):
        print("SELFTEST_FAILED")
        raise SystemExit(1)
    print("SELFTEST_OK: planted violation -> exit %d, restored control -> exit 0, regression OK" % EXIT_VIOLATION)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=200000)
    ap.add_argument("--density", action="store_true")
    ap.add_argument("--self-test", action="store_true")
    ap.add_argument("--_drill", choices=["violation", "control"])
    args = ap.parse_args()
    if args._drill == "violation":
        raise SystemExit(drill(args.limit, {997: 1}))
    if args._drill == "control":
        raise SystemExit(drill(args.limit, None))
    if args.self_test:
        self_test()
        return
    if args.limit < 1:
        raise SystemExit(1)
    if args.density:
        P0, P1, proved, tail = densities()
        print("density class A = %.15f" % P0)
        print("density class B = %.15f (exactly one A_p: %.15f)" % (P0 + P1, P1))
        print("density class C = %.15f (Euler-product tail bound %.1e)" % (1 - P0 - P1, tail))
        print("density Theorem-2 residues (n odd or n=2,4 mod 8) AND 4th-power-free = %.15f" % proved)
    viol = run_checks(args.limit)
    if viol:
        for v in viol[:20]:
            print("VIOLATION: %s" % v)
        raise SystemExit(EXIT_VIOLATION)
    print("RESULT OK: all invariants hold for 1 <= n <= %d" % args.limit)


if __name__ == "__main__":
    main()
