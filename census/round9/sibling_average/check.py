"""check.py -- exact checks of the finite statements in THEORY.md.  Exit 0 iff everything holds.

  K1  word enumeration (L <= 10, pure Python, independent of round 8's words.c): for every word,
      r_w = C_w/N_E is fixed by T^L and follows w (L <= 7: all words, exact Fractions); d_w | N_E;
      the SUMG and HIST records of the stored round-8 enumeration agree for L <= 10.
  K2  periodic points of T_D found WITHOUT words (minimum bound + iteration, crossing points for
      mixed-sign cycles; D <= 70, L <= 8) equal #{w : d_w | D}  (Theorem 1(a));
      the counting identity sum_{D<=X} P_L(D) = sum_w phi6(X/d_w) (Theorem 1(b)) and its
      cycle version for X = 70, and the error bound of Theorem 2 for X up to 10^6.
  K3  inheritance in the cycle census (D <= 1000, L <= 200): every cycle with g = gcd > 1 is
      g times a NEW cycle of T_{D/g}, and every new cycle of T_d appears, scaled, in T_D for
      every multiple D <= 1000 of d  (Theorem 1(c)).
  K4  density_of_multiples against a direct count over a full period, for random small sets.
  K5  lambda(D) from lam.c equals a brute-force evaluation for D <= 3000.
  K6  negative controls: the identity of K2 fails with d_w replaced by |N_E|; the census check
      of K3 fails if one scaled cycle is removed; lambda fails with E allowed in [0, 2L].
  K7  runs lam_stats.py and asym.py (each exits 1 on a violated inequality / identity).
"""
import sys, random, functools
print = functools.partial(print, flush=True)
import sys, subprocess, itertools
from fractions import Fraction
from math import gcd, log, isqrt
from collections import defaultdict
from common import *

fail = 0
def report(name, ok, extra=""):
    global fail
    print(f"{name}: {'OK' if ok else 'FAIL'} {extra}")
    if not ok:
        fail += 1

# ---------------- K1
LMAXW = 10
words = {}   # L -> list of (w, E, N, C, d)
for L in range(1, LMAXW + 1):
    lst = []
    for w in itertools.product((0, 1, 2), repeat=L):
        E, N, C = word_data(w)
        g = gcd(C, N)
        d = abs(N) // g
        lst.append((w, E, N, C, d))
    words[L] = lst
ok = True
for L in range(1, 8):
    for (w, E, N, C, d) in words[L]:
        x = Fraction(C, N)
        y = x
        for j in range(L):
            r = (y.numerator * pow(y.denominator, -1, 3)) % 3
            if r != w[j]:
                ok = False
            y = T(y)
        if y != x or x.denominator != d:
            ok = False
report("K1a r_w is fixed by T^L, follows w, has reduced denominator d_w (all words, L<=7)", ok)
ok = all(N % d == 0 for L in words for (w, E, N, C, d) in words[L])
report("K1b d_w divides N_E (all words, L<=10)", ok)
sumg, hist, ints = read_words()
ok = True
for L in range(1, LMAXW + 1):
    sg = defaultdict(int); nw = defaultdict(int); hs = defaultdict(int)
    for (w, E, N, C, d) in words[L]:
        sg[E] += gcd(C, N); nw[E] += 1
        if d <= 1000: hs[d] += 1
    for E in range(L, 2 * L + 1):
        if sumg[(L, E)] != (sg[E], nw[E]):
            ok = False
    for d in range(1, 1001):
        if hist.get((L, d), 0) != hs.get(d, 0):
            ok = False
report("K1c SUMG and HIST of the stored round-8 enumeration agree (L<=10)", ok)

# ---------------- K2
def TD(n, D):
    r = (n * D) % 3
    a, c = ((1, 0), (2, 1), (2, 3))[r]
    return (2 ** a) * (n - r * D) // 3 + c * D

def periodic_points(D, L):
    """all n in Z with T_D^L(n) = n, without using words."""
    pts = {0}
    bound = 0
    for l in range(1, L + 1):
        if L % l: continue
        ML = max(R / abs((l + R) * log(2) - l * log(3)) for R in range(1, l + 1))
        bound = max(bound, int(D / 4 * (1 + ML) * 1.000001) + 1)
    for n in range(1, bound + 1):
        orb = [n]
        y = n
        for j in range(L):
            y = TD(y, D)
            orb.append(y)
        if y != n:
            continue
        if min(orb) == n or (min(orb) < 0 and 4 * n < D):
            for v in orb:
                pts.add(v)
                pts.add(-v)   # oddness: T_D(-n) = -T_D(n)
    return pts

XK = 70
DsK = [D for D in range(1, XK + 1) if D % 2 and D % 3]
ok = True
for L in range(1, 9):
    for D in DsK:
        P = len(periodic_points(D, L))
        W = sum(1 for (w, E, N, C, d) in words[L] if D % d == 0)
        if P != W:
            ok = False
            print("   mismatch", D, L, P, W)
