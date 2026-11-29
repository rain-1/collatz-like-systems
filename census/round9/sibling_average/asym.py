"""Asymptotics in L of the two-sided bounds of Theorem 3.

Lower side: Z^-_L = (1/L) sum_E Wprim(L,E)/|N_E|  (gcd-free part; equals the uniform-numerator
model's prediction for INTEGER cycles of T of length L).  Printed for L <= 3000 with
 -log2(Z^-_L)/L (tends to kappa = 1 - H(2 - log2 3) = 0.020935...) and the resonance factor
 rho_L = 3^L / min_E |N_E|.
Upper side: Z_L <= U_L := |Div_L| (7/4 + M_L/2),  Div_L = all divisors of the numbers |N_E|,
M_L = max_{1<=R<=L} R / |(L+R) ln 2 - L ln 3|.  Computed (factoring with coreutils `factor`) for
L <= 40 and compared with the exact Z_L for L <= 22.  Exit 1 if Z_L > U_L or Z_L < Z^-_L.
"""
import sys
from math import log, log2, comb
from fractions import Fraction
from common import *

H = lambda f: -f * log2(f) - (1 - f) * log2(1 - f)
kappa = 1 - H(2 - log2(3))
print(f"kappa = 1 - H(2 - log2 3) = {kappa:.6f}")
fail = 0
QUICK = '--quick' in sys.argv


def zminus(L):
    tot = 0.0
    logs = []
    for E in range(L, 2 * L + 1):
        wp = nwords_prim(L, E) if L <= 200 else nwords(L, E)
        if wp == 0:
            continue
        N = abs(3 ** L - 2 ** E)
        logs.append(log(wp) - log(N))
    m = max(logs)
    tot = sum(2.718281828459045 ** (x - m) for x in logs)
    return m + log(tot) - log(L)  # natural log of Z^-_L


print("#    L     Z^-_L       -log2(Z^-)/L   log2(rho_L)")
conv = []
for L in list(range(1, 41)) + ([] if QUICK else [53, 100, 200, 306, 500, 665, 1000, 1500, 2000, 2513, 3000]):
    lz = zminus(L)
    rho = max(3 ** L / abs(3 ** L - 2 ** E) for E in range(L, 2 * L + 1))
    print(f"{L:6d}  {2.718281828459045 ** lz if lz > -700 else 0:11.4e}   {-lz / log(2) / L:10.5f}   {log2(rho):8.3f}")
# averaged decay: least-squares slope of log2 Z^- over L in [1000, 3000]
xs = [] if QUICK else list(range(1000, 3001, 50))
ys = [zminus(L) / log(2) for L in xs]
n = max(len(xs), 1); mx = sum(xs) / n; my = sum(ys) / n
slope = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs) if xs else float('nan')
print(f"least-squares slope of log2 Z^-_L on [1000,3000]: {slope:.5f}  (-kappa = {-kappa:.5f})")
tail = sum(2.718281828459045 ** zminus(L) for L in range(13, 201 if QUICK else 3001))
print(f"sum_{{13<=L<=3000}} Z^-_L = {tail:.4f}  (the uniform model's expected number of integer cycles of T, both signs, length >= 13)")

# upper bound U_L and comparison with exact Z_L
sumg, hist, ints = read_words()
S = {L: sum(Fraction(sumg[(L, E)][0], abs(3 ** L - 2 ** E)) for E in range(L, 2 * L + 1)) for L in range(1, 23)}
Z = {L: sum(mobius(L // m) * S[m] for m in range(1, L + 1) if L % m == 0) / L for L in S}
print("\n#  L   Z^-_L      Z_L (exact)    U_L = |Div_L|(7/4+M_L/2)   |Div_L|   M_L")
for L in range(1, 23 if QUICK else 41):
    divs = set()
    for E in range(L, 2 * L + 1):
        f = factor(3 ** L - 2 ** E)
        dv = [1]
        for p, k in f.items():
            dv = [x * p ** j for x in dv for j in range(k + 1)]
        divs |= set(dv)
    ML = max(R / abs((L + R) * log(2) - L * log(3)) for R in range(1, L + 1))
    U = len(divs) * (1.75 + ML / 2)
    zm = 2.718281828459045 ** zminus(L)
    zs = f"{float(Z[L]):12.5f}" if L in Z else "           -"
    if L in Z and not (zm <= float(Z[L]) * (1 + 1e-12) and float(Z[L]) <= U):
        fail += 1; zs += "  VIOLATION"
    print(f"{L:3d}  {zm:9.3e}  {zs}   {U:14.1f}   {len(divs):7d}  {ML:9.2f}")
sys.exit(1 if fail else 0)
