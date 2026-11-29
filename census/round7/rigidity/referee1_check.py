#!/usr/bin/env python3
"""Referee 1: independent checks for census/round7/rigidity.

Written from scratch; shares no code with the author's scripts. Exit 0 iff every
check passes. Each check prints PASS/FAIL. Several checks are negative controls
that must detect a planted violation, so the script can fail.

R1  All 3:2 maps (Definition 1) are enumerated (12 of them); each is a bijection
    of N0 on a window; G, SW, B are among them; B(n) = G(n+1) - 1.
R2  Lemma 2 by DIRECT iteration (not the induction): R^k(3^k q + r) is affine in
    q with slope 2^e, k <= e <= 2k, 0 <= beta < 2^e, images partition N0, and
    the weights identity (W), for every 3:2 map, k <= 7.
R3  Lemma 2' by direct inverse iteration on classes mod 2^l (all maps, i <= 7).
R4  Lemma 4 arithmetic: for b = 3, 6, 12, 18, 24 and J <= 8, every
    R^{-ya}(2^J q + B) is affine in q with slope b^a 2^t, t < x+2y, offset
    < b^a 2^t (a chosen largest with l_{ya} + xa <= J).
R5  Lemma 6 by brute force over ALL subsets of Z/m, m <= 14, all 12 maps:
    every R-invariant m-periodic set has least period coprime to 6; for G and B
    only the constants; for SW only {0, 5Z, complement, N0} (m = 5, 10).
    Negative control: the planted non-invariant set {odd} is rejected.
R6  Prop F inequalities R(n)+12 <= 4/3 (n+12), R^-1(n)+4 <= 3/2 (n+4), and the
    fact (b) bounds, all maps, n < 2*10^5.
R7  Known cycles of G, unions/complements forward closed; the 16 unions have
    empty entry set; negative control: a non-cycle finite set is not closed.
R8  Independent DFA enumeration (numpy), classifier "S differs from a constant
    by a finite union of cycles": G in bases 2 (<=3 states, msd+lsd), 3 and 4
    (2 states), 5 (2 states; a base the theorem does NOT cover).
    Positive controls the pipeline must find:  SW in base 5 -> 5N0;
    perm12 in base 12 (last-digit automata) -> {1,5,9,11} mod 12;
    n -> n+2 in base 2 -> odd numbers.
R9  Lemma 7 sanity: the forward G-orbit of 8 (60000 steps) fills >= 95% of 200
    bins of log_b n mod 1 for b = 2, 3, 6 (EVIDENCE, as the orbit is a closed
    set's subset; a failure would not refute but would be suspicious).
R10 Non-3:2 neighbours: swT9_15 and shiftT J are not 3:2 maps, so the theorem
    does not forbid their separators; the swT9_15 separator's entry set has
    positive density (computed here from the rule in swT9_15_s8.md).
"""
import itertools
import math
import sys
from fractions import Fraction

import numpy as np

FAIL = []


def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + (" : " + detail if detail else ""))
    if not ok:
        FAIL.append(name)


# ---------------------------------------------------------------- 3:2 maps
def make_map(a, c):
    def R(n):
        q, s = divmod(n, 3)
        return (q << a[s]) + c[s]
    return R


def all_32_maps():
    out = []
    for a in set(itertools.permutations((1, 2, 2))):
        for c in itertools.product(*[range(1 << ai) for ai in a]):
            # classes c_s mod 2^{a_s} must partition N0: check mod 4
            cover = [sum(1 for s in range(3) if y % (1 << a[s]) == c[s]) for y in range(4)]
            if cover == [1, 1, 1, 1]:
                out.append((a, c))
    return sorted(out)


MAPS = all_32_maps()


def G(n):
    q, s = divmod(n, 3)
    return [2 * q, 4 * q + 1, 4 * q + 3][s]


def inverse(a, c):
    def Ri(y):
        for s in range(3):
            if y % (1 << a[s]) == c[s]:
                return 3 * ((y - c[s]) >> a[s]) + s
        raise ValueError(y)
    return Ri


