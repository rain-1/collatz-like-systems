#!/usr/bin/env python3
"""Where the rigidity proof must fail for maps that DO have separators.

Exact checks (integer / Fraction arithmetic). Exit 0 iff all pass.

A. swT9_15 (Q = sigma o G, sigma swaps 9<->10, 15<->16 mod 18), whose
   separator S' = {n : sigma(n) odd or sigma(n) = 2 mod 12} is known
   (round2/downfrom5/swT9_15_s8.md):
   - S' is Q-closed (exhaustive over a full period of the closure condition),
     8 not in S', Q(8) = 11 in S';
   - its entry set D = Q^-1(S') minus S' is periodic with POSITIVE density, so
     the conclusion of Theorem D (density zero) fails for Q;
   - Q is not a 3:2 map: on some class mod 3 it is not of the form 2^a q + c;
   - the density of Q^K(D) (a union of residue classes) decreases with K,
     whereas for G the density of G^K(C) is constant for any 3-adic class C
     and K >= depth (the weights identity, Lemma 2).
B. swT2_8 (sigma swaps 2<->3, 8<->9 mod 18) and swT9 (9<->10 only): not 3:2
   maps; we print the densities of Q^K(C) for C = the class of 8 mod 27 to
   show the mass is not conserved (EVIDENCE of the mechanism, not used).
C. perm12_s7 (round3/divergence): separator {1,5,9,11} mod 12 is closed, its
   entry set has positive density; slopes are not 2^a/3.
D. shiftT J (injective, not surjective): S = N minus {2,3,4,5,7,8,9} is a
   cofinite J-closed separator; its complement is backward closed but is not
   a union of cycles because 2 has no preimage. Lemma 0 needs surjectivity.
E. F_t (round2/downfrom5/shiftT_s8.md, t = 1..4): F_t(3q+1) = F_t(3q+2), so
   the map is not injective and the disjointness of the images of the entry
   set (Lemma 3) is unavailable.
"""
import sys
from fractions import Fraction
from math import gcd

FAIL = []


def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + (" : " + detail if detail else ""))
    if not ok:
        FAIL.append(name)


def G(n):
    q, r = divmod(n, 3)
    return (2 * q, 4 * q + 1, 4 * q + 3)[r]


def sigma(ups):
    ups = set(ups)
    downs = {(u + 1) % 18 for u in ups}

    def s(n):
        r = n % 18
        return n + 1 if r in ups else (n - 1 if r in downs else n)
    return s


def compose(s, f):
    return lambda n: s(f(n))


def lcm(a, b):
    return a * b // gcd(a, b)


def pieces_of(R, M):
    """Affine pieces of an RCWA map R that is affine on classes mod M:
    for each residue i mod M, (num, den, add) with R(n) = (num*n + add)/den,
    found from R(i), R(i+M) (assumes slope num/den with den | 3*?)."""
    out = {}
    for i in range(M):
        n0 = i if i > 0 else M
        y0, y1, y2 = R(n0), R(n0 + M), R(n0 + 2 * M)
        assert y2 - y1 == y1 - y0
        sl = Fraction(y1 - y0, M)
        add = Fraction(y0) - sl * n0
        out[i] = (sl, add)
    return out


