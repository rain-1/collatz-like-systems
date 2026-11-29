"""Exact checks added after REFEREE1 (see THEORY.md, sections marked "Revision after REFEREE1").

  python3 check_revision.py          quick (R1-R4, about 20 s)
  python3 check_revision.py --full   also R5: the 10^7-step windows in scratch/w1e7/
                                     (needs the .bin files written by scratch/orbitwin_r2,
                                      i.e. orbitwin.c; see README "Revision after REFEREE1")

R1  census permutations: six reduce to T on a lattice, perm_d and swT9 do not.
R2  Proposition 3': (F1) pieces of swT9 mod 27; trap search for perm_d and swT9; Simons control.
R3  Corollary M3: the range where the bound is positive / beats N.
R4  Proposition P: normal form (N) and link identity (L) along orbits; mutation must fail.
R5  Proposition 5a': windows of 10^7 steps both ways for 8,14,40,64,80,82 are pairwise
    disjoint and contain no repeated value (via hashes mod 2^61-1; equal values give equal
    hashes, so all-distinct hashes prove all-distinct values).
Exit status 0 only if every assertion holds; each section has a negative control.
"""
import os
import sys
from fractions import Fraction as Fr
from math import log2

HERE = os.path.dirname(os.path.abspath(__file__))
FULL = "--full" in sys.argv
FAILS = []


def check(cond, msg):
    if not cond:
        FAILS.append(msg)
        print("FAIL:", msg)


# ------------------------------------------------------------------ maps
def T(n):
    q, r = divmod(n, 3)
    return 2 * q if r == 0 else 4 * q + (1 if r == 1 else 3)