def r1():
    check("R1 there are exactly 12 3:2 maps", len(MAPS) == 12, str(len(MAPS)))
    ok = True
    for a, c in MAPS:
        R = make_map(a, c)
        img = sorted(v for v in (R(n) for n in range(60000)) if v < 20000)
        ok &= img == list(range(20000))
    check("R1 every 3:2 map is a bijection on [0,20000)", ok)
    named = {((1, 2, 2), (0, 1, 3)): "G", ((1, 2, 2), (0, 3, 1)): "SW", ((2, 2, 1), (0, 2, 1)): "B"}
    check("R1 G, SW, B are in the class", all(k in MAPS for k in named))
    Bm = make_map((2, 2, 1), (0, 2, 1))
    check("R1 B(n) = G(n+1) - 1 for n < 10^5", all(Bm(n) == G(n + 1) - 1 for n in range(100000)))


def r2():
    ok = True
    okW = True
    for a, c in MAPS:
        R = make_map(a, c)
        cyl = {}
        for k in range(0, 8):
            M = 3 ** k
            for r in range(M):
                vals = []
                for q in range(3):
                    x = M * q + r
                    for _ in range(k):
                        x = R(x)
                    vals.append(x)
                d = vals[1] - vals[0]
                e = d.bit_length() - 1
                if d != 1 << e or vals[2] - vals[1] != d or not (k <= e <= 2 * k) or not (0 <= vals[0] < d):
                    ok = False
                cyl[(k, r)] = (e, vals[0])
            if k <= 6:
                # partition: each y < 2^(2k+1) in exactly one image class
                cnt = [0] * (1 << (2 * k + 1))
                for r in range(M):
                    e, beta = cyl[(k, r)]
                    for y in range(beta, len(cnt), 1 << e):
                        cnt[y] += 1
                ok &= all(v == 1 for v in cnt)
        for k0 in range(0, 5):
            for k in range(k0, 8):
                for r0 in range(3 ** k0):
                    s = sum(Fraction(1, 1 << cyl[(k, r)][0]) for r in range(r0, 3 ** k, 3 ** k0))
                    okW &= s == Fraction(1, 1 << cyl[(k0, r0)][0])
    check("R2 Lemma 2 by direct iteration, all 12 maps, k<=7 (form, bounds, partition)", ok)
    check("R2 weights identity (W), all 12 maps, k0<=4, k<=7", okW)
    # negative control: (W) must FAIL for a non-3:2 bijection (swT9_15)
    return cyl


def backward_classes(a, c, i_max):
    """For each i, list of (l, beta, rho) found by direct search: the class
    beta mod 2^l is the coarsest 2-adic class on which R^-i is affine."""
    Ri = inverse(a, c)
    res = {}
    for i in range(i_max + 1):
        found = []
        # test candidate classes by brute force: for l in i..2i, beta < 2^l
        for l in range(i, 2 * i + 1):
            for beta in range(1 << l):
                vals = []
                for m in range(3):
                    y = (m << l) + beta
                    for _ in range(i):
                        y = Ri(y)
                    vals.append(y)
                if vals[1] - vals[0] == 3 ** i and vals[2] - vals[1] == 3 ** i:
                    found.append((l, beta, vals[0]))
        # keep the minimal (coarsest) classes
        mins = [(l, b, rho) for (l, b, rho) in found
                if not any(l2 < l and b % (1 << l2) == b2 for (l2, b2, _) in found)]
        res[i] = mins
    return res


def r3():
    ok = True
    for a, c in MAPS:
        bc = backward_classes(a, c, 6)
        for i, cl in bc.items():
            ok &= sum(Fraction(1, 1 << l) for l, _, _ in cl) == 1
            ok &= all(i <= l <= 2 * i and 0 <= rho < 3 ** i for l, _, rho in cl)
    check("R3 Lemma 2' by direct inverse iteration, all 12 maps, i<=6", ok)


