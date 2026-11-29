"""Theorem B: a lower bound on the unknown part of a cycle through 8 from the closing identity.

Suppose 8 has period L = F + B + L' (L' >= 1 by Theorem C).  The unknown path
z_0 = x_F = T^F(8), z_1, ..., z_{L'} = y_B = T^{-B}(8) satisfies exactly
    beta := log(y_B / x_F) = L' log(4/3) - F' log 2 + S,   F' = number of falls on the path >= 0,
    S = sum over rises z_i of log(1 +- 1/(4 z_i)),  |S| <= sum_{rises} 1/(4 z_i - 1).
The z_i (0 <= i < L') are distinct positive integers, so
    |S| <= 1/(4 x_F - 1) + sum_{z=1}^{L'} 1/(4z - 1) <= 2^-(bits(x_F)-1) + 1/3 + (1/4) ln((4L'-1)/3).
Hence L' log(4/3) >= beta - |S|, which gives L' >= L'_min below.

usage: diophantine.py FWD.raw BWD.raw
exits 0 if the bound was computed and verified with decimal arithmetic (80 digits, outward rounding
margins 1e-60), 1 otherwise.
"""
import sys
from decimal import Decimal, getcontext

getcontext().prec = 80


def read_raw(path):
    b = open(path, "rb").read()
    size = int.from_bytes(b[:4], "big", signed=True)
    assert size > 0
    return int.from_bytes(b[4:4 + size], "big")


def ln_bounds(x):
    """(lo, hi) with lo <= ln x <= hi for a big positive integer x."""
    nb = x.bit_length()
    sh = max(0, nb - 300)
    top = x >> sh
    e = Decimal(10) ** -60
    lo = Decimal(top).ln() + sh * Decimal(2).ln()
    hi = Decimal(top + 1).ln() + sh * Decimal(2).ln()
    return lo - e, hi + e


xF = read_raw(sys.argv[1])
yB = read_raw(sys.argv[2])
beta_lo = ln_bounds(yB)[0] - ln_bounds(xF)[1]
l43_hi = (Decimal(4) / 3).ln() + Decimal(10) ** -60


def eps(Lp):
    """upper bound for |S| on a path of Lp steps (Lp >= 1)."""
    return (Decimal(1) / 3 + (Decimal(4 * Lp - 1) / 3).ln() / 4
            + Decimal(2) ** (-(xF.bit_length() - 1)) + Decimal(10) ** -60)


def ok(Lp):
    return Lp * l43_hi >= beta_lo - eps(Lp)


# ok() is monotone (the left side grows linearly, eps only logarithmically)
hi = 1
while not ok(hi):
    hi *= 2
lo = 1
while lo < hi:
    mid = (lo + hi) // 2
    if ok(mid):
        hi = mid
    else:
        lo = mid + 1
Lmin = lo
good = ok(Lmin) and (Lmin == 1 or not ok(Lmin - 1))
print("bits x_F = %d, bits y_B = %d" % (xF.bit_length(), yB.bit_length()))
print("beta = log(y_B/x_F) >= %.9f" % float(beta_lo))
print("L'_min = %d  (eps(L'_min) = %.4f)" % (Lmin, float(eps(Lmin))))
sys.exit(0 if good else 1)
