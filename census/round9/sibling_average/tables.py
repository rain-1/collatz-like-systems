"""Exact family averages for L <= 22 and their decomposition by reduced denominator.

Input: the complete word enumeration of round 8 (words.c, every word of length <= 22):
  SUMG L E g n : g = sum over the n words with E(w) = E of gcd(C_w, N_E)
  HIST L d c   : number c of words of length L (period dividing L) with reduced denominator d <= 1000
and the cycle census cyclesD (all cycles of T_D, D <= 1000, length <= 200).

Output (stdout, stored in out/tables.txt):
  * S_L = sum_w 1/d_w, L Z_L = sum_{m|L} mu(L/m) S_m, Z_L = lim average number of cycles of T_D of
    exact length L (Theorem 1/2), split into d = 1 (integer cycles of T), 1 < d <= 1000, d > 1000;
  * the uniform-numerator model for each part; Z^-_L (gcd-free lower bound = model for d = 1);
  * the density delta_L of D having a cycle of exact length L: rigorous bounds (Theorem 4);
  * union densities for L in [13,22], [23,200] (lower bound only), [13,200];
  * the inheritance decomposition of the round-8 deficit (Section 6 of THEORY.md).
"""
import sys
from fractions import Fraction
from math import gcd, log
from collections import defaultdict
from common import *

sumg, hist, ints = read_words()
LW = 22
S = {}
for L in range(1, LW + 1):
    S[L] = sum(Fraction(sumg[(L, E)][0], abs(3 ** L - 2 ** E)) for E in range(L, 2 * L + 1))