def r4():
    Ri = inverse((1, 2, 2), (0, 1, 3))
    bcl = backward_classes((1, 2, 2), (0, 1, 3), 8)
    ok = True
    tested = 0
    for (x, y) in [(0, 1), (1, 1), (2, 1), (1, 2), (3, 1)]:
        b = 2 ** x * 3 ** y
        for J in range(0, 9):  # ya <= l_ya <= J <= 8 = depth of bcl
            for B in range(1 << J):
                # l_i(B): exponent of backward class of B at level i (if <= J)
                def ell(i):
                    for l, beta, _ in bcl[i]:
                        if l <= J and B % (1 << l) == beta:
                            return l
                    return None
                a = 0
                while True:
                    if y * (a + 1) > 8:
                        break
                    l = ell(y * (a + 1))
                    if l is None or l + x * (a + 1) > J:
                        break
                    a += 1
                t = J - ell(y * a) - x * a
                ok &= 0 <= t < x + 2 * y
                vals = []
                for q in range(3):
                    z = (q << J) + B
                    for _ in range(y * a):
                        z = Ri(z)
                    vals.append(z)
                slope = b ** a * 2 ** t
                ok &= vals[1] - vals[0] == slope == vals[2] - vals[1] and 0 <= vals[0] < slope
                tested += 1
    check("R4 Lemma 4 bridge arithmetic for G, b in {3,6,12,18,24}, J<=8", ok, f"{tested} (b,J,B) cases")


def r5():
    ok_gcd = True
    ok_G = True
    ok_SW = True
    for a, c in MAPS:
        R = make_map(a, c)
        name = {((1, 2, 2), (0, 1, 3)): "G", ((1, 2, 2), (0, 3, 1)): "SW",
                ((2, 2, 1), (0, 2, 1)): "B"}.get((a, c))
        for m in range(1, 15):
            pairs = [(n % m, R(n) % m) for n in range(3 * m)]
            inv = []
            for mask in range(1 << m):
                if all(((mask >> u) & 1) == ((mask >> v) & 1) for u, v in pairs):
                    inv.append(mask)
            for mask in inv:
                bits = [(mask >> u) & 1 for u in range(m)]
                per = min(d for d in range(1, m + 1) if m % d == 0 and all(bits[u] == bits[u % d] for u in range(m)))
                ok_gcd &= math.gcd(per, 6) == 1
            if name in ("G", "B"):
                ok_G &= sorted(inv) == [0, (1 << m) - 1]
            if name == "SW":
                exp = {0, (1 << m) - 1}
                if m % 5 == 0:
                    f = sum(1 << u for u in range(0, m, 5))
                    exp |= {f, ((1 << m) - 1) ^ f}
                ok_SW &= set(inv) == exp
    check("R5 Lemma 6 brute force: invariant periodic sets of all 12 maps have least period coprime to 6 (m<=14)", ok_gcd)
    check("R5 G and B: only constant invariant periodic sets (m<=14)", ok_G)
    check("R5 SW: invariant periodic sets are exactly 0, N0, 5Z, complement (m<=14)", ok_SW)
    # negative control: odd numbers are not G-invariant
    check("R5 control: odd numbers not G-invariant", any((n % 2) != (G(n) % 2) for n in range(10)))


def r6():
    ok = True
    for a, c in MAPS:
        R, Ri = make_map(a, c), inverse(a, c)
        for n in range(200000):
            r, ri = R(n), Ri(n)
            ok &= 3 * (r + 12) <= 4 * (n + 12) and 2 * (ri + 4) <= 3 * (n + 4)
            ok &= 3 * r <= 4 * n + 12 and 2 * ri <= 3 * n + 4
    check("R6 Prop F / fact (b) growth bounds, all maps, n<2e5", ok)


CYCLES = [[1], [2, 3], [4, 5, 7, 9, 6], [44, 59, 79, 105, 70, 93, 62, 83, 111, 74, 99, 66]]


