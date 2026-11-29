#!/usr/bin/env python3
"""referee_check.py -- independent referee checks for round9/sibling_average (THEORY.md, README.md).

Written by the referee.  Does NOT import common.py or any author code: the map, the words, the
Moebius function, the factorisation and the density-of-multiples computation are re-implemented
here by different methods.  Exit status 0 iff every check passes; any mismatch with the author's
printed numbers, or any violated inequality, gives exit status 1.

  R1  words, L <= 15 (numpy, all 3^L words): r_w = C_w/N_w follows w and is fixed by T^L (exact
      Fractions: all words L <= 8, 400 random words for 9 <= L <= 15); d_w | N_w.
  R2  direct iteration of T_D on every integer |n| < D*4^L (a priori bound |r_w| < 4^L) for all
      D <= 61 prime to 6 and L <= 7, WITHOUT words: P_L(D), cyc_L(D), new_L(D) agree with the
      word counts (Theorem 1(a)); every cycle of T_D is (D/d) x (new cycle of T_d) (Thm 1(c));
      positive-cycle minima <= (D/4)(1+M_L); each mixed cycle has a positive n < D/4 with digit 1
      (the two steps in the proof of Theorem 3(b)).
  R3  Theorem 1(b) and Theorem 2: sum_{D<=X} cyc_L(D) = sum_d new_L(d) phi6(X/d) (direct for X=61)
      and |sum - X Z_L/3| <= (2/3) Cyc_L for L <= 12 and X up to 10^7; |phi6(Y) - Y/3| <= 2/3.
  R4  Theorem 3(a)(b): Z^-_L <= Z_L <= U_L (L <= 12) and the per-denominator bound
      new_L(d) <= (d/2)(1+M_L) + d/4 + 1 for every d (L <= 12).  I_L for L <= 15.
  R5  Theorem 3(c) for 10 <= L <= 400, and kappa.
  R6  Tables 1-3 of out/tables.txt for L <= 15 recomputed from my own enumeration (Z_L, its split
      by d, S_L, powers share, delta_L bounds); exact delta_L for L <= 12 lies in the printed interval.
  R7  lambda: {D <= 10^6 : lambda(D) <= 25} recomputed from divisors of 3^L - 2^E (own Pollard rho),
      compared with out/lam_D1e6_L5000.txt in both directions; 300 random D brute-forced;
      counts 473 / 26 / 0 (Theorem 6 data), 0 primes with lambda(p) <= p^(1/3)/ln p (Theorem 7 data),
      Theorem 7(b) bound, Theorem 5(b) bound.
  R8  round-8 census: every CYC/MIX line re-iterated (exact length L, R rises, gcd g, sign type);
      Proposition 4.1 / Table 5 densities recomputed by an independent exact method (CRT components);
      Table 4/6 bookkeeping (1881, 1099, 163, 170, h(1)).
  R9  negative controls: the same comparators reject damaged inputs.
Run:  ulimit -v 4000000; nice python3 referee_check.py      (about 1-2 minutes, < 1.5 GB)
"""
import sys, random, itertools, math, time
from fractions import Fraction
from math import gcd, log, log2, comb, isqrt
from collections import Counter, defaultdict
import numpy as np

HERE = "/home/riv/Code/collatz/census/round9/sibling_average"
CENSUS = "/home/riv/Code/collatz/census/round8/sixadic/out/cyclesD_L200_D1000.txt"
LAMFILE = HERE + "/out/lam_D1e6_L5000.txt"
T0 = time.time()
FAILS = []


def check(name, ok, info=""):
    print(f"[{'PASS' if ok else 'FAIL'}] {name} {info}", flush=True)
    if not ok:
        FAILS.append(name)
    return ok


def close(a, b, tol):
    return abs(float(a) - float(b)) <= tol


# ------------------------------------------------------------------ basic arithmetic (own)
def mu(n):
    if n == 1:
        return 1
    r, k, p = 1, n, 2
    while p * p <= k:
        if k % p == 0:
            k //= p
            if k % p == 0:
                return 0
            r = -r
        p += 1
    return -r if k > 1 else r


def phi6(Y):
    """#{1<=m<=Y, gcd(m,6)=1}, Y a nonnegative Fraction/int; by residues 1,5 mod 6."""
    n = math.floor(Y)
    if n <= 0:
        return 0
    q, r = divmod(n, 6)
    return 2 * q + (1 if r >= 1 else 0) + (1 if r >= 5 else 0)