def Ti(n):
    if n % 2 == 0:
        return 3 * (n // 2)
    q, r = divmod(n, 4)
    return 3 * q + (1 if r == 1 else 2)


def TQ(x):
    """T on rationals with denominator prime to 6 (branch read 3-adically)."""
    x = Fr(x)
    r = (x.numerator * pow(x.denominator, -1, 3)) % 3
    a, c = [(1, 0), (2, 1), (2, 3)][r]
    return Fr(2 ** a) * (x - r) / 3 + c


def TQi(x):
    """T^{-1} on rationals with odd denominator prime to 3 (branch read 2-adically)."""
    x = Fr(x)
    r = (x.numerator * pow(x.denominator, -1, 4)) % 4
    if r % 2 == 0:
        return 3 * x / 2
    return 3 * (x - r) / 4 + (1 if r == 1 else 2)


def perm_b(n):   # 3q->4q; 3q+1->4q+2; 3q+2->2q+1
    q, r = divmod(n, 3)
    return [4 * q, 4 * q + 2, 2 * q + 1][r]


def perm_swap(n):  # 3q->2q; 3q+1->4q+3; 3q+2->4q+1
    q, r = divmod(n, 3)
    return [2 * q, 4 * q + 3, 4 * q + 1][r]


def perm_c(n):  # 2q->3q; 4q+1->3q+2; 4q+3->3q+1
    if n % 2 == 0:
        return 3 * (n // 2)
    q, r = divmod(n, 4)
    return 3 * q + (2 if r == 1 else 1)


def flipT(n):  # 3q->2q-1; 3q+1->4q+2; 3q+2->4q+4
    q, r = divmod(n, 3)
    return [2 * q - 1, 4 * q + 2, 4 * q + 4][r]


def perm_d(n):  # 2q->5q; 8q+r -> 5q+(r+1)/2
    if n % 2 == 0:
        return 5 * (n // 2)
    q, r = divmod(n, 8)
    return 5 * q + (r + 1) // 2


def swT9(n):
    y = T(n)
    if y % 18 == 9:
        return y + 1
    if y % 18 == 10:
        return y - 1
    return y


def simons(x):  # Simons P(2,6,5,3), arXiv:2205.10582 sec 5.4 (as in referee1_check.py)
    ins = [1, 2, 3, 4, 5, 7, 8, 9, 10, 11]
    outs = [1, 2, 4, 5, 7, 8, 10, 11, 13, 14]
    if x % 6 == 0:
        return x // 2
    return 15 * (x // 12) + outs[ins.index(x % 12)]


# ------------------------------------------------------------------ R1
def R1():
    X = range(1, 5001)
    check(all(Ti(T(x)) == x and T(Ti(x)) == x for x in X), "perm_1932inv = T^-1")
    check(all(perm_b(x) == T(x + 1) - 1 for x in X), "perm_b = T(x+1)-1")
    check(all(perm_swap(x) == 5 * TQ(Fr(x, 5)) for x in X), "perm_swap = T_5")
    check(all(perm_c(perm_swap(x)) == x for x in X), "perm_c = perm_swap^-1")
    check(all(flipT(x) == T(x + 3) - 3 for x in X), "flipT = T(x+3)-3")
    # bijectivity on positive integers of the two uncovered maps (images of [1,K] cover [1,K/c])
    for name, R, c in (("perm_d", perm_d, 3), ("swT9", swT9, 2)):
        K = 60000
        img = [R(x) for x in range(1, K + 1)]
        check(len(set(img)) == K, f"{name} injective on [1,{K}]")
        check(set(range(1, K // c)) <= set(img), f"{name} image covers [1,{K // c})")
    # perm_d and swT9 are not f + D T^{+-1}((x-f)/D)
    def lat(f, D, inv):
        g = TQi if inv else TQ
        return lambda x: f + D * g(Fr(x - f, D))
    for name, R in (("perm_d", perm_d), ("swT9", swT9)):
        for D in (1, 5, 7, 11, 13, 35):
            for f in range(-30, 31):
                for inv in (False, True):
                    L = lat(f, D, inv)
                    same = True
                    for x in range(1, 301):
                        try:
                            if L(x) != R(x):
                                same = False
                                break
                        except ValueError:
                            same = False
                            break
                    check(not same, f"{name} equals lattice form f={f} D={D} inv={inv}")
    # negative control: the same test does recognise perm_b and perm_swap
    def found(R):
        for D in (1, 5, 7):
            for f in range(-30, 31):
                L = lat(f, D, False)
                if all(L(x) == R(x) for x in range(1, 301)):
                    return (f, D)
        return None
    check(found(perm_b) == (-1, 1), f"control perm_b -> {found(perm_b)}")
    check(found(perm_swap) == (0, 5), f"control perm_swap -> {found(perm_swap)}")
    check(found(flipT) == (-3, 1), f"control flipT -> {found(flipT)}")
    print("R1: perm_1932inv, perm_b, perm_swap, perm_c, flipT reduce to T; perm_d, swT9 do not "
          "(|f|<=30, D in {1,5,7,11,13,35}, T and T^-1); controls recognised")


# ------------------------------------------------------------------ R2
def has_trap(R, M, N, K):
    P = set(range(M))
    while True:
        bad = set()
        for r in P:
            for x in range(N + ((r - N) % M), N + K, M):
                y = R(x)
                if y <= x or (y % M) not in P:
                    bad.add(r)
                    break
        if not bad:
            return P
        P -= bad


def R2():
    # (F1) pieces of swT9 mod 27
    alpha = {}
    beta = {}
    for r in range(27):
        a = 2 if r % 3 == 0 else 4
        b = {0: 0, 1: -1, 2: 1}[r % 3]
        b = {15: -3, 7: 2, 20: 4}.get(r, b)
        alpha[r], beta[r] = a, b
    ok = all(3 * swT9(n) == alpha[n % 27] * n + beta[n % 27] for n in range(1, 100001))
    check(ok, "swT9 (F1) pieces mod 27")
    # mutation: dropping the exceptions must fail
    bad = any(3 * swT9(n) != alpha[n % 27] * n + {0: 0, 1: -1, 2: 1}[n % 3]
              for n in range(1, 1000))
    check(bad, "mutation of (F1) not detected")
    check(all(swT9(n) < n for n in range(6, 100001, 3)), "swT9 falls on multiples of 3")
    check(all(perm_d(n) < n for n in range(3, 100001, 2)), "perm_d falls on odd n > 1")
    for M in range(1, 65):
        P = has_trap(perm_d, M, 200, 40 * M + 3000)
        check(not P, f"perm_d trap M={M}: {P}")
    for M in (27, 54, 81, 108, 162, 216):
        P = has_trap(swT9, M, 200, 40 * M + 3000)
        check(not P, f"swT9 trap M={M}: {P}")
    for nm, R in (("T^-1", Ti), ("perm_c", perm_c)):
        for M in range(1, 49):
            P = has_trap(R, M, 200, 40 * M + 3000)
            check(not P, f"{nm} trap M={M}: {P}")
    P = has_trap(simons, 12, 12, 6000)
    check(bool(P) and 0 not in P and 6 not in P, f"Simons control: {P}")
    print("R2: (F1) holds for n<=1e5 (mutation caught); no increasing closed periodic set above 200 "
          "for perm_d (M<=64) or swT9 (M in 27..216) or T^-1, perm_c (M<=48); Simons' trap found:", sorted(P))


# ------------------------------------------------------------------ R3
def R3():
    c = 0.0084
    pos = 2 / c
    beat = 3 / c
    check(238 < pos < 238.2 and 357 < beat < 357.2, f"thresholds {pos} {beat}")
    # bound(L) = 0.0084 L - 2 (per N) vs 1 (per N) at L = log2 N
    check(c * 357 - 2 < 1 < c * 358 - 2, "beats-N threshold lies between 357 and 358")
    check(c * 238 - 2 < 0 < c * 239 - 2, "positivity threshold lies between 238 and 239")
    print(f"R3: Cor M3 bound positive iff log2 N > {pos:.1f}; exceeds N iff log2 N > {beat:.1f}")


# ------------------------------------------------------------------ R4
def runs_of(n, steps, a_mut=False):
    """Decompose the forward orbit of n into runs (c,k,m); verify T^k(n)=c+2^{ak}m and (L)."""
    out = []
    x = n
    t = 0
    while t < steps:
        r = x % 3
        c = {0: 0, 1: 1, 2: -1}[r]
        d = x - c
        k = 0
        while d % 3 == 0:
            d //= 3
            k += 1
        m = d
        a = 1 if c == 0 else 2
        if a_mut:
            a = 2
        y = x
        for _ in range(k):
            y = T(y)
        if y != c + 2 ** (a * k) * m:
            return None
        out.append((c, k, m, a))
        x = y
        t += k
    for (c, k, m, a), (c2, k2, m2, a2) in zip(out, out[1:]):
        if 2 ** (a * k) * m - 3 ** k2 * m2 != c2 - c or c2 == c:
            return None
    return out


def R4():
    R = runs_of(8, 20000)
    check(R is not None, "normal form / link identity on orbit of 8")
    check(runs_of(8, 200, a_mut=True) is None, "mutation a=2 on falling runs not detected")
    for s in (4, 44):
        Rs = runs_of(s, 60)
        check(Rs is not None, f"normal form on cycle of {s}")
    # EVIDENCE: record cofactors on the orbit of 8
    rec = 0
    pts = []
    t = 0
    for (c, k, m, a) in R:
        t += k
        if abs(m) > rec:
            rec = abs(m)
            pts.append((t, log2(rec)))
    last = pts[-1]
    print(f"R4: (N) and (L) verified on {len(R)} runs of the orbit of 8 and on the cycles of 4, 44; "
          f"mutation caught. EVIDENCE: record log2|m| = {last[1]:.0f} at step {last[0]} "
          f"(slope {last[1] / last[0]:.3f} bits/step)")


# ------------------------------------------------------------------ R5
def R5():
    import numpy as np
    d = os.path.join(HERE, "scratch", "w1e7")
    seeds = [8, 14, 40, 64, 80, 82]
    N = 10 ** 7
    P61 = (1 << 61) - 1
    arrs = []
    for s in seeds:
        for dr in (1, -1):
            fn = os.path.join(d, f"w_{s}_{dr}.bin")
            if not os.path.exists(fn):
                check(False, f"missing {fn}")
                return
            a = np.fromfile(fn, dtype=np.uint64)
            check(a.size == N + 1, f"{fn} has {a.size} entries")
            # spot check the first 3000 hashes against Python
            x = s
            for j in range(3000):
                if int(a[j]) != x % P61:
                    check(False, f"hash mismatch {s} {dr} at {j}")
                    break
                x = T(x) if dr == 1 else Ti(x)
            arrs.append(a if dr == 1 else a[1:])   # drop the shared seed of the backward window
    allh = np.concatenate(arrs)
    u = np.unique(allh)
    check(u.size == allh.size, f"repeated hash among windows: {allh.size - u.size}")
    # negative control: duplicating one entry must be detected
    test = np.concatenate([allh[:1000], allh[500:501]])
    check(np.unique(test).size < test.size, "duplicate detection control")
    del allh, u
    print(f"R5: 12 windows of 10^7 steps (both directions, 6 seeds): all {12 * N + 6} values distinct")


if __name__ == "__main__":
    R1()
    R2()
    R3()
    R4()
    if FULL:
        R5()
    if FAILS:
        print(f"{len(FAILS)} FAILURES")
        sys.exit(1)
    print("ALL CHECKS PASSED")
