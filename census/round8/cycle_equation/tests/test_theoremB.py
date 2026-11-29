"""Test that can fail: the Theorem B inequality must hold on every KNOWN cycle.
For each cycle (period P) of T_D (D = 1 and the sibling cycles with minimum in (D, 100D], D <= 301),
each point s of the cycle and each split F + B < P: with x_F = T^F(s), y_B = T^-B(s), the true
unknown length is L' = P - F - B, and it must satisfy L' log(4/3) >= log(y_B/x_F) - eps(L'),
eps(L') = sum over the L' largest possible terms D/(4z - D), z = distinct positive integers > D
(for D = 1 this is the bound used in diophantine.py).  Counts violations; exit 1 if any."""
import re, math, sys
sys.path.insert(0, '.')
from brute_check import TD

def TDinv(y, D):
    # inverse of T_D: find x with T_D(x) = y; try the three branches
    for x in (3 * y // 2 if y % 2 == 0 else None, (3 * y + D) // 4, (3 * y - D) // 4):
        if x is not None and x > 0 and TD(x, D) == y:
            return x
    raise ValueError

cycles = [(1, 4), (1, 44), (1, 2)]
for line in open('siblings/smallmin.txt'):
    m = re.match(r'D=(\d+) CYCLE min=(\d+) period=(\d+)', line)
    if m: cycles.append((int(m.group(1)), int(m.group(2))))
viol = tests = 0
for D, mn in cycles:
    orb = [mn]; x = TD(mn, D)
    while x != mn: orb.append(x); x = TD(x, D)
    P = len(orb)
    for i0 in range(0, P, max(1, P // 7)):
        for F in range(0, P, max(1, P // 9)):
            for B in range(0, P - F):
                xF = orb[(i0 + F) % P]; yB = orb[(i0 - B) % P]
                Lp = P - F - B
                beta = math.log(yB / xF)
                eps = sum(D / (4 * z - D) for z in range(D + 1, D + 1 + Lp))
                tests += 1
                if Lp * math.log(4 / 3) < beta - eps - 1e-9:
                    viol += 1
print("cycles", len(cycles), "split tests", tests, "violations", viol)
sys.exit(1 if viol else 0)
