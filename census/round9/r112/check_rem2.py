"""Recompute sampled REM2 entries exactly (decimal, ceiling rounding) and require the C table
(long double with 1e-12 inflation) to be at least as large.  Exit 0 on success."""
import sys
from decimal import Decimal, localcontext, ROUND_CEILING
from bounds import TH_LO, TH_HI
bad = 0
rows = [tuple(map(int, l.split())) for l in open(sys.argv[1] if len(sys.argv) > 1 else "rem2_sample.txt")]
with localcontext() as c:
    c.prec = 60; c.rounding = ROUND_CEILING
    CAPU = Decimal(10) ** 18
    for rho, bx, bn, val in rows:
        uF = [Decimal(bx)]; uB = [Decimal(bn)]
        for i in range(rho):
            u = uF[-1]; uF.append(min(CAPU, u + int(u / TH_LO) * (2 - TH_LO)))
            u = uB[-1]; uB.append(min(CAPU, u + int(u) * (TH_HI - 1)))
        best = 0
        for rp in range(1, rho + 1):
            tot = sum(int(min(uF[i], uB[rp - i]) / TH_LO) for i in range(rp))
            best = max(best, min(tot, 4 * 10**18))
        if val < best:
            bad += 1; print("BAD", rho, bx, bn, val, best)
print("sampled", len(rows), "bad", bad)
sys.exit(1 if bad else 0)
