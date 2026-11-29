"""Test of inequality (G): for a rational T-cycle of period L whose points are a_i/D in lowest
terms (common reduced denominator D), the integer A = D * min_i x_i = min_i a_i satisfies
L <= kappa * log A.  Reports L / log A over (a) the known integer cycles, (b) all cycles of T_D
found by the run enumeration (D <= 97, <= 20 runs, minimum > D), reduced to lowest terms."""
import re, math, sys
from math import gcd
sys.path.insert(0, '.')
from brute_check import TD
rows = []
for line in open('siblings/cycles_R20.txt'):
    m = re.match(r'D=(\d+) CYCLE min=(\d+) runs=(\d+) period=(\d+)', line)
    if m:
        D, mn, r, L = map(int, m.groups())
        orb = [mn]
        x = TD(mn, D)
        while x != mn:
            orb.append(x); x = TD(x, D)
        assert len(orb) == L
        g = D
        for y in orb: g = gcd(g, y)
        A = mn // g; Dred = D // g
        rows.append((L / math.log(A) if A > 1 else float('inf'), Dred, A, L, r))
for A, L in ((2, 2), (4, 5), (44, 12)):
    rows.append((L / math.log(A), 1, A, L, 0))
rows = sorted(set(rows), reverse=True)
print("distinct reduced cycles:", len(rows))
for x in rows[:12]:
    print("L/logA=%.3f  D=%d A=%d L=%d runs=%d" % x)