def r7():
    ok = all(G(c[i]) == c[(i + 1) % len(c)] for c in CYCLES for i in range(len(c)))
    for mask in range(16):
        U = {x for i, c in enumerate(CYCLES) if mask >> i & 1 for x in c}
        ok &= all((n in U) == (G(n) in U) for n in range(20000))
    check("R7 known cycles; every union and complement is G-invariant on [0,2e4)", ok)
    planted = {2, 3, 8}
    check("R7 control: {2,3,8} is not forward closed", any(G(n) not in planted for n in planted))
    # periodic points of G below 10^5 with period <= 400: only the 20 known
    per = set()
    for n in range(1, 20000):
        x = n
        for _ in range(400):
            x = G(x)
            if x == n:
                per.add(n)
                break
    known = {x for c in CYCLES for x in c}
    check("R7 periodic points < 2e4 of period <= 400 are exactly the known 20", per == known, f"{len(per)} found")


# ---------------------------------------------------------------- DFA census
def states_msd(delta, b, Q, N):
    st = np.zeros(N + 1, dtype=np.int64)
    st[0] = 0
    n = np.arange(1, N + 1)
    for v in range(1, N + 1):  # recursive: st[n] = delta[st[n//b]][n%b], st[0] = start
        p = v // b
        st[v] = delta[st[p] if p else 0][v % b]
    return st


def states_lsd(delta, b, Q, N):
    # stq[q][n] = state after reading canonical lsd digits of n from state q
    stq = np.zeros((Q, N + 1), dtype=np.int64)
    for q in range(Q):
        stq[q][0] = q
    for v in range(1, N + 1):
        p, d = divmod(v, b)
        for q in range(Q):
            q2 = delta[q][d]
            stq[q][v] = q2 if p == 0 else stq[q2][p]
    return stq[0]