def image_classes(pieces, M, classes):
    """Image of a disjoint union of residue classes (a, m) under the RCWA map
    (ignoring finitely many small exceptions, which do not affect density)."""
    res = []
    for a, m in classes:
        L = lcm(m, M)
        for j in range(L // m):
            a2 = a + j * m
            sl, add = pieces[a2 % M]
            mod = sl * L
            assert mod.denominator == 1
            val = sl * a2 + add
            assert val.denominator == 1
            res.append((int(val) % int(mod), int(mod)))
    return res


def density(classes):
    return sum(Fraction(1, m) for _, m in classes)


def is_32_map(R):
    for s in range(3):
        d = [R(3 * (q + 1) + s) - R(3 * q + s) for q in range(60)]
        if len(set(d)) != 1 or d[0] not in (2, 4):
            return False
    return True


def part_A():
    s = sigma([9, 15])
    Q = compose(s, G)
    inS = lambda n: (s(n) % 2 == 1) or (s(n) % 12 == 2)
    # membership of n depends on n mod 36; Q(n) mod 36 depends on n mod 108.
    period = 108
    ok = all((not inS(n)) or inS(Q(n)) for n in range(1, 10 * period + 1))
    ok &= all(inS(n) == inS(n + 36) for n in range(1, 500))
    ok &= all((Q(n + period) - Q(n)) % 36 == 0 for n in range(1, 2000))
    check("swT9_15: S' closed (period argument), 8 not in S', Q(8)=11 in S'",
          ok and not inS(8) and inS(Q(8)) and Q(8) == 11)
    Dres = [n for n in range(period) if not inS(n if n else period) and inS(Q(n if n else period))]
    dens = Fraction(len(Dres), period)
    okp = all(((not inS(n)) and inS(Q(n))) == (n % period in Dres) for n in range(1, 5000))
    check("swT9_15: entry set D is periodic mod 108 with positive density",
          okp and dens > 0 and 8 % period in Dres, f"density(D) = {dens}")
    check("swT9_15: Q is not a 3:2 map", not is_32_map(Q))
    pcs = pieces_of(Q, 27)
    cls = [(r, period) for r in Dres]
    ds = [density(cls)]
    for K in range(1, 7):
        cls = image_classes(pcs, 27, cls)
        ds.append(density(cls))
    check("swT9_15: density of Q^K(D) strictly decreasing, K<=6",
          all(ds[i + 1] < ds[i] for i in range(len(ds) - 1)),
          "densities " + ", ".join(f"{float(d):.4f}" for d in ds))
    # G for comparison: class of 8 mod 81 and a class mod 2^i 3^j
    pg = pieces_of(G, 3)
    for (a, m) in [(8, 81), (11, 3 ** 5)]:
        cls = [(a, m)]
        dg = [density(cls)]
        for K in range(1, 9):
            cls = image_classes(pg, 3, cls)
            dg.append(density(cls))
        k0 = {81: 4, 243: 5}[m]
        check(f"G: density of G^K({a} mod {m}) constant for K>={k0}",
              len(set(dg[k0:])) == 1, "densities " + ", ".join(str(d) for d in dg))


def part_B():
    for name, ups in (("swT2_8", [2, 8]), ("swT9", [9])):
        Q = compose(sigma(ups), G)
        pcs = pieces_of(Q, 27)
        cls = [(8, 27)]
        ds = [density(cls)]
        for K in range(1, 8):
            cls = image_classes(pcs, 27, cls)
            ds.append(density(cls))
        print(f"INFO {name}: not a 3:2 map = {not is_32_map(Q)}; density of Q^K(8 mod 27): "
              + ", ".join(f"{float(d):.5f}" for d in ds))
        check(f"{name} is not a 3:2 map", not is_32_map(Q))


def P12(n):
    r6 = n % 6
    if r6 == 0:
        return 2 * n - 9
    if r6 == 1:
        return 4 * n + 19
    if r6 == 2:
        return (2 * n + 8) // 3
    if r6 == 4:
        return 2 * n - 1
    if r6 == 5:
        return (2 * n - 7) // 3
    if n % 12 == 3:
        return (n + 3) // 3
    return 2 * n - 7


def part_C():
    inS = lambda n: n % 12 in (1, 5, 9, 11)
    period = 72
    ok = all((P12(n + period) - P12(n)) % 12 == 0 for n in range(1, 3000))
    ok &= all((not inS(n)) or inS(P12(n)) for n in range(1, 3000))
    ok &= (not inS(7)) and inS(P12(7))
    Dres = [n for n in range(1, period + 1) if not inS(n) and inS(P12(n))]
    check("perm12: separator {1,5,9,11} mod 12 closed; entry set has positive density",
          ok and len(Dres) > 0, f"density(D) = {Fraction(len(Dres), period)}, P12(7) = {P12(7)}")


def J(n):
    q, r = divmod(n, 3)
    return 2 * q + 2 if r == 0 else (4 * q + 1 if r == 1 else 4 * q + 3)


def part_D():
    Bset = {2, 3, 4, 5, 7, 8, 9}
    # preimages of y under J are < y + 2 (J(n) >= 2n/3+... ), so checking n < 100 is exhaustive
    pre_ok = all((J(n) in Bset) <= (n in Bset) for n in range(3, 100))
    pre_ok &= all(J(n) >= 4 for n in range(3, 100))
    no_pre_2 = all(J(n) != 2 for n in range(1, 100))
    check("shiftT J: complement of {2,3,4,5,7,8,9} is a cofinite J-closed separator; 2 has no preimage",
          pre_ok and no_pre_2 and J(8) == 11, "Lemma 0 fails: J not surjective")


def part_E():
    ok = True
    for t in range(1, 5):
        F = lambda n, t=t: (2 * (n // 3) + t) if n % 3 == 0 else 4 * (n // 3) + 6 - t
        ok &= all(F(3 * q + 1) == F(3 * q + 2) for q in range(100))
    check("F_t (t=1..4) are 2-to-1 on 1,2 mod 3 (not injective)", ok)


if __name__ == "__main__":
    part_A()
    part_B()
    part_C()
    part_D()
    part_E()
    print("ALL PASS" if not FAIL else f"FAILURES: {FAIL}")
    sys.exit(1 if FAIL else 0)