LZ = {L: sum(mobius(L // m) * S[m] for m in range(1, L + 1) if L % m == 0) for L in S}
Z = {L: LZ[L] / L for L in S}
# primitive counts by denominator d <= 1000
cprim = defaultdict(dict)
for L in range(1, LW + 1):
    ds = set(d for (l, d) in hist if l <= L)
    for d in ds:
        c = sum(mobius(L // m) * hist.get((m, d), 0) for m in range(1, L + 1) if L % m == 0)
        if c:
            cprim[L][d] = c
INTCYC = {1: 3, 2: 2, 5: 2, 12: 2}  # integer cycles of T of exact length L (0, +-1; +-(2 3); ...)
fac = {}
print("# Table 1. Exact family averages (limits over D) for L <= 22, and the uniform-numerator model")
print("# Z = lim_X avg_{D<=X} #cycles of T_D of exact length L;  parts by reduced denominator d")
print("#  L       Z_L   [d=1 actual  model]  [1<d<=1000 actual  model]  [d>1000 actual  model]   S_L/model_all")
rows = {}
for L in range(1, LW + 1):
    m1 = Fraction(0); mmid = Fraction(0); mbig = Fraction(0); mall_words = Fraction(0)
    for E in range(L, 2 * L + 1):
        N = 3 ** L - 2 ** E
        f = fac.setdefault(N, factor(N))
        wp = nwords_prim(L, E)
        # model: P(d_w = d) = phi(d)/|N| for d | N
        divs = [1]
        for p, k in f.items():
            divs = [x * p ** j for x in divs for j in range(k + 1)]
        for d in divs:
            ph = d
            for p in f:
                if d % p == 0:
                    ph = ph // p * (p - 1)
            w = Fraction(wp * ph, abs(N) * d * L)
            if d == 1: m1 += w
            elif d <= 1000: mmid += w
            else: mbig += w
        mall_words += Fraction(nwords(L, E)) * sigma_gcd(f) / abs(N)
    a1 = Fraction(cprim[L].get(1, 0), L)
    amid = sum(Fraction(c, L * d) for d, c in cprim[L].items() if d > 1)
    abig = Z[L] - a1 - amid
    assert a1 == INTCYC.get(L, 0), (L, a1)
    rows[L] = (a1, amid, abig, m1, mmid, mbig)
    print(f"{L:3d} {float(Z[L]):10.5f}   [{float(a1):6.3f} {float(m1):9.2e}]   [{float(amid):8.4f} {float(mmid):8.4f}]   [{float(abig):8.4f} {float(mbig):8.4f}]   {float(S[L] / mall_words):6.3f}")
tot = [sum(float(rows[L][i]) for L in range(13, 23)) for i in range(6)]
print(f"sum 13..22: d=1 {tot[0]:.3f} vs {tot[3]:.3f};  1<d<=1000 {tot[1]:.3f} vs {tot[4]:.3f};  d>1000 {tot[2]:.3f} vs {tot[5]:.3f}")
tot = [sum(float(rows[L][i]) for L in range(1, 23)) for i in range(6)]
print(f"sum 1..22:  d=1 {tot[0]:.3f} vs {tot[3]:.3f};  1<d<=1000 {tot[1]:.3f} vs {tot[4]:.3f};  d>1000 {tot[2]:.3f} vs {tot[5]:.3f}")

# power words: S_L = sum_{m | L} m Z_m
print("\n# Table 2. S_L = sum_{m|L} m Z_m: share of S_L carried by proper divisors m < L (power words)")
for L in range(1, LW + 1):
    pw = S[L] - LZ[L]
    print(f"{L:3d}  S_L {float(S[L]):9.4f}   L*Z_L {float(LZ[L]):9.4f}   powers {float(pw):8.4f}  ({float(pw / S[L]) * 100:5.1f}%)")

# densities
print("\n# Table 3. delta_L = density of D (among D prime to 6) such that T_D has a cycle of exact length L")
print("#  L   lower(d<=1000 exact incl-excl)   upper(sum_{d<=1000} 1/d + tail)   Z_L    min d")
dens_rows = {}
for L in range(1, LW + 1):
    small = sorted(cprim[L])
    tail = Z[L] - sum(Fraction(c, L * d) for d, c in cprim[L].items())
    lo, hi = density_of_multiples(small)
    up = min(sum(Fraction(1, d) for d in small), hi) + tail
    dens_rows[L] = (lo, hi, up, tail, small)
    print(f"{L:3d}   {float(lo):.6f}  (interval width {float(hi - lo):.1e})   {float(min(up, 1)):.6f}   {float(Z[L]):9.4f}   {small[0] if small else '-'}")
# unions
cyc, done = read_cycles()
def union_bounds(Ls):
    small = set()
    tails = Fraction(0)
    for L in Ls:
        if L <= LW:
            small |= set(cprim[L]); tails += dens_rows[L][3]
    lo, hi = density_of_multiples(sorted(small))
    return lo, min(Fraction(1), hi + tails)
lo, up = union_bounds(range(13, 23))
print(f"union L in [13,22]: {float(lo):.6f} <= density <= {float(up):.6f}")
small = sorted(set(D // g for (D, n, L, R, g, w) in cyc if 23 <= L <= 200))
lo2, hi2 = density_of_multiples(small)
print(f"union L in [23,200]: density >= {float(lo2):.6f} (from {len(small)} reduced denominators <= 1000, smallest {small[:8]}); upper bound OPEN")
s13 = set(small)
for L in range(13, 23): s13 |= set(cprim[L])
lo3, hi3 = density_of_multiples(sorted(s13))
print(f"union L in [13,200]: density >= {float(lo3):.6f}; upper bound OPEN")
# check the multiples density numerically (sieve) for the [13,22] lower set
Xs = 3 * 10 ** 6
sm = set()
for L in range(13, 23): sm |= set(cprim[L])
mark = bytearray(Xs + 1)
for d in sm:
    for k in range(d, Xs + 1, d): mark[k] = 1
cnt = sum(1 for D in range(1, Xs + 1) if D % 2 and D % 3 and mark[D]); nD = phi6(Xs)
print(f"sieve check: multiples of the d<=1000 set for [13,22] among D<={Xs}: {cnt / nD:.6f} (exact density {float(lo):.6f})")

# inheritance decomposition of the round-8 comparison (L in [23,200], D <= 1000)
print("\n# Table 4. Inheritance: the model E_D = sum_{d|D} h(d) with h(d) the model for NEW cycles of T_d;")
print("#          actual A_D = sum_{d|D} a(d).  Deficit sum_D (A_D - E_D) = sum_d (a(d) - h(d)) * #{D<=1000: d|D}")
Ds = [D for D in range(1, 1001) if D % 2 and D % 3]
newc = defaultdict(float)
for (D, n, L, R, g, w) in cyc:
    if 23 <= L <= 200 and g == 1: newc[D] += w
mu = {D: [(e, mobius(D // e)) for e in divisors_of(D) if mobius(D // e)] for D in Ds}
from math import comb as _c
h = defaultdict(float); EDtot = defaultdict(float)
for L in range(23, 201):
    for E in range(L, 2 * L + 1):
        N = 3 ** L - 2 ** E
        base = nwords(L, E) / abs(N) / L
        if base < 1e-13: continue
        gN = {D: gcd(N, D) for D in Ds}
        for D in Ds:
            h[D] += base * sum(m * gN[e] for e, m in mu[D])
            EDtot[D] += base * gN[D]
A = {D: sum(newc[d] for d in divisors_of(D) if d in newc) for D in Ds}
Hs = {D: sum(h[d] for d in divisors_of(D) if d % 2 and d % 3) for D in Ds}
err = max(abs(Hs[D] - EDtot[D]) for D in Ds)
print(f"identity E_D = sum_{{d|D}} h(d) holds to {err:.1e} (Moebius identity for gcd)")
totA = sum(A.values()); totE = sum(EDtot.values())
print(f"total actual {totA:.0f}, model {totE:.1f}, deficit {totA - totE:.1f}")
contrib = sorted(((newc[d] - h[d]) * sum(1 for D in Ds if D % d == 0), d) for d in Ds)
print("largest contributions to the deficit (d, a(d), h(d), #multiples, contribution):")
for c, d in contrib[:8]:
    print(f"   d={d:4d}  a={newc[d]:5.0f}  h={h[d]:7.3f}  mult={sum(1 for D in Ds if D % d == 0):4d}  {c:8.1f}")
print(f"   d=1 alone: {(newc[1] - h[1]) * len(Ds):.1f} of the deficit")
chiA = sum((A[D] - EDtot[D]) ** 2 / EDtot[D] for D in Ds)
chin = sum((newc[d] / 2 - h[d] / 2) ** 2 / (h[d] / 2) for d in Ds if h[d] > 0)
print(f"dispersion: sum (A_D-E_D)^2/E_D = {chiA:.1f} (round 8: 572); for NEW cycles counted in mirror pairs: {chin:.1f}; number of D = {len(Ds)}")
nn = sum(newc.values()); hn = sum(h.values())
print(f"new cycles: actual {nn:.0f}, model {hn:.1f}, ratio {nn / hn:.3f}")

# Table 5. Rigorous LOWER bounds for the density of D having a cycle of length in [L0, 200]
print("\n# Table 5. density of D with a cycle of length in [L0,200] >= density of multiples of the")
print("#          reduced denominators d <= 1000 of such cycles (PROVED lower bound; upper bound OPEN)")
for L0 in (23, 30, 50, 75, 100, 150, 200):
    sm = sorted(set(D // g for (D, n, L, R, g, w) in cyc if L0 <= L <= 200))
    lo_, hi_ = density_of_multiples(sm)
    print(f"  L0={L0:3d}: >= {float(lo_):.4f}   ({len(sm)} denominators, smallest {sm[:6]})")

# Table 6. how many d <= 1000 have no new cycle with 23 <= L <= 200: actual vs Poisson(mirror pairs)
from math import exp
zero_act = sum(1 for d in Ds if newc[d] == 0)
zero_mod = sum(exp(-h[d] / 2) for d in Ds)
print(f"\n# Table 6. d <= 1000 (prime to 6) with no new cycle of length in [23,200]: actual {zero_act}, model (Poisson in mirror pairs) {zero_mod:.1f}")
