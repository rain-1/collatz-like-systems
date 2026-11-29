#!/usr/bin/env python3
"""Exact finite checks for rigidity_theorem.md.

All arithmetic is integer or Fraction. Exits 0 if every check passes and 1
otherwise. Each check prints one line.

1. The three maps G (1932), SW (perm_swap) and B (perm_b) are 3:2 maps in the
   sense of Definition 1: R(3q+s) = 2^{a_s} q + c_s with 0 <= c_s < 2^{a_s},
   {a_s} = {1,2,2}, and the classes c_s mod 2^{a_s} partition N0.
   Checked symbolically (coefficients) and on 0 <= n < 3*10^4 (bijectivity of
   the coefficient description onto [0, 10^4)).
2. Forward cylinders (Lemma 2): for k <= 9 and every r < 3^k, built by the
   induction of the proof, R^k(3^k q + r) = 2^e q + beta with k <= e <= 2k,
   0 <= beta < 2^e; cross-checked by direct iteration for q = 0..3.
   Weights identity: sum over r = r0 mod 3^k0 of 2^-e(r) = 2^-e(r0).
3. Backward cylinders (Lemma 2'): for i <= 9 the classes beta mod 2^l,
   i <= l <= 2i, partition N0 (sum 2^-l = 1) and R^-i(2^l m + beta) =
   3^i m + rho with 0 <= rho < 3^i; cross-checked for m = 0..3.
4. Residue graph (Lemma 6): for every m <= 400, the finest partition of Z/m
   making a period-m indicator R-invariant. For G and B it is a single block
   for all m (as the proof says); for SW we list the m <= 400 with more than one
   block (expected: exactly the multiples of 5) and the blocks mod 5.
5. Known cycles: the four cycles of G are cycles, their union U has empty entry
   set, and 1_U(3^k q + r) = 1_U(2^e q + beta) for k <= 6, q <= 300 (the exact
   kernel identity of Proposition F with D empty).
6. Angle increments (Lemma 7): for b = 2^x 3^y, 1 <= x+y <= 6, the number
   y*log_b(2^a/3) - (x + a*y)*log_b 2 is the integer -1 (y >= 1), and
   x*log_b(2^a/3) + log_2 3 equals the integer a (y = 0); evaluated to 60
   digits with the decimal module.
"""
import sys
from fractions import Fraction
from decimal import Decimal, getcontext


def G(n):
    q, r = divmod(n, 3)
    return (2 * q, 4 * q + 1, 4 * q + 3)[r]


def SW(n):
    q, r = divmod(n, 3)
    return (2 * q, 4 * q + 3, 4 * q + 1)[r]


def B(n):
    q, r = divmod(n, 3)
    return (4 * q, 4 * q + 2, 2 * q + 1)[r]


MAPS = {"G": G, "SW": SW, "B": B}
FAIL = []


def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + (" : " + detail if detail else ""))
    if not ok:
        FAIL.append(name)


def coeffs(R):
    """(a_s, c_s) for s = 0,1,2, read from R(s) and R(s+3)."""
    out = []
    for s in range(3):
        slope = R(s + 3) - R(s)
        a = slope.bit_length() - 1
        out.append((a, R(s)))
    return out


def inverse_from_coeffs(cf):
    def Rinv(y):
        for s, (a, c) in enumerate(cf):
            if y % (1 << a) == c:
                return 3 * ((y - c) >> a) + s
        raise ValueError
    return Rinv


def check_definition():
    for name, R in MAPS.items():
        cf = coeffs(R)
        ok = sorted(a for a, _ in cf) == [1, 2, 2]
        ok &= all(0 <= c < (1 << a) for a, c in cf)
        ok &= all(R(3 * q + s) == (q << a) + c for s, (a, c) in enumerate(cf) for q in range(10000))
        # partition: every y < 10^4 lies in exactly one class c_s mod 2^{a_s}
        ok &= all(sum(1 for a, c in cf if y % (1 << a) == c) == 1 for y in range(10000))
        img = sorted(R(n) for n in range(30000) if R(n) < 10000)
        ok &= img == list(range(10000))
        check(f"Definition 1 for {name}", ok, f"(a_s,c_s) = {cf}")


