"""(G) test on all cycles of T_D, D <= 301, minimum in (D, 100 D], any number of runs."""
import re, math, sys
from math import gcd
sys.path.insert(0, '.')
from brute_check import TD
seen = {}
unres = 0
for line in open('siblings/smallmin.txt'):
    m = re.match(r'D=(\d+) CYCLE min=(\d+) period=(\d+)', line)
    if m:
        D, mn, L = map(int, m.groups())
        orb = [mn]; x = TD(mn, D)
        while x != mn: orb.append(x); x = TD(x, D)
        g = D
        for y in orb: g = gcd(g, y)
        key = (D // g, mn // g)
        seen[key] = L
    m = re.match(r'D=(\d+) unresolved=(\d+)', line)
    if m: unres += int(m.group(2))
rows = sorted(((L / math.log(A), Dd, A, L) for (Dd, A), L in seen.items() if A > 1), reverse=True)
print("distinct reduced cycles:", len(rows), " unresolved starts (step cap):", unres)
for x in rows[:10]: print("L/logA=%.3f D=%d A=%d L=%d" % x)
print("max period:", max(seen.values()))
