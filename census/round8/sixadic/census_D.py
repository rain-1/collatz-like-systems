"""Cycle census of the sibling maps T_D(n) = D*T(n/D), D <= DMAX prime to 6, and a test of the
counting heuristic (H) with the gcd correction:

  E_D(L) = (1/L) * sum_F binom(L,F) 2^{L-F} gcd(N_F, D) / |N_F|,   N_F = 3^L - 2^{2L-F},

the expected number of cycles (both signs) of length L if each word's numerator C_w were uniform
modulo N_F (a word gives a point of (1/D)Z iff N_F / gcd(N_F, D) divides C_w).  Positive cycles are
exactly half of the nonzero cycles (T is odd), so the positive expectation is E_D(L)/2.

Inputs: out/cyclesD_L200_D1000.txt (cyclesD.c: complete list of positive cycles of period <= 200)
        out/words_L22_D1000.txt   (words.c: every word of length <= 22 and its reduced denominator)
Checks (exit 1 on failure):
  * for every D and every L <= 22, the number of positive cycles of T_D of length L from cyclesD
    equals the number derived from the word enumeration by Moebius inversion (two independent
    methods: minimum bound + iteration, versus enumeration of all 3^L words);
  * the integer cycles of T (D = 1) of length <= 22 are exactly the known ones.
Prints the comparison of actual and expected counts, in aggregate and for the extreme D.
"""
import sys
from math import comb, log
from collections import defaultdict

DMAX = 1000
cyc = defaultdict(list)
done = set()
for line in open("out/cyclesD_L200_D1000.txt"):
    t = line.split()
    if t[0] in ("CYC", "MIX"):
        # a CYC line is a positive cycle (its mirror image is a negative cycle, counted with weight 2);
        # a MIX line is one cycle with elements of both signs
        cyc[int(t[1])].append((int(t[2]), int(t[3]), int(t[4]), int(t[5]), 2 if t[0] == "CYC" else 1))
    elif t[0] == "DONE": done.add(int(t[1]))
Ds = [D for D in range(1, DMAX + 1) if D % 2 and D % 3]
assert set(Ds) == done, "cyclesD run incomplete"

hist = defaultdict(lambda: [0, 0])
sumg = {}
ints = set()
for line in open("out/words_L22_D1000.txt"):
    t = line.split()
    if t[0] == "HIST": hist[(int(t[1]), int(t[2]))] = [int(t[3]), int(t[4])]
    elif t[0] == "SUMG": sumg[(int(t[1]), int(t[2]))] = (int(t[3]), int(t[4]))
    elif t[0] == "INT": ints.add((int(t[1]), int(t[2])))
    elif t[0] == "RET": print("RETURN OF 8 FOUND IN WORDS", t); sys.exit(2)
LW = 22


def mobius(n):
    res, p, m = 1, 2, n
    while p * p <= m:
        if m % p == 0:
            m //= p
            if m % p == 0: return 0
            res = -res
        p += 1
    return -res if m > 1 else res


divs = {D: [d for d in range(1, D + 1) if D % d == 0] for D in Ds}
fail = 0
# nonzero words with d | D, of length L (all words, primitive or not); r_w = 0 is the word 0^L
def Wpos(L, D):
    s = sum(hist[(L, d)][0] + hist[(L, d)][1] for d in divs[D])
    return s - 1  # remove r_w = 0 (counted in the positive column with d = 1)