def forward_cylinders(R, K):
    """dict k -> list over r < 3^k of (e, beta), built by the proof's induction."""
    cf = coeffs(R)
    levels = {0: [(0, 0)]}  # r = 0 mod 1: R^0(q) = q
    for k in range(K):
        nxt = [None] * (3 ** (k + 1))
        for r, (e, beta) in enumerate(levels[k]):
            for d in range(3):
                # q = 3q' + d : value 2^e (3q' + d) + beta = 3 (2^e q' + t) + s
                v = (d << e) + beta
                t, s = divmod(v, 3)
                a, c = cf[s]
                # R(3Q + s) = 2^a Q + c with Q = 2^e q' + t
                nxt[r + d * 3 ** k] = (e + a, (t << a) + c)
        levels[k + 1] = nxt
    return levels


def check_forward():
    K = 9
    for name, R in MAPS.items():
        lv = forward_cylinders(R, K)
        ok = True
        for k in range(K + 1):
            for r, (e, beta) in enumerate(lv[k]):
                if not (k <= e <= 2 * k and 0 <= beta < (1 << e)):
                    ok = False
                if k <= 7 or r % 97 == 0:
                    for q in range(4):
                        x = 3 ** k * q + r
                        for _ in range(k):
                            x = R(x)
                        if x != (q << e) + beta:
                            ok = False
        check(f"forward cylinders k<=9 for {name}", ok)
        ok = True
        for k0 in range(0, 6):
            for k in range(k0, K + 1):
                for r0 in range(3 ** k0):
                    s = sum(Fraction(1, 1 << lv[k][r][0]) for r in range(r0, 3 ** k, 3 ** k0))
                    if s != Fraction(1, 1 << lv[k0][r0][0]):
                        ok = False
        check(f"weights identity k0<=5, k<=9 for {name}", ok)
        # images of the 3^k classes partition N0: sum 2^-e = 1 and disjoint
        for k in (5, 8):
            tot = sum(Fraction(1, 1 << e) for e, _ in lv[k])
            seen = {}
            okp = tot == 1
            for y in range(1 << 12):
                hits = sum(1 for e, beta in lv[k] if y % (1 << e) == beta)
                if hits != 1:
                    okp = False
                    break
            check(f"images of classes mod 3^{k} partition N0 for {name}", okp)


def check_backward():
    I = 9
    for name, R in MAPS.items():
        cf = coeffs(R)
        Rinv = inverse_from_coeffs(cf)
        ok = all(R(Rinv(y)) == y for y in range(20000))
        # classes: list of (l, beta, rho) with R^-i(2^l m + beta) = 3^i m + rho
        level = [(0, 0, 0)]
        for i in range(1, I + 1):
            new = []
            for (l, beta, rho) in level:
                # next backward step applied to 3^{i-1} m + rho: split m by its
                # lowest bit; if that does not decide the branch, by one more bit
                for d in range(2):
                    v = 3 ** (i - 1) * d + rho
                    hits = [(s, a, c) for s, (a, c) in enumerate(cf) if a == 1 and v % 2 == c]
                    if hits:
                        s, a, c = hits[0]
                        # m = 2m' + d ; 3^{i-1}(2m'+d) + rho = 2 (3^{i-1} m') + v
                        M0 = (v - c) // 2
                        new.append((l + 1, beta + (d << l), 3 * M0 + s))
                    else:
                        for d2 in range(2):
                            dd = d + 2 * d2
                            v2 = 3 ** (i - 1) * dd + rho
                            hits2 = [(s, a, c) for s, (a, c) in enumerate(cf) if a == 2 and v2 % 4 == c]
                            assert len(hits2) == 1
                            s, a, c = hits2[0]
                            M0 = (v2 - c) // 4
                            new.append((l + 2, beta + (dd << l), 3 * M0 + s))
            level = new
            tot = sum(Fraction(1, 1 << l) for l, _, _ in level)
            if tot != 1:
                ok = False
            for (l, beta, rho) in level:
                if not (i <= l <= 2 * i and 0 <= beta < (1 << l) and 0 <= rho < 3 ** i):
                    ok = False
                if i <= 7 or beta % 89 == 0:
                    for m in range(4):
                        y = (m << l) + beta
                        for _ in range(i):
                            y = Rinv(y)
                        if y != 3 ** i * m + rho:
                            ok = False
        check(f"backward cylinders i<=9 for {name}", ok)


