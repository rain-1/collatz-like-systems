"""Maps used by the search, as exact affine branch lists.

A map is given by a modulus P and, for each residue r mod P, a triple (a, b, c)
meaning n -> (a*n + b)/c for n = r (mod P), n >= 1.  It is converted to
branches (u, r0, v, s): x = u*q + r0  ->  y = v*q + s  for all q >= 0, with
u = P, v = a*P/c and s >= 0.  Small inputs where the shifted branch would need
a negative constant are listed as `points` (pairs (x, y)) and checked directly.
`step` is computed from the branches; `ref` is an independent step function
written from the rule text (cross-checked in check.py).
"""
from fractions import Fraction


class Map:
    def __init__(self, name, P, rules, seed, ref, note=""):
        self.name, self.P, self.rules, self.seed, self.ref, self.note = name, P, rules, seed, ref, note
        self.branches, self.points = [], []
        for r in range(P):
            a, b, c = rules[r]
            r0 = r if r >= 1 else P
            while True:
                num_v, num_s = a * P, a * r0 + b
                assert num_v % c == 0 and num_s % c == 0, (name, r, r0)
                v, s = num_v // c, num_s // c
                if s >= 0 and v > 0:
                    break
                self.points.append((r0, s))     # (a r0 + b)/c, may be <= 0 -> invalid map
                r0 += P
            self.branches.append((P, r0, v, s))
        for x, y in self.points:
            assert y >= 1, (name, x, y)

    def step(self, n):
        a, b, c = self.rules[n % self.P]
        m, rem = divmod(a * n + b, c)
        assert rem == 0 and m >= 1, (self.name, n)
        return m


def from_function(name, P, f, seed, note=""):
    """Recover (a,b,c) per class from an affine-on-classes step function f."""
    rules = []
    for r in range(P):
        n1 = r if r >= 1 else P
        n1 += 2 * P            # avoid small exceptional inputs
        n2 = n1 + P
        slope = Fraction(f(n2) - f(n1), P)
        off = f(n1) - slope * n1
        c = (slope.denominator * off.denominator) // __import__("math").gcd(slope.denominator, off.denominator)
        rules.append((int(slope * c), int(off * c), c))
    return Map(name, P, rules, seed, f, note)


# ---------------------------------------------------------------- the 1932 map
def T_ref(n):
    q, r = divmod(n, 3)
    return (2 * q, 4 * q + 1, 4 * q + 3)[r]


def T_inv(n):
    if n % 2 == 0:
        return 3 * n // 2
    if n % 4 == 1:
        return (3 * n + 1) // 4
    return (3 * n - 1) // 4


T = Map("T1932", 3, [(2, 0, 3), (4, -1, 3), (4, 1, 3)], 8, T_ref,
        "Collatz 1932 permutation, seed 8 (OPEN)")


# ------------------------------------------- perm_swap S: 8 lies on a cycle
def S_ref(n):
    q, r = divmod(n, 3)
    return (2 * q, 4 * q + 3, 4 * q + 1)[r]


SWAP = Map("permswap", 3, [(2, 0, 3), (4, 5, 3), (4, -5, 3)], 8, S_ref,
           "bijection 3q->2q, 3q+1->4q+3, 3q+2->4q+1; 8 is periodic (control: must be UNSAT)")

T44 = Map("T1932_s44", 3, [(2, 0, 3), (4, -1, 3), (4, 1, 3)], 44, T_ref,
          "T with seed 44 on the 12-cycle (control: must be UNSAT)")


# ----------------------------------------------- F_t many-to-one, 8 escapes
def F_ref(t):
    def f(n):
        q, r = divmod(n, 3)
        return 2 * q + t if r == 0 else 4 * q + 6 - t
    return f


def F(t):
    return Map(f"F{t}", 3, [(2, 3 * t, 3), (4, 14 - 3 * t, 3), (4, 10 - 3 * t, 3)], 8, F_ref(t),
               f"F_{t} of shiftT_s8.md; 8 escapes (PROVED there)")


# ------------------------------------------------ round 3 divergence maps
def perm12_ref(n):
    r = n % 12
    if r % 6 == 0:
        return 2 * n - 9
    if r % 6 == 1:
        return 4 * n + 19
    if r % 6 == 2:
        return (2 * n + 8) // 3
    if r % 6 == 4:
        return 2 * n - 1
    if r % 6 == 5:
        return (2 * n - 7) // 3
    if r == 3:
        return (n + 3) // 3
    return 2 * n - 7          # r == 9


PERM12 = from_function("perm12_s7", 12, perm12_ref, 7, "separator {1,5,9,11} mod 12")


def fx10_ref(n):
    if n % 64 == 10:
        return 5 * n + 5
    return n // 2 if n % 2 == 0 else 5 * n + 1


FX10 = from_function("fx10_64_s7", 64, fx10_ref, 7, "trap {10,20,21,42,53,55} mod 64")


def swT2_8_ref(n):
    m = T_ref(n)
    r = m % 18
    return m + 1 if r in (2, 8) else (m - 1 if r in (3, 9) else m)


SWT28 = from_function("swT2_8_s8", 54, swT2_8_ref, 8, "separator of 732 classes mod 2304")


def race_ref(n):
    if n % 5 == 0:
        return 6 * n // 7 if n % 7 == 0 else 3 * n // 5
    if n % 6 == 0:
        return 49 * n // 6
    if n % 2 == 1 and n % 3 == 0:
        return 5 * n
    if n % 2 == 0 and n % 3 != 0:
        return n // 2
    return n


RACE = from_function("race_s21", 210, race_ref, 21, "seed 21; round 3's 2-state base-6 set {v2 < v3} is its divergence certificate (it contains 21), not a separator in this folder's sense; the CEGAR search finds different sets (base 6 LSB, base 3 MSB), which contain T(21) and reject 21")

ALL = {m.name: m for m in [T, SWAP, T44, F(1), F(2), F(3), F(4), PERM12, FX10, SWT28, RACE]}


def _fx10_entry_seed():
    x = 7
    for _ in range(11):
        x = fx10_ref(x)
    return x


FX10B = from_function("fx10_64_entry", 64, fx10_ref, _fx10_entry_seed(),
                      "fx10 with seed T^11(7): the mod-64 trap itself is a separator")
ALL[FX10B.name] = FX10B
