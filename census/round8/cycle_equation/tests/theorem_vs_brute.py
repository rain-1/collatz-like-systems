"""Test that can fail: every cycle found by brute force (no theory) with r runs and min n
must satisfy n <= N0_D(r) and period <= Lb(r, n)."""
import sys
sys.path.insert(0, '..'); sys.path.insert(0, '.')
from brute_check import search
from bounds import N0, lb_runs
from cf import convergents
conv = convergents(10**60)
R = 12
bad = 0
for D in [1, 5, 13, 23, 35, 49, 65, 77, 85, 91]:
    N = 400000 if D < 40 else 200000
    cyc = search(D, N, R)
    mx = 0
    for n, r, L in cyc:
        n0 = N0(r, conv, D)[0]
        lb = lb_runs(r, n, D)
        mx = max(mx, n / n0)
        if n > n0 or L > lb:
            bad += 1
            print("VIOLATION", D, n, r, L, n0, lb)
    print("D=%d searched min<=%d runs<=%d: %d cycles, max min/N0(r)=%.4f" % (D, N, R, len(cyc), mx))
print("violations:", bad)
sys.exit(1 if bad else 0)