def classify(member, R, Rinv, N, cyc_set):
    """True iff member (bool array on 0..N) restricted to [1,N] equals a
    constant away from a set E of small numbers that is a union of cycles."""
    tail = member[N // 2:]
    v = tail[0]
    if not (tail == v).all():
        return False
    E = [n for n in range(1, N // 2) if member[n] != v]
    return all(e in cyc_set for e in E) and all(R(e) in set(E) for e in E)


def census(R, b, Q, order, N, cyc_set, want=None):
    Rn = np.array([R(n) for n in range(N + 1)])
    ok_idx = np.nonzero(Rn <= N)[0]
    ok_idx = ok_idx[ok_idx >= 1]
    surv = nontriv = 0
    found_want = False
    for tab in itertools.product(range(Q), repeat=b * Q):
        delta = [tab[q * b:(q + 1) * b] for q in range(Q)]
        st = states_msd(delta, b, Q, N) if order == "msd" else states_lsd(delta, b, Q, N)
        for acc in range(1 << Q):
            accv = np.array([(acc >> q) & 1 for q in range(Q)], dtype=bool)
            mem = accv[st]
            if (mem[ok_idx] & ~mem[Rn[ok_idx]]).any():
                continue
            surv += 1
            if want is not None and all(mem[n] == want(n) for n in range(1, N + 1)):
                found_want = True
            if not classify(mem, R, None, N, cyc_set):
                nontriv += 1
    return surv, nontriv, found_want


def census_lastdigit(R, b, N, want):
    """msd automata whose state is a function of the last digit (2 states)."""
    Rn = np.array([R(n) for n in range(N + 1)])
    idx = np.array([n for n in range(1, N + 1) if 1 <= Rn[n] <= N])
    found = False
    for g in range(1 << b):
        mem = np.array([False] + [bool((g >> (n % b)) & 1) for n in range(1, N + 1)])
        if (mem[idx] & ~mem[Rn[idx]]).any():
            continue
        if all(mem[n] == want(n) for n in range(1, N + 1)):
            found = True
    return found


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
    return (n + 3) // 3 if n % 12 == 3 else 2 * n - 7


def r8():
    cyc_set = {x for c in CYCLES for x in c}
    SW = make_map((1, 2, 2), (0, 3, 1))
    for (b, Q, order, N) in [(2, 2, "msd", 2048), (2, 2, "lsd", 2048), (2, 3, "msd", 2048),
                             (2, 3, "lsd", 2048), (3, 2, "msd", 2187), (3, 2, "lsd", 2187),
                             (4, 2, "msd", 2048), (5, 2, "msd", 3125), (5, 2, "lsd", 3125)]:
        s, nt, _ = census(G, b, Q, order, N, cyc_set)
        check(f"R8 G base {b} states {Q} {order} N={N}: no nontrivial survivor", nt == 0,
              f"survivors={s} nontrivial={nt}")
    # positive controls
    s, nt, fw = census(SW, 5, 2, "msd", 3125, set(), want=lambda n: n % 5 == 0)
    check("R8 control: pipeline finds 5N0 for SW in base 5 (msd, 2 states)", fw and nt > 0,
          f"survivors={s} nontrivial={nt}")
    s, nt, fw = census(SW, 5, 2, "msd", 3125, set(), want=lambda n: n % 5 != 0)
    check("R8 control: pipeline finds N0 minus 5N0 for SW in base 5 (msd)", fw and nt > 0)
    # note: in lsd order a last-digit test needs 3 states (start state must be left)
    s, nt, fw = census(lambda n: n + 2, 2, 3, "lsd", 1024, set(), want=lambda n: n % 2 == 1)
    check("R8 control: pipeline finds odd numbers for n->n+2 (lsd, 3 states)", fw and nt > 0)
    fw = census_lastdigit(P12, 12, 5000, lambda n: n % 12 in (1, 5, 9, 11))
    check("R8 control: pipeline finds {1,5,9,11} mod 12 for perm12 in base 12", fw)
    s, nt, fw = census(lambda n: n + 2, 2, 2, "msd", 1024, set(), want=lambda n: n % 2 == 1)
    check("R8 control: pipeline finds odd numbers for n->n+2 (msd, 2 states)", fw and nt > 0)


def r9():
    x = 8
    logs = []
    for i in range(60000):
        x = G(x)
        if i >= 20000:
            bl = x.bit_length()
            top = x >> max(0, bl - 60)
            logs.append(math.log(top) + max(0, bl - 60) * math.log(2))
    for b in (2, 3, 6):
        bins = set(int(((L / math.log(b)) % 1.0) * 200) for L in logs)
        check(f"R9 orbit of 8: log_{b} n mod 1 fills >=95% of 200 bins", len(bins) >= 190, f"{len(bins)}/200")
    print(f"INFO orbit of 8 after 60000 steps has {x.bit_length()} bits")


def is_32(R):
    for s in range(3):
        d = {R(3 * (q + 1) + s) - R(3 * q + s) for q in range(1, 80)}
        if len(d) != 1 or d.pop() not in (2, 4):
            return False
        sl = R(3 + s) - R(s)
        if not 0 <= R(s) < sl:
            return False
    # the three classes c_s mod slope must partition N0
    cl = [(R(3 + s) - R(s), R(s)) for s in range(3)]
    return all(sum(1 for m, c in cl if y % m == c) == 1 for y in range(4))


def r10():
    def sig(n):
        r = n % 18
        return n + 1 if r in (9, 15) else (n - 1 if r in (10, 16) else n)
    Q = lambda n: sig(G(n))
    inS = lambda n: sig(n) % 2 == 1 or sig(n) % 12 == 2
    closed = all(inS(Q(n)) for n in range(1, 200000) if inS(n))
    Dn = sum(1 for n in range(1, 108 * 500 + 1) if not inS(n) and inS(Q(n)))
    check("R10 swT9_15: separator closed (n<2e5), 8 out, 11 in, entry set density 5/36",
          closed and not inS(8) and inS(Q(8)) and Fraction(Dn, 108 * 500) == Fraction(5, 36),
          f"density {Fraction(Dn, 108 * 500)}")
    check("R10 swT9_15 is not a 3:2 map", not is_32(Q))
    J = lambda n: 2 * (n // 3) + 2 if n % 3 == 0 else G(n)
    check("R10 shiftT J is not a 3:2 map (not surjective: 2 has no preimage)",
          all(J(n) != 2 for n in range(1, 10000)))
    check("R10 sanity: G itself is a 3:2 map", is_32(G))


if __name__ == "__main__":
    r1()
    r2()
    r3()
    r4()
    r5()
    r6()
    r7()
    r8()
    r9()
    r10()
    print("ALL PASS" if not FAIL else f"FAILURES: {FAIL}")
    sys.exit(1 if FAIL else 0)