for D in Ds:
    for L in range(1, LW + 1):
        P = sum(mobius(L // m) * Wpos(m, D) for m in range(1, L + 1) if L % m == 0)
        assert P % L == 0, (D, L, P)
        actual = sum(c[4] for c in cyc[D] if c[1] == L)
        if P // L != actual:
            fail += 1
            if fail < 10: print("MISMATCH", D, L, P // L, actual)
print("cross-check cyclesD vs word enumeration for all D<=%d, L<=%d:" % (DMAX, LW), "OK" if fail == 0 else f"{fail} mismatches")
known = {1, 2, 3, 4, 5, 6, 7, 9, 44, 59, 62, 66, 70, 74, 79, 83, 93, 99, 105, 111}
vals = {abs(r) for (L, r) in ints}
ok_int = vals == known | {0}
print("integer periodic points of T with period <= 22: |values| =", sorted(vals), "OK" if ok_int else "UNEXPECTED")
if not ok_int: fail += 1

# exact average over D of the number of periodic points of period dividing L, vs heuristic
print("\n# exact average over D (prime to 6) of #points of (1/D)Z with period | L  vs  uniform-numerator heuristic")
print("# L  exact=sum_w 1/d_w   heuristic=sum_F binom*2^(L-F)*sigma(N)/|N|, sigma(N)=sum_{e|N} phi(e)/e")


def factor(n):
    n = abs(n); f = {}; p = 2
    while p * p <= n:
        while n % p == 0: f[p] = f.get(p, 0) + 1; n //= p
        p += 1
    if n > 1: f[n] = f.get(n, 0) + 1
    return f


def sigma(N):
    s = 1.0
    for p, k in factor(N).items():
        # sum_{j=0..k} phi(p^j)/p^j = 1 + k(1 - 1/p)
        s *= 1 + k * (1 - 1 / p)
    return s


for L in range(1, LW + 1):
    ex = 0.0; he = 0.0
    for E in range(L, 2 * L + 1):
        N = 3 ** L - 2 ** E; F = 2 * L - E
        g, nw = sumg[(L, E)]
        assert nw == comb(L, F) * 2 ** (L - F)
        ex += g / abs(N)
        he += nw * sigma(N) / abs(N)
    print(f"{L:3d} {ex:12.5f} {he:12.5f}  ratio {ex / he:6.3f}")

# per-D comparison for 23 <= L <= 200 (beyond the word range), positive cycles
from math import gcd
_pre = {}
def EDL(D, L):
    if L not in _pre:
        _pre[L] = [(comb(L, F) * 2 ** (L - F) / abs(3 ** L - 2 ** (2 * L - F)), 3 ** L - 2 ** (2 * L - F)) for F in range(L + 1)]
    return sum(w * gcd(N, D) for w, N in _pre[L]) / L


import math
print("\n# nonzero cycles of T_D (positive, negative and mixed) with 23 <= L <= 200: actual vs heuristic E_D (sum over D)")
LA, LB = 23, 200
tot_a = 0; tot_h = 0.0; rows = []
for D in Ds:
    a = sum(c[4] for c in cyc[D] if LA <= c[1] <= LB)
    h = sum(EDL(D, L) for L in range(LA, LB + 1))
    tot_a += a; tot_h += h; rows.append((D, a, h))
print(f"total over {len(Ds)} values of D: actual {tot_a}, expected {tot_h:.1f}")
# dispersion: Poisson log-likelihood ratio style summary
chi = sum((a - h) ** 2 / h for D, a, h in rows if h > 0)
print(f"sum (a-h)^2/h over D = {chi:.1f}  (Poisson expectation ~ number of D = {len(Ds)})")
big = sorted(rows, key=lambda r: -r[1])[:10]
print("largest actual counts (D, actual, expected):", [(D, a, round(h, 1)) for D, a, h in big])
dev = sorted(rows, key=lambda r: -(r[1] - r[2]) / math.sqrt(r[2] + 1))[:8]
print("most over-represented:", [(D, a, round(h, 2)) for D, a, h in dev])
dev = sorted(rows, key=lambda r: (r[1] - r[2]) / math.sqrt(r[2] + 1))[:8]
print("most under-represented:", [(D, a, round(h, 2)) for D, a, h in dev])
# same for 1 <= L <= 22 (exact enumeration range)
tot_a2 = sum(c[4] for D in Ds for c in cyc[D] if 3 <= c[1] <= 22)
tot_h2 = sum(EDL(D, L) for D in Ds for L in range(3, 23))
print(f"3<=L<=22: actual {tot_a2}, expected {tot_h2:.1f}")
# D = 1 alone, beyond L = 12
h1 = sum(EDL(1, L) for L in range(13, 201))
print(f"T itself, 13 <= L <= 200: actual {sum(c[4] for c in cyc[1] if c[1] >= 13)}, expected cycles (both signs) {h1:.3f}")
mixed = sum(1 for D in Ds for c in cyc[D] if c[4] == 1)
print(f"cycles with elements of both signs, all D, L<=200: {mixed}")
# REFEREE1 (F): the T_5137, L = 53 figure quoted in README item 16, from the stored run
# out/cyclesD_L53_D5137.txt (./cyclesD 53 5137 5137, 4 s)
try:
    p53 = m53 = 0; tr = False
    for line in open("out/cyclesD_L53_D5137.txt"):
        t = line.split()
        if t[0] == "CYC" and int(t[3]) == 53: p53 += 1
        elif t[0] == "MIX" and int(t[3]) == 53: m53 += 1
        elif t[0] == "WARNING": tr = True
    print(f"T_5137, L = 53: actual {2 * p53 + m53} (positive {p53}, mixed {m53}), expected {EDL(5137, 53):.1f}" + ("  TRUNCATED" if tr else ""))
    if tr: fail += 1
except FileNotFoundError:
    print("T_5137 run not stored"); fail += 1
for line in open("out/cyclesD_L200_D1000.txt"):
    if line.startswith("WARNING"): print("stored census truncated:", line.strip()); fail += 1
sys.exit(0 if fail == 0 else 1)
