"""Exact checks for round8/existence (see THEORY.md for the proofs).

  python3 check_existence.py          quick mode (about 15 s)
  python3 check_existence.py --full   also the 2,000,000-step windows (several minutes)

Exits 0 only if every assertion holds. Each section has a mutation test that
must fail, so the checks can detect a wrong statement.
"""
import os
import subprocess
import sys
from fractions import Fraction
from math import gcd, log

HERE = os.path.dirname(os.path.abspath(__file__))
FULL = "--full" in sys.argv


# ---------------------------------------------------------------- the maps
def T(n):
    q, r = divmod(n, 3)
    return 2 * q if r == 0 else 4 * q + (1 if r == 1 else 3)


def Ti(n):
    if n % 2 == 0:
        return 3 * (n // 2)
    q, r = divmod(n, 4)
    return 3 * q + (1 if r == 1 else 2)


def T_rat(x):
    """T on rationals with denominator prime to 6: f_r(x) = 2^a (x-r)/3 + c_r."""
    x = Fraction(x)
    p, d = x.numerator, x.denominator
    assert d % 2 and d % 3
    r = (p * pow(d, -1, 3)) % 3
    a, c = ((1, 0), (2, 1), (2, 3))[r]
    return Fraction(2 ** a) * (x - r) / 3 + c


def twelve_maps():
    out = []
    for s0 in range(3):
        for c0 in range(2):
            rs = [s for s in range(3) if s != s0]
            odd = [c for c in range(4) if c % 2 != c0]
            for cc in (odd, odd[::-1]):
                a = {s0: 1, rs[0]: 2, rs[1]: 2}
                c = {s0: c0, rs[0]: cc[0], rs[1]: cc[1]}
                out.append((a, c))
    return out


def apply(m, n):
    a, c = m
    q, s = divmod(n, 3)
    return 2 ** a[s] * q + c[s]


def centres(m):
    a, c = m
    return {s: (3 * c[s] - 2 * s if a[s] == 1 else 4 * s - 3 * c[s]) for s in range(3)}


def config(m):
    e = centres(m)
    s0 = [s for s in range(3) if m[0][s] == 1][0]
    f = e[s0]
    diffs = sorted(e[s] - f for s in range(3) if s != s0)
    assert diffs[0] == -diffs[1]          # symmetric about the falling centre
    return f, diffs[1]


def section_A():
    maps = twelve_maps()
    assert len(maps) == 12
    counts = {}
    for m in maps:
        # bijection of N_0: image of [0, 3^7) is exactly covered without collision,
        # and the explicit inverse 2^a m' + c -> 3 m' + s undoes it
        N = 3 ** 7
        img = [apply(m, n) for n in range(N)]
        assert len(set(img)) == N
        a, c = m
        for n in range(N):
            y = img[n]
            s = [s for s in range(3) if y % 2 ** a[s] == c[s]]
            assert len(s) == 1
            s = s[0]
            assert 3 * ((y - c[s]) // 2 ** a[s]) + s == n
        f, D = config(m)
        counts[D] = counts.get(D, 0) + 1
        # conjugacy: R(x) = f + D*T((x-f)/D) for all x (checked on a range of Z)
        for x in range(-3000, 3000):
            assert apply(m, x) == f + D * T_rat(Fraction(x - f, D)), (m, x)
    assert counts == {1: 6, 5: 4, 7: 2}, counts
    # perm_swap = T_5 exactly; perm_b = T(x+1)-1
    sw = ({0: 1, 1: 2, 2: 2}, {0: 0, 1: 3, 2: 1})
    pb = ({0: 2, 1: 2, 2: 1}, {0: 0, 1: 2, 2: 1})
    assert config(sw) == (0, 5) and config(pb) == (-1, 1)
    for x in range(-2000, 2000):
        assert apply(sw, x) == 5 * T_rat(Fraction(x, 5))
        assert apply(pb, x) == T(x + 1) - 1
    # mutation: the conjugacy with the wrong scale must fail
    assert any(apply(sw, x) != T(x) for x in range(50))
    # T is odd
    for n in range(-100000, 100001):
        assert T(-n) == -T(n)
    assert T(-8) == -11
    print("A: the 12 3:2 maps are translates of T_1 (6 maps), T_5 (4), T_7 (2); "
          "perm_swap = T_5, perm_b = T(x+1)-1; T is odd")


# ---------------------------------------------------------------- blocks mod m
def blocks(m, mod):
    a, c = m
    inv3 = pow(3, -1, mod)
    parent = list(range(mod))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for x in range(mod):
        for s in range(3):
            y = (2 ** a[s] * (x - s) * inv3 + c[s]) % mod
            rx, ry = find(x), find(y)
            if rx != ry:
                parent[rx] = ry
    return {frozenset(z for z in range(mod) if find(z) == r) for r in set(map(find, range(mod)))}


def predicted(m, mod, use_g=True):
    f, D = config(m)
    g = gcd(D, mod) if use_g else 1
    if g == 1:
        return {frozenset(range(mod))}
    H = {1}
    while True:
        new = H | {(h * t) % g for h in H for t in (2, 3)}
        if new == H:
            break
        H = new
    orbit = {z: frozenset((h * z) % g for h in H) for z in range(g)}
    return {frozenset(x for x in range(mod) if orbit[(x - f) % g] == o) for o in set(orbit.values())}


def section_C():
    maps = twelve_maps()
    for m in maps:
        for mod in range(1, 400 if FULL else 200):
            if mod % 2 == 0 or mod % 3 == 0:
                continue
            assert blocks(m, mod) == predicted(m, mod), (m, mod)
    # mutation: ignoring gcd(D, m) must give a wrong prediction for perm_swap mod 5
    sw = ({0: 1, 1: 2, 2: 2}, {0: 0, 1: 3, 2: 1})
    assert blocks(sw, 5) != predicted(sw, 5, use_g=False)
    assert len(blocks(sw, 25)) == 2 and len(blocks(sw, 35)) == 2
    print("C: residue blocks mod m (gcd(m,6)=1) are the <2,3>-orbits mod gcd(D,m): "
          "one block, or the class f+DZ and its complement")


# ---------------------------------------------------------------- Theorem M
def lindley(J, exact=True):
    """Distribution of Y_J = max_{0<=k<=J} S_k, S a walk with steps
    ln(4/3) = 2ln2-ln3 and ln(2/3) = ln2-ln3, each with probability 1/2.
    States (A,B) mean A ln2 - B ln3.  Returns E[exp(Y_J)] = m_J."""
    half = Fraction(1, 2) if exact else 0.5
    dist = {(0, 0): Fraction(1) if exact else 1.0}
    for _ in range(J):
        nd = {}
        for (A, B), p in dist.items():
            for dA in (2, 1):
                A2, B2 = A + dA, B + 1
                if 2 ** A2 <= 3 ** B2:       # value <= 0 -> reset to 0
                    A2, B2 = 0, 0
                nd[(A2, B2)] = nd.get((A2, B2), 0) + p * half
        dist = nd
    if exact:
        return sum(p * Fraction(2 ** A, 3 ** B) for (A, B), p in dist.items())
    from math import exp
    return sum(p * exp(A * log(2) - B * log(3)) for (A, B), p in dist.items())


def brute_mJ(J):
    tot = Fraction(0)
    for w in range(2 ** J):
        M, best = Fraction(1), Fraction(1)
        for i in range(J):
            M *= Fraction(4, 3) if (w >> i) & 1 else Fraction(2, 3)
            best = max(best, M)
        tot += best
    return tot / 2 ** J


def union_count(N, J):
    S = set(range(1, N + 1))
    cur = list(range(1, N + 1))
    for _ in range(J):
        cur = [T(x) for x in cur]
        S.update(cur)
    return len(S)


def section_M():
    for J in range(0, 11):
        assert lindley(J) == brute_mJ(J), J
    assert lindley(3) != brute_mJ(4)      # mutation
    N = 300000 if FULL else 60000
    for J in range(0, 9):
        u = union_count(N, J)
        mJ = lindley(J)
        err = 4 ** J + 2 ** J
        assert abs(u - N * mJ) <= err, (J, u, float(N * mJ))
    # the bound is not vacuous: wrong limit (m_{J-1}) is detected at J = 6
    assert abs(union_count(300000, 6) - 300000 * lindley(5)) > 4 ** 6 + 2 ** 6
    # linear growth (evidence; floats) and the rigorous lower bound of THEORY.md
    mu = log(32 / 27) / 3
    rows = []
    for J in (25, 50, 100, 200, 400) if FULL else (25, 50, 100):
        mJ = lindley(J, exact=False)
        rows.append((J, mJ))
        assert mJ >= 1 + 0.02 * J      # observed slope about 0.05 (evidence)
        sig2 = (2 / 9) * log(2) ** 2
        assert mJ >= 1 + 3 / 8 * mu * J - 1.5 * sig2 / mu   # the proved bound (Lemma M2)
        assert mJ <= 1 + J * log(4 / 3)  # Doob upper bound
    print("M: m_J exact for J<=10, integer unions match N m_J within 4^J+2^J; "
          "m_J (float):", ", ".join(f"J={J}: {v:.3f}" for J, v in rows),
          f"; tilted drift mu' = {mu:.5f}")


# ---------------------------------------------------------------- windows
def section_W():
    src = os.path.join(HERE, "orbitwin.c")
    exe = os.path.join(HERE, "scratch", "orbitwin_check")
    os.makedirs(os.path.join(HERE, "scratch"), exist_ok=True)
    subprocess.run(["gcc", "-O2", src, "-lgmp", "-o", exe], check=True)
    N = 2000000 if FULL else 100000
    seeds = [8, 14, 40, 64, 80, 82]
    import numpy as np
    H = {}
    procs = []
    for s in seeds:
        for d in (1, -1):
            out = os.path.join(HERE, "scratch", f"chk_{s}_{d}")
            procs.append(subprocess.Popen(["nice", "-n", "10", exe, str(s), str(N), str(d), out],
                                          stderr=subprocess.DEVNULL))
    for p in procs:
        assert p.wait() == 0
    small = {}
    for s in seeds:
        f = np.fromfile(os.path.join(HERE, "scratch", f"chk_{s}_1.bin"), dtype=np.uint64)
        b = np.fromfile(os.path.join(HERE, "scratch", f"chk_{s}_-1.bin"), dtype=np.uint64)
        assert len(f) == len(b) == N + 1
        H[s] = np.concatenate([b[::-1], f[1:]])
        # distinct hashes => distinct values => no return of s within the window
        assert len(np.unique(H[s])) == len(H[s]), s
        for d in (1, -1):
            for line in open(os.path.join(HERE, "scratch", f"chk_{s}_{d}.small")):
                t, v = map(int, line.split())
                small.setdefault(v, (s, t))
    # cross-check the C program against Python on the first steps
    x = y = 8
    for t in range(1, 60):
        x, y = T(x), Ti(y)
        assert small[x] == (8, t) and small[y] == (8, -t)
    for i, s in enumerate(seeds):
        for t in seeds[i + 1:]:
            # equal values have equal hashes, so an empty intersection proves disjointness
            assert len(np.intersect1d(H[s], H[t])) == 0, (s, t)
    # mutation: a window must meet itself shifted
    assert len(np.intersect1d(H[8][:1000], H[8][500:1500])) == 500

    sys.path.insert(0, os.path.join(HERE, "..", "..", "checks"))
    from perm_1932_smooth_rises import smooth_numbers, rise_graph
    g = rise_graph(smooth_numbers((2, 3, 5, 7, 11, 13, 17, 19), 11_859_211))
    assert len(g) == 56
    cyc = {1, 2, 3, 4, 5, 6, 7, 9} | {44, 59, 79, 105, 70, 93, 62, 83, 111, 74, 99, 66}
    ledger = {}
    for x in g:
        ledger[x] = "cycle" if x in cyc else (small[x][0] if x in small else None)
    tally = {}
    for v in ledger.values():
        tally[v] = tally.get(v, 0) + 1
    assert tally == {"cycle": 5, 8: 11, 14: 11, 40: 4, 64: 2, 80: 2, 82: 1, None: 20}, tally
    print(f"W: windows of +-{N} steps for 8,14,40,64,80,82: no returns, pairwise disjoint; "
          "19-smooth rise ledger", {str(k): v for k, v in tally.items()})


if __name__ == "__main__":
    section_A()
    section_C()
    section_M()
    section_W()
    print("ALL CHECKS PASSED")
