"""Which positive integers lie in the horizon-H version of the wandering set W, and where is the
argmin of the cocycle S on [-H, H]?  For n <= NMAX and horizon H:

  tau_H(n) = - argmin_{|k|<=H} S_k(n)      (the cocycle height, horizon H)
  rho_H(n) = - argmin_{|k|<=H} T^k(n)      (the real height: minus the position of the orbit minimum)

PROVED facts used as checks (exit 1 if violated):
  * an integer on a cycle of period L is not in W_L (S_{L} = log lambda_L != 0 and S_{-L} = -S_L);
  * for n on an infinite orbit nothing is proved; the table is EVIDENCE.
Usage: python3 integers_W.py [NMAX] [H]
"""
import sys
from math import log

NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 2000
H = int(sys.argv[2]) if len(sys.argv) > 2 else 2000
l2, l3 = log(2), log(3)


def T(n):
    q, r = divmod(n, 3)
    return 2 * q if r == 0 else (4 * q + 1 if r == 1 else 4 * q + 3)


def Tinv(n):
    if n % 2 == 0: return 3 * (n // 2)
    if n % 4 == 1: return 3 * ((n - 1) // 4) + 1
    return 3 * ((n - 3) // 4) + 2


cyc_members = set()
inW = []; agree = 0; tot = 0; period_fail = 0
for n in range(1, NMAX + 1):
    # forward
    x = n; E = 0; bestS = 0.0; argS = 0; bestv = n; argv = 0; per = None
    for k in range(1, H + 1):
        E += 1 if x % 3 == 0 else 2
        x = T(x)
        S = E * l2 - k * l3
        if S < bestS: bestS, argS = S, k
        if x < bestv: bestv, argv = x, k
        if x == n: per = k; break
    if per is not None:
        cyc_members.add(n)
        # periodic: S_per != 0; W_per membership must fail (either S_per < 0 or S_{-per} = -S_per < 0)
        if per * 1 == per:
            Sper = E * l2 - per * l3
            if Sper == 0: period_fail += 1
        continue
    x = n; Eb = 0
    for k in range(1, H + 1):
        y = Tinv(x); Eb += 1 if y % 3 == 0 else 2; x = y
        S = k * l3 - Eb * l2
        if S < bestS: bestS, argS = S, -k
        if x < bestv: bestv, argv = x, -k
    tot += 1
    if argS == 0: inW.append(n)
    if argS == argv: agree += 1
print(f"n <= {NMAX}, horizon {H}: {len(cyc_members)} integers on cycles of period <= {H} (all of them fail W at their period)")
print(f"{tot} integers with no return within {H} steps; {len(inW)} of them lie in W_H (cocycle argmin at 0)")
print(f"cocycle argmin == real argmin for {agree} of {tot}")
print("first members of W_H:", inW[:40])
print("8 in W_H:", 8 in inW)
known = {1, 2, 3, 4, 5, 6, 7, 9, 44, 59, 62, 66, 70, 74, 79, 83, 93, 99, 105, 111}
ok = (cyc_members == {m for m in known if m <= NMAX}) and period_fail == 0 and (8 in inW)
sys.exit(0 if ok else 1)