report(f"K2a P_L(D) = #{{w : d_w | D}} for D<={XK}, L<=8 (points found without words)", ok)
ok = True
for L in range(1, 9):
    lhs = sum(sum(1 for (w, E, N, C, d) in words[L] if D % d == 0) for D in DsK)
    rhs = sum(phi6(XK // d) for (w, E, N, C, d) in words[L])
    ok &= lhs == rhs
report("K2b counting identity sum_{D<=X} P_L(D) = sum_w phi6(X/d_w), X=70, L<=8", ok)
# cycle version and Theorem 2's error bound
def prim(w):
    L = len(w)
    return all(w != w[k:] + w[:k] for k in range(1, L) if L % k == 0)
ok = True; worst = 0.0
for L in range(1, LMAXW + 1):
    pw = [d for (w, E, N, C, d) in words[L] if prim(w)]
    ZL = Fraction(sum(Fraction(1, d) for d in pw), L)
    ncyc = len(pw) // L
    for X in (70, 1000, 10 ** 4, 10 ** 5, 10 ** 6):
        tot = Fraction(sum(phi6(X // d) for d in pw), L)   # = sum_{D<=X} #cycles of exact length L
        if X == 70:
            direct = 0
            for D in DsK:
                P = {l: sum(1 for (w, E, N, C, d) in words[l] if D % d == 0) for l in range(1, L + 1) if L % l == 0}
                direct += sum(mobius(L // l) * P[l] for l in P) // L
            ok &= direct == tot
        err = abs(tot - Fraction(X, 3) * ZL)
        ok &= err <= Fraction(2, 3) * ncyc
        worst = max(worst, float(err / ncyc) if ncyc else 0)
report("K2c Moebius cycle count and |sum_{D<=X} cyc_L(D) - X Z_L/3| <= (2/3) #cycles(L)  (L<=10)", ok, f"(max ratio {worst:.3f} of 1)")

# ---------------- K3
cyc, done = read_cycles()
lines = defaultdict(set)
for (D, n, L, R, g, w) in cyc:
    lines[D].add((n, L, R, g, w))
def census_ok(lines):
    for D in lines:
        for (n, L, R, g, w) in lines[D]:
            if g > 1 and (n // g, L, R, 1, w) not in lines[D // g]:
                return False
    for d in lines:
        for (n, L, R, g, w) in lines[d]:
            if g != 1: continue
            for D in range(2 * d, 1001, d):
                if D % 2 == 0 or D % 3 == 0: continue
                k = D // d
                if (n * k, L, R, k, w) not in lines[D]:
                    return False
    return True
report("K3 every cycle of T_D with g>1 is g x (new cycle of T_{D/g}), and new cycles propagate to all multiples", census_ok(lines))

# ---------------- K4
random.seed(1932)
ok = True
pool = [d for d in range(5, 200) if d % 2 and d % 3]
trial = 0
while trial < 25:
    A = random.sample(pool, random.randint(1, 5))
    M = 1
    for a in A: M = M * a // gcd(M, a)
    if M > 200000: continue
    trial += 1
    lo, hi = density_of_multiples(A)
    M6 = 6 * M
    cnt = sum(1 for n in range(1, M6 + 1) if n % 2 and n % 3 and any(n % a == 0 for a in A))
    exact = Fraction(cnt, phi6(M6))
    ok &= lo <= exact <= hi and hi - lo < Fraction(1, 10 ** 6)
report("K4 density of multiples (inclusion-exclusion) equals a count over a full period (25 random sets)", ok)

# ---------------- K5
lam = {}
for line in open("out/lam_D1e6_L5000.txt"):
    t = line.split(); lam[int(t[1])] = int(t[2])
def lam_brute(D, LM=400, Emin=lambda L: L):
    for L in range(1, LM + 1):
        t = pow(3, L, D)
        for E in range(Emin(L), 2 * L + 1):
            if pow(2, E, D) == t:
                return L
    return 0
ok = True
for D in range(1, 3001):
    if D % 2 and D % 3:
        b = lam_brute(D)
        if b != lam[D] and not (b == 0 and lam[D] > 400):
            ok = False; print("   lambda mismatch", D, b, lam[D])
report("K5 lambda(D) from lam.c equals brute force, D<=3000", ok)

# ---------------- K6 negative controls
neg = 0
L = 6
lhs = sum(sum(1 for (w, E, N, C, d) in words[L] if D % d == 0) for D in DsK)
rhs_bad = sum(phi6(XK // abs(N)) for (w, E, N, C, d) in words[L])
neg += lhs != rhs_bad
bad = {D: set(v) for D, v in lines.items()}
victim = next((D, x) for D in sorted(bad) for x in sorted(bad[D]) if x[3] > 1)
bad[victim[0]].discard(victim[1])
neg += not census_ok(bad)
diff = sum(1 for D in range(5, 400) if D % 2 and D % 3 and lam_brute(D, 60, lambda L: 0) != lam[D])
neg += diff > 0
report("K6 negative controls (gcd-free identity, damaged census, wrong E-range) are all detected", neg == 3, f"({neg}/3)")

# ---------------- K7
for script in (["lam_stats.py"], ["asym.py", "--quick"]):
    r = subprocess.run([sys.executable] + script, capture_output=True, text=True)
    report(f"K7 {' '.join(script)} exits 0", r.returncode == 0)
print("ALL OK" if fail == 0 else f"{fail} FAILURES")
sys.exit(1 if fail else 0)