def is_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41):
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2; s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41):
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def rho(n):
    if n % 2 == 0:
        return 2
    rnd = random.Random(n)
    while True:
        y, c, m = rnd.randrange(1, n), rnd.randrange(1, n), 128
        g = r = q = 1
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(min(m, r - k)):
                    y = (y * y + c) % n
                    q = q * abs(x - y) % n
                g = gcd(q, n)
                k += m
            r *= 2
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(abs(x - ys), n)
        if g != n:
            return g


def factorize(n, out=None):
    n = abs(n)
    out = {} if out is None else out
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        while n % p == 0:
            out[p] = out.get(p, 0) + 1; n //= p
    stack = [n] if n > 1 else []
    while stack:
        m = stack.pop()
        if m == 1:
            continue
        if is_prime(m):
            out[m] = out.get(m, 0) + 1
            continue
        f = rho(m)
        stack += [f, m // f]
    return out


def divisors(fac, bound=None):
    ds = [1]
    for p, k in fac.items():
        nd = []
        for x in ds:
            v = x
            for j in range(k + 1):
                if bound is not None and v > bound:
                    break
                nd.append(v)
                v *= p
        ds = nd
    return sorted(ds)


def totient(d, fac):
    r = d
    for p in fac:
        if d % p == 0:
            r = r // p * (p - 1)
    return r


def Tmap(x):
    """the 1932 map on a Fraction with denominator prime to 6: digit = x mod 3 (3-adically)."""
    r = (x.numerator * pow(x.denominator, -1, 3)) % 3
    if r == 0:
        return x * 2 / 3
    if r == 1:
        return (4 * x - 1) / 3   # T(3q+1) = 4q+1
    return (4 * x + 1) / 3       # T(3q+2) = 4q+3


def digit(x):
    return (x.numerator * pow(x.denominator, -1, 3)) % 3


def TD_np(n, D):
    r = (n * D) % 3
    q = (n - r * D) // 3
    return np.where(r == 0, 2 * q, np.where(r == 1, 4 * q + D, 4 * q + 3 * D))


def TD_int(n, D):
    r = (n * D) % 3
    q = (n - r * D) // 3
    return 2 * q if r == 0 else (4 * q + D if r == 1 else 4 * q + 3 * D)


def ML(L):
    return max(R / abs((L + R) * log(2) - L * log(3)) for R in range(1, L + 1))


# ------------------------------------------------------------------ R1: words
LW = 15
print("R1: enumerating all words of length <= %d" % LW, flush=True)
WORD = {}   # L -> dict(E -> (sum gcd, count)), hist d<=1000, full Counter of d for L<=12, C,E arrays for L<=12
C = np.zeros(1, dtype=np.int64)
E = np.zeros(1, dtype=np.int64)
rng = random.Random(1932)
okA = okB = True
for L in range(1, LW + 1):
    j = L - 1
    p3 = 3 ** j
    # digit 0: C'=2C, E+1 ; digit 1: C'=4C-3^j, E+2 ; digit 2: C'=4C+3^j, E+2  (word = old word + new last digit)
    C = np.concatenate([2 * C, 4 * C - p3, 4 * C + p3])
    E = np.concatenate([E + 1, E + 2, E + 2])
    n = C.shape[0]
    # digit array index: word index i = last_digit * 3^(L-1) + old index  -> digits recovered below
    N = 3 ** L - (np.int64(1) << E)
    g = np.gcd(C, N)
    d = np.abs(N) // g
    okB &= bool(np.all(np.abs(N) % d == 0))
    sg = {}
    for e in range(L, 2 * L + 1):
        m = E == e
        sg[e] = (int(g[m].sum()), int(m.sum()))
    small = d <= 1000
    hist = Counter(dict(zip(*[x.tolist() for x in np.unique(d[small], return_counts=True)])))
    info = {"sg": sg, "hist": hist}
    if L <= 12:
        info["all"] = Counter(dict(zip(*[x.tolist() for x in np.unique(d, return_counts=True)])))
        info["d"] = d.copy()
    WORD[L] = info

    sample = range(n) if L <= 8 else rng.sample(range(n), 400)
    for i in sample:
        # index i: top ternary digit = digit appended last
        w = []
        ii = i
        for k in range(L - 1, -1, -1):
            dig, ii = divmod(ii, 3 ** k)
            w.append(dig)
        w = w[::-1]  # w[0] = first digit
        x = Fraction(int(C[i]), int(N[i]))
        y = x
        for jj in range(L):
            if digit(y) != w[jj]:
                okA = False
            y = Tmap(y)
        if y != x or x.denominator != int(d[i]):
            okA = False
del C, E, N, g, d
check("R1a r_w follows w, T^L r_w = r_w, reduced denominator d_w (all words L<=8, 400 random each 9<=L<=15)", okA)
check("R1b d_w | N_w for all words L<=15", okB)

# S_L, Z_L
S = {L: sum(Fraction(WORD[L]["sg"][e][0], abs(3 ** L - 2 ** e)) for e in range(L, 2 * L + 1)) for L in WORD}
LZ = {L: sum(mu(L // m) * S[m] for m in range(1, L + 1) if L % m == 0) for L in WORD}
Z = {L: LZ[L] / L for L in WORD}


def prim_counts(L, key):
    """number of primitive words of length L with each d (Moebius over periods)."""
    tot = Counter()
    for m in range(1, L + 1):
        if L % m == 0 and mu(L // m):
            for dd, c in WORD[m][key].items():
                tot[dd] += mu(L // m) * c
    return {dd: c for dd, c in tot.items() if c}


NEW = {L: {dd: c // L for dd, c in prim_counts(L, "all").items()} for L in range(1, 13)}
okdiv = all(c % L == 0 for L in range(1, 13) for c in prim_counts(L, "all").values())
check("R1c primitive-word counts per d are multiples of L (cycles = L rotations)", okdiv)
NEWS = {L: {dd: Fraction(c, L) for dd, c in prim_counts(L, "hist").items()} for L in WORD}
check("R1d Z_L from SUMG-type sums equals sum_d new_L(d)/d over all d (L<=12)",
      all(Z[L] == sum(Fraction(c, dd) for dd, c in NEW[L].items()) for L in range(1, 13)))

# ------------------------------------------------------------------ R2: direct iteration
print("R2: direct iteration of T_D", flush=True)
DS = [D for D in range(1, 62) if D % 2 and D % 3]
LI = 7
ok_P = ok_cyc = ok_new = ok_inh = ok_min = ok_mix = True
direct_cyc = {}   # (D, L) -> number of cycles of exact length L
for D in DS:
    B = D * 4 ** LI
    n0 = np.arange(-B, B + 1, dtype=np.int64)
    y = n0.copy()
    per = np.zeros(n0.shape, dtype=np.int64)  # least l<=LI with T^l n = n
    for l in range(1, LI + 1):
        y = TD_np(y, D)
        hit = (y == n0) & (per == 0)
        per[hit] = l
    for L in range(1, LI + 1):
        P = int(np.sum((per > 0) & (L % np.maximum(per, 1) == 0)))
        W = sum(c for dd, c in WORD[L]["all"].items() if D % dd == 0)
        ok_P &= P == W
        exact = n0[per == L]
        cyc = len(exact) // L
        direct_cyc[(D, L)] = cyc
        ok_cyc &= cyc == sum(NEW[L].get(dd, 0) for dd in range(1, D + 1) if D % dd == 0)
        newpts = [int(v) for v in exact if gcd(int(v), D) == 1]
        ok_new &= len(newpts) // L == NEW[L].get(D, 0)
        # inheritance + proof steps of Theorem 3(b)
        seen = set()
        for v in exact.tolist():
            if v in seen:
                continue
            orb = [v]
            for _ in range(L - 1):
                orb.append(TD_int(orb[-1], D))
            seen.update(orb)
            gg = gcd(D, *orb) if any(orb) else D
            if any(orb):
                dd = D // gg
                o2 = [u // gg for u in orb]   # should be a NEW cycle of T_dd
                ok_inh &= all(TD_int(o2[k], dd) == o2[(k + 1) % L] for k in range(L)) and gcd(dd, *o2) == 1
            if min(orb) > 0:
                ok_min &= min(orb) <= D / 4 * (1 + ML(L)) + 1e-9
            if min(orb) < 0 < max(orb):
                ok_mix &= any(0 < u and 4 * u < D and (u * D) % 3 == 1 for u in orb)
    del n0, y, per
check("R2a P_L(D) by direct iteration = #{w : d_w | D}  (D<=61, L<=7)", ok_P)
check("R2b cyc_L(D) by direct iteration = sum_{d|D} new_L(d)", ok_cyc)
check("R2c new cycles of T_D (gcd 1) by iteration = (1/L)#{w primitive : d_w = D}", ok_new)
check("R2d every cycle of T_D is (D/d) x a new cycle of T_d (Theorem 1(c))", ok_inh)
check("R2e positive cycles: min <= (D/4)(1+M_L); mixed cycles contain positive n<D/4 with digit 1", ok_min and ok_mix)

# ------------------------------------------------------------------ R3: counting identity, Theorem 2
ok = True
for L in range(1, LI + 1):
    lhs = sum(direct_cyc[(D, L)] for D in DS)
    rhs = sum(c * phi6(Fraction(61, dd)) for dd, c in NEW[L].items())
    ok &= lhs == rhs
check("R3a sum_{D<=61} cyc_L(D) (direct iteration) = sum_d new_L(d) phi6(61/d), L<=7", ok)
okb = all(abs(phi6(Fraction(k, 7)) - Fraction(k, 21)) <= Fraction(2, 3) for k in range(0, 5000))
check("R3b |phi6(Y) - Y/3| <= 2/3 on a grid of rational Y", okb)
ok = True; worst = 0.0
for L in range(1, 13):
    CycL = sum(mu(L // m) * 3 ** m for m in range(1, L + 1) if L % m == 0) // L
    ok &= sum(NEW[L].values()) == CycL
    for X in [1, 5, 7, 61, 100, 999, 10 ** 4, 12345, 10 ** 5, 10 ** 6, 10 ** 7]:
        tot = sum(c * phi6(Fraction(X, dd)) for dd, c in NEW[L].items())
        err = abs(tot - Fraction(X, 3) * Z[L])
        ok &= err <= Fraction(2, 3) * CycL
        worst = max(worst, float(err / CycL))
check("R3c Theorem 2: |sum_{D<=X} cyc_L(D) - X Z_L/3| <= (2/3) Cyc_L, L<=12, X<=10^7; total cycles = Cyc_L", ok,
      f"(worst ratio {worst:.3f})")

# ------------------------------------------------------------------ R4: Theorem 3(a)(b)
FAC = {}


def facN(L, e):
    k = (L, e)
    if k not in FAC:
        FAC[k] = factorize(3 ** L - 2 ** e)
    return FAC[k]


def nw(L, e):
    F = 2 * L - e
    return comb(L, F) * 2 ** (L - F) if 0 <= F <= L else 0


def nw_prim(L, e):
    s = 0
    for m in range(1, L + 1):
        if L % m == 0 and mu(L // m) and e % (L // m) == 0:
            s += mu(L // m) * nw(m, e // (L // m))
    return s


ok = True; okd = True
for L in range(1, 13):
    Zm = Fraction(sum(Fraction(nw_prim(L, e), abs(3 ** L - 2 ** e)) for e in range(L, 2 * L + 1)), L)
    div = set()
    for e in range(L, 2 * L + 1):
        div |= set(divisors(facN(L, e)))
    M = ML(L)
    U = len(div) * (1.75 + M / 2)
    ok &= Zm <= Z[L] <= U
    for dd, c in NEW[L].items():
        okd &= dd in div and c <= dd / 2 * (1 + M) + dd / 4 + 1
check("R4a Z^-_L <= Z_L <= U_L (L<=12)", ok)
check("R4b new_L(d) <= (d/2)(1+M_L)+d/4+1 and d in Div_L for every d with new_L(d)>0 (L<=12)", okd)
IL = {L: NEWS[L].get(1, 0) for L in WORD}
check("R4c integer cycles of T: I_1=3, I_2=I_5=I_12=2, I_L=0 otherwise (L<=15)",
      all(IL[L] == {1: 3, 2: 2, 5: 2, 12: 2}.get(L, 0) for L in WORD))

# ------------------------------------------------------------------ R5: Theorem 3(c), kappa
H = lambda f: -f * log2(f) - (1 - f) * log2(1 - f)
fstar = 2 - log2(3)
kappa = 1 - H(fstar)
check("R5a kappa = 1 - H(2 - log2 3) = 0.020930 (README/THEORY value)", close(kappa, 0.020930, 5e-7), f"({kappa:.7f})")
ok = True; mins = []
for L in range(10, 401):
    lg = []
    for e in range(L, 2 * L + 1):
        w = nw_prim(L, e)
        if w:
            lg.append(log(w) - log(abs(3 ** L - 2 ** e)))
    mx = max(lg)
    lZm = mx + log(sum(math.exp(x - mx) for x in lg)) - log(L)
    rhoL = max(3 ** L / abs(3 ** L - 2 ** e) for e in range(L, 2 * L + 1))
    up = (2 * (L + 1) + 4.3 * rhoL) * 2 ** (-kappa * L) / L
    lo = 2 ** (-kappa * L) / (4.3 * L * (L + 1)) - 2 * 3 ** (L / 2) * rhoL * 3.0 ** (-L) / L
    Zm_ = math.exp(lZm)
    ok &= lo <= Zm_ <= up
    mins.append((Zm_ / up, Zm_ / max(lo, 1e-300), L))
check("R5b Theorem 3(c) two-sided bound on Z^-_L for 10<=L<=400", ok,
      f"(max Z^-/upper {max(m[0] for m in mins):.3f})")

# ------------------------------------------------------------------ R6: tables 1-3, L <= 15
print("R6: tables", flush=True)
tab = open(HERE + "/out/tables.txt").read().splitlines()
t1 = {}; t2 = {}; t3 = {}
sec = 0
for line in tab:
    if line.startswith("# Table 1"): sec = 1
    elif line.startswith("# Table 2"): sec = 2
    elif line.startswith("# Table 3"): sec = 3
    elif line.startswith("union") or line.startswith("# Table 4"): sec = 0
    if line.startswith("#") or not line.strip() or not line.split()[0].isdigit():
        continue
    tk = line.replace("[", " ").replace("]", " ").replace("(", " ").replace(")", " ").replace("%", " ").split()
    if sec == 1: t1[int(tk[0])] = [float(x) for x in tk[1:9]]
    if sec == 2: t2[int(tk[0])] = (float(tk[2]), float(tk[4]), float(tk[7]))
    if sec == 3: t3[int(tk[0])] = (float(tk[1]), float(tk[5]), tk[7])


_FACMEMO = {}


def pfac(a):
    if a not in _FACMEMO:
        _FACMEMO[a] = factorize(a)
    return _FACMEMO[a]


_NM = {}


def nonmult(A):
    """exact density (Fraction) of integers NOT divisible by any element of A (elements prime to 6),
    among integers prime to 6.  Recursion on the valuation of one prime p (independent of the
    other primes): P(v_p(D) = k) = (1-1/p) p^-k, and given v_p(D) = k an element a with
    p^e || a divides D iff e <= k and a/p^e divides the p-free part.  Components with disjoint
    prime supports are independent (CRT), so their non-multiple densities multiply."""
    A = sorted(set(A))
    A = [a for i, a in enumerate(A) if not any(a % b == 0 for b in A[:i])]
    if not A:
        return Fraction(1)
    if A[0] == 1:
        return Fraction(0)
    key = tuple(A)
    if key in _NM:
        return _NM[key]
    # components
    par = {}

    def find(x):
        while par[x] != x:
            par[x] = par[par[x]]; x = par[x]
        return x
    for a in A:
        ps = list(pfac(a))
        for q in ps:
            par.setdefault(q, q)
        for q in ps[1:]:
            par[find(q)] = find(ps[0])
    comps = defaultdict(list)
    for a in A:
        comps[find(next(iter(pfac(a))))].append(a)
    if len(comps) > 1:
        res = Fraction(1)
        for c in comps.values():
            res *= nonmult(c)
    elif len(A) == 1:
        res = 1 - Fraction(1, A[0])
    else:
        cnt = Counter(q for a in A for q in pfac(a))
        p = max(cnt, key=lambda q: (cnt[q], -q))
        ev = {a: pfac(a).get(p, 0) for a in A}
        K = max(ev.values())
        res = Fraction(0)
        for k in range(K + 1):
            Ak = [a // p ** ev[a] for a in A if ev[a] <= k]
            wgt = (1 - Fraction(1, p)) / p ** k if k < K else Fraction(1, p ** K)
            res += wgt * nonmult(Ak)
    _NM[key] = res
    return res


def comp_density(A, lim=None):
    """density of multiples of A among integers prime to 6 (exact). Returns (float, True)."""
    return float(1 - nonmult(A)), True


ok1 = ok2 = ok3 = True
for L in range(1, LW + 1):
    a1 = NEWS[L].get(1, Fraction(0))
    amid = sum(c / dd for dd, c in NEWS[L].items() if dd > 1)
    abig = Z[L] - a1 - amid
    r = t1[L]
    ok1 &= close(Z[L], r[0], 6e-6) and close(a1, r[1], 6e-4) and close(amid, r[3], 6e-5) and close(abig, r[5], 6e-5)
    pw = S[L] - LZ[L]
    ok2 &= close(S[L], t2[L][0], 6e-5) and close(LZ[L], t2[L][1], 6e-5) and close(100 * pw / S[L], t2[L][2], 0.06)
    small = sorted(dd for dd, c in NEWS[L].items() if c)
    tail = Z[L] - sum(c / dd for dd, c in NEWS[L].items())
    lo, ex = comp_density(small) if small else (0.0, True)
    up = min(1.0, lo + float(tail)) if ex else None
    # printed values are rigorous one-sided bounds: printed lo <= exact, printed up >= mine
    this = ex and t3[L][0] <= lo + 1e-6 and up <= t3[L][1] + 1e-6 and close(lo, t3[L][0], 1e-5) and close(up, t3[L][1], 1e-5) and (str(small[0]) if small else "-") == t3[L][2]
    if not this:
        print(f"   Table 3 L={L}: mine lo={lo:.6f} up={up} min={small[:1]}; printed {t3[L]}")
    ok3 &= this
    if L <= 12:   # exact delta_L from the FULL set D_L
        full = sorted(NEW[L])
        dl, ex2 = comp_density(full, lim=10 ** 8)
        if ex2:
            ok3 &= t3[L][0] - 2e-6 <= dl <= t3[L][1] + 2e-6
            if L in (3, 4, 7, 9, 11):
                print(f"   exact delta_{L} = {dl:.6f}  (printed interval [{t3[L][0]}, {t3[L][1]}])")
check("R6a Table 1 (Z_L and its d=1 / 1<d<=1000 / d>1000 split) reproduced for L<=15", ok1)
check("R6b Table 2 (S_L, L Z_L, power share) reproduced for L<=15", ok2)
check("R6c Table 3 (delta_L lower/upper, min d) reproduced for L<=15 and exact delta_L (L<=12) inside", ok3)
# model column for d>1000 at L = 13 (Section 6 example 0.1239 vs 0.1240)
L = 13
mbig = Fraction(0)
for e in range(L, 2 * L + 1):
    f = facN(L, e); Nn = abs(3 ** L - 2 ** e); wp = nw_prim(L, e)
    for dd in divisors(f):
        if dd > 1000:
            mbig += Fraction(wp * totient(dd, f), Nn * dd * L)
check("R6d uniform model, d>1000 part at L=13 = 0.1240 (actual 0.1239)", close(mbig, 0.1240, 6e-5) and close(t1[13][5], 0.1239, 1e-9),
      f"(model {float(mbig):.5f})")
check("R6e Z_13 min denominator 827 => delta_13 >= 1/827 = 0.001209", min(dd for dd in NEWS[13]) == 827)

# ------------------------------------------------------------------ R7: lambda
print("R7: lambda", flush=True)
X = 10 ** 6
LMb = 25
lam_mine = {}
for L in range(1, LMb + 1):
    for e in range(L, 2 * L + 1):
        for dd in divisors(facN(L, e), bound=X):
            if dd not in lam_mine:
                lam_mine[dd] = L
lam_file = {}
with open(LAMFILE) as fh:
    for line in fh:
        t = line.split()
        lam_file[int(t[1])] = int(t[2])
check("R7a lam file covers every D<=10^6 prime to 6", len(lam_file) == phi6(X) and all(D % 2 and D % 3 for D in lam_file), f"({len(lam_file)} entries, phi6 = {phi6(X)})")
okl = all(lam_file.get(D) == l for D, l in lam_mine.items()) and \
      all(lam_mine.get(D) == l for D, l in lam_file.items() if 0 < l <= LMb)
check(f"R7b {{D<=10^6 : lambda(D)<=25}} from divisors of 3^L-2^E equals the lam file (both directions)", okl,
      f"({len(lam_mine)} values)")


def lam_brute(D, LM=5000):
    if D == 1:
        return 1
    pos = defaultdict(list)
    t = 1
    for e in range(0, 2 * LM + 1):
        pos[t].append(e)
        t = t * 2 % D
    t = 1
    for L in range(1, LM + 1):
        t = t * 3 % D
        for e in pos.get(t, ()):
            if L <= e <= 2 * L:
                return L
    return 0


samp = random.Random(7).sample([D for D in range(3001, X + 1, 2) if D % 3], 300)
check("R7c 300 random D in (3000,10^6]: brute-force lambda equals the lam file", all(lam_brute(D) == lam_file[D] for D in samp))
c1 = sum(1 for D, l in lam_mine.items() if 1 < D <= X and l <= 0.67 * log(D) * log(log(D)))
c2 = sum(1 for D, l in lam_mine.items() if 1 < D <= X and l <= log(D, 3))
c3 = sum(1 for D, l in lam_mine.items() if 1 < D <= X and l <= log(D, 4) + 1e-9)
check("R7d Theorem 6 data: #{1<D<=10^6: lambda<=0.67 lnD lnlnD} = 473, <= log_3 D: 26, <= log_4 D: 0",
      (c1, c2, c3) == (473, 26, 0), f"({c1}, {c2}, {c3}; max threshold {0.67 * log(X) * log(log(X)):.2f} < 25)")
cp = sum(1 for D, l in lam_mine.items() if D >= 5 and is_prime(D) and l <= D ** (1 / 3) / log(D))
check("R7e Theorem 7 data: no prime 5<=p<=10^6 has lambda(p) <= p^(1/3)/ln p", cp == 0)
ok = True
pi1000 = sum(1 for p in range(2, 1001) if is_prime(p))
for L1 in (8, 12, 16, 20, 25):
    cnt = sum(1 for D, l in lam_mine.items() if l <= L1 and is_prime(D))
    ok &= cnt <= pi1000 + log(4) / log(1000) * L1 * (L1 + 1) * (L1 + 2) / 3
    Delta = sum(len(divisors(facN(L, e))) for L in range(1, L1 + 1) for e in range(L, 2 * L + 1))
    ok &= sum(1 for D, l in lam_mine.items() if l <= L1) <= Delta
check("R7f Theorem 7(b) (X=10^6, Y=1000) and Theorem 5(b) size bound hold for L1 in {8,12,16,20,25}", ok)

# ------------------------------------------------------------------ R8: census
print("R8: census", flush=True)


def load_census(path, damage=False):
    rows = []
    for line in open(path):
        t = line.split()
        if t[0] in ("CYC", "MIX"):
            D, n, L, R, g = map(int, t[1:])
            rows.append((t[0], D, n, L, R, g))
    if damage:
        k = len(rows) // 2
        typ, D, n, L, R, g = rows[k]
        rows[k] = (typ, D, n + 2, L, R, g)
    return rows


def verify_census(rows):
    bad = 0
    for typ, D, n, L, R, g in rows:
        orb = [n]; rises = 0
        y = n
        for k in range(L):
            if (y * D) % 3:
                rises += 1
            y = TD_int(y, D)
            if k < L - 1 and y == n:
                bad += 1; break
            orb.append(y)
        orb.pop()
        if y != n or rises != R or gcd(D, *orb) != g:
            bad += 1; continue
        if typ == "CYC" and min(orb) <= 0 and n != 0:
            bad += 1
        if typ == "MIX" and not (min(orb) < 0 < max(orb)):
            bad += 1
    return bad


rows = load_census(CENSUS)
check("R8a every census line (4654) re-iterated: exact length L, R rises, gcd g, sign type", verify_census(rows) == 0 and len(rows) == 4654)
expect5 = {23: (0.6138, 170, [5, 7, 11, 19, 23, 25]), 30: (0.5885, 150, [5, 7, 11, 19, 25, 29]),
           50: (0.3786, 105, [7, 19, 25, 43, 49, 77]), 75: (0.2678, 59, [7, 43, 49, 79, 95, 97]),
           100: (0.0567, 30, [143, 199, 307, 383, 407, 409]), 150: (0.0213, 10, [143, 383, 467, 563, 601, 655])}
ok = True
for L0, (val, cnt, sm6) in expect5.items():
    den = sorted(set(D // g for typ, D, n, L, R, g in rows if L0 <= L <= 200))
    v, ex = comp_density(den)
    ok &= len(den) == cnt and den[:6] == sm6 and ex and v >= val
    print(f"   L0={L0}: {len(den)} denominators, density of multiples = {v:.5f} ({'exact' if ex else 'lower bound'})")
check("R8b Proposition 4.1 / Table 5: exact density of multiples >= each printed lower bound; counts and smallest elements", ok)
den23 = sorted(set(D // g for typ, D, n, L, R, g in rows if 23 <= L <= 200))
Xs = 3 * 10 ** 6
mk = np.zeros(Xs + 1, dtype=bool)
for a in den23:
    mk[a::a] = True
ar = np.arange(Xs + 1)
cop = (ar % 2 == 1) & (ar % 3 != 0)
sv = (mk & cop).sum() / cop.sum()
del mk, ar, cop
# finite-X excess of the sieve decays slowly (2.5e-3 at 3e6, 6e-4 at 3e7, <1e-4 at 2e8: referee runs)
check("R8b' sieve over D<=3*10^6 agrees with the exact L0=23 density to 3e-3", close(sv, comp_density(den23)[0], 3e-3), f"(sieve {sv:.5f})")
# bookkeeping for Section 6
Ds = [D for D in range(1, 1001) if D % 2 and D % 3]
wt = lambda typ: 2 if typ == "CYC" else 1
newc = Counter()
for typ, D, n, L, R, g in rows:
    if 23 <= L <= 200 and g == 1:
        newc[D] += wt(typ)
A = sum(newc[d] for D in Ds for d in Ds if D % d == 0)
zero = sum(1 for d in Ds if newc[d] == 0)
h1 = sum(nw(L, e) / abs(3 ** L - 2 ** e) / L for L in range(23, 201) for e in range(L, 2 * L + 1))
check("R8c Section 6 bookkeeping: total 1881, new 1099, 163 d with no new cycle in [23,200], h(1)=2.191, -729.8",
      (A, sum(newc.values()), zero) == (1881, 1099, 163) and close(h1, 2.191, 6e-4) and close(-h1 * 333, -729.8, 0.06),
      f"(h(1) = {h1:.4f})")
under = [851, 253, 299, 121, 671, 143, 187, 313]
check("R8d 7 of the 8 under-represented D are multiples of 11 or 23", sum(1 for D in under if D % 11 == 0 or D % 23 == 0) == 7)
pr = [p for p in range(5, 1001) if is_prime(p)]
newmin = {}
for typ, D, n, L, R, g in rows:
    if g == 1 and D > 1:
        newmin[D] = min(newmin.get(D, 10 ** 9), L)
has = sum(1 for p in pr if p in newmin); eq = sum(1 for p in pr if p in newmin and newmin[p] == lam_brute(p, 300))
check("R8e 106 primes p<=1000 with a new cycle of length<=200; 48 of them with shortest = lambda(p)", (has, eq) == (106, 48), f"({has}, {eq})")

# ------------------------------------------------------------------ R9: negative controls
neg = 0
# (i) counting identity with |N_w| in place of d_w must fail, while the true one holds
L = 6
Cw = np.zeros(1, dtype=np.int64); Ew = np.zeros(1, dtype=np.int64)
for j in range(L):
    Cw = np.concatenate([2 * Cw, 4 * Cw - 3 ** j, 4 * Cw + 3 ** j]); Ew = np.concatenate([Ew + 1, Ew + 2, Ew + 2])
Nw = 3 ** L - (np.int64(1) << Ew)
dw = np.abs(Nw) // np.gcd(Cw, Nw)
lhsP = sum(int(np.sum(D % dw == 0)) for D in DS)
rhs_bad = sum(phi6(Fraction(61, int(x))) for x in np.abs(Nw))
rhs_good = sum(phi6(Fraction(61, int(x))) for x in dw)
neg += (lhsP == rhs_good) and (lhsP != rhs_bad)
# (ii) damaged census line must be detected
neg += verify_census(load_census(CENSUS, damage=True)) > 0
# (iii) a wrong expected density must be rejected by the R8b comparator
den = sorted(set(D // g for typ, D, n, L, R, g in rows if 23 <= L <= 200))
v, ex = comp_density(den)
neg += not (close(v, 0.7138, 5e-5))
# (iv) comp_density against a brute count over a full period for random sets
okc = True
rr = random.Random(5)
pool = [x for x in range(5, 300) if x % 2 and x % 3]
for _ in range(20):
    S_ = rr.sample(pool, rr.randint(1, 4))
    M = 1
    for a in S_:
        M = M * a // gcd(M, a)
    if 6 * M > 3 * 10 ** 6:
        continue
    ar = np.arange(1, 6 * M + 1)
    cop = (ar % 2 == 1) & (ar % 3 != 0)
    mult = np.zeros(ar.shape, bool)
    for a in S_:
        mult |= ar % a == 0
    okc &= close(comp_density(S_)[0], (mult & cop).sum() / cop.sum(), 1e-12)
neg += okc
check("R9 negative controls (|N| for d_w, damaged census line, wrong density) detected; comp_density vs full-period count", neg == 4, f"({neg}/4)")

print(f"\n{len(FAILS)} failures; {time.time() - T0:.0f} s", flush=True)
for f in FAILS:
    print("  FAILED:", f)
sys.exit(1 if FAILS else 0)