def residue_blocks(R, m):
    parent = list(range(m))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    for n in range(3 * m):
        a, b = find(n % m), find(R(n) % m)
        if a != b:
            parent[a] = b
    blocks = {}
    for x in range(m):
        blocks.setdefault(find(x), []).append(x)
    return sorted(blocks.values())


def check_residue_graph():
    for name in ("G", "B"):
        bad = [m for m in range(1, 401) if len(residue_blocks(MAPS[name], m)) != 1]
        check(f"residue graph connected mod every m<=400 for {name}", not bad, f"exceptions {bad[:10]}")
    disc = [m for m in range(1, 401) if len(residue_blocks(SW, m)) != 1]
    two = all(residue_blocks(SW, m) == sorted([[x for x in range(m) if x % 5 == 0],
                                               [x for x in range(m) if x % 5 != 0]])
              for m in range(5, 401, 5))
    check("SW: residue graph disconnected exactly for multiples of 5, then blocks 5Z/m and rest (m<=400)",
          disc == [m for m in range(1, 401) if m % 5 == 0] and two,
          f"blocks mod 5 = {residue_blocks(SW, 5)}, mod 25 = {len(residue_blocks(SW, 25))} blocks")


def check_cycles():
    cycles = [[1], [2, 3], [4, 5, 7, 9, 6], [44, 59, 79, 105, 70, 93, 62, 83, 111, 74, 99, 66]]
    ok = all(G(c[i]) == c[(i + 1) % len(c)] for c in cycles for i in range(len(c)))
    U = set(x for c in cycles for x in c)
    D = [n for n in range(1, 2000) if n not in U and G(n) in U]
    check("the four cycles are G-cycles and their union has empty entry set", ok and not D)
    lv = forward_cylinders(G, 6)
    ok = True
    f = lambda n: 1 if n in U else 0
    for k in range(7):
        for r, (e, beta) in enumerate(lv[k]):
            for q in range(301):
                if f(3 ** k * q + r) != f((q << e) + beta):
                    ok = False
    check("1_U(3^k q + r) = 1_U(2^e q + beta), k<=6, q<=300", ok)
    # every union of the four cycles, and every complement, is forward closed on [0, 5000]
    ok = True
    for mask in range(16):
        Um = set(x for i, c in enumerate(cycles) if mask >> i & 1 for x in c)
        for n in range(5000):
            if (n in Um) != (G(n) in Um):
                ok = False
    check("unions of the known cycles are G-invariant (n<5000)", ok)


def ln(x, prec):
    getcontext().prec = prec
    return Decimal(x).ln()


def check_angles():
    getcontext().prec = 70
    l2, l3 = Decimal(2).ln(), Decimal(3).ln()
    ok = True
    for x in range(0, 7):
        for y in range(0, 7):
            if not 1 <= x + y <= 6:
                continue
            lb = x * l2 + y * l3
            u = l2 / lb
            for a in (1, 2):
                inc = (a * l2 - l3) / lb
                if y >= 1:
                    val = y * inc - (x + a * y) * u
                    ok &= abs(val + 1) < Decimal(10) ** -60
                else:
                    val = x * inc + l3 / l2
                    ok &= abs(val - a) < Decimal(10) ** -60
    check("angle increment identities for b = 2^x 3^y, x+y<=6", ok)


if __name__ == "__main__":
    check_definition()
    check_forward()
    check_backward()
    check_residue_graph()
    check_cycles()
    check_angles()
    print("ALL PASS" if not FAIL else f"FAILURES: {FAIL}")
    sys.exit(1 if FAIL else 0)
