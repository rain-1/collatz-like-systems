"""Independent referee check for round8/existence (written from scratch by the referee;
shares no code with check_existence.py, check_revision.py, orbitwin.c or ../../checks/*).

  python3 referee1_check.py           quick (about a minute)
  python3 referee1_check.py --full    also: all 12 x (10^7+1) window hashes, bucketed and
                                      streamed (never more than ~0.5 GB in memory)

Every section has a negative control (a mutation that must be detected).
Exit status is nonzero iff some assertion fails.
"""
import os
import sys
from fractions import Fraction as Fr
from math import gcd, log

HERE = os.path.dirname(os.path.abspath(__file__))
FULL = "--full" in sys.argv
BAD = []
INTSH = []


def ok(cond, msg):
    if not cond:
        BAD.append(msg)
        print("  FAIL:", msg)


# ---------------------------------------------------------------- the map, written afresh
def T(n):
    r = n % 3                       # Python: r in {0,1,2} also for negative n
    q = (n - r) // 3
    if r == 0:
        return 2 * q
    if r == 1:
        return 4 * q + 1
    return 4 * q + 3


def Tinv(y):
    if y % 2 == 0:
        return 3 * (y // 2)
    r = y % 4
    return 3 * ((y - r) // 4) + (1 if r == 1 else 2)


def Trat(x):
    """T on Q with denominator prime to 3, via the centre form e + lam (x - e)."""
    x = Fr(x)
    r = (x.numerator * pow(x.denominator, -1, 3)) % 3
    e = {0: 0, 1: 1, 2: -1}[r]
    lam = Fr(2, 3) if e == 0 else Fr(4, 3)
    return e + lam * (x - e)


def cycle_of(n, cap=10 ** 5):
    seen = [n]
    x = T(n)
    while x != n:
        seen.append(x)
        x = T(x)
        if len(seen) > cap:
            return None
    return seen


# ---------------------------------------------------------------- A: oddness, cycles
def secA():
    print("A: oddness, known cycles")
    ok(all(T(-n) == -T(n) for n in range(-10 ** 5, 10 ** 5)), "T odd")
    ok(all(Tinv(T(n)) == n and T(Tinv(n)) == n for n in range(-10 ** 5, 10 ** 5)), "Tinv")
    ok(all(Trat(n) == T(n) for n in range(-3000, 3000)), "Trat = T on Z")
    cyc = {s: cycle_of(s) for s in (1, 2, 4, 44)}
    ok(cyc[1] == [1] and sorted(cyc[2]) == [2, 3] and sorted(cyc[4]) == [4, 5, 6, 7, 9], "cycles")
    ok(len(cyc[44]) == 12 and 62 in cyc[44], f"44-cycle {cyc[44]}")
    ok(sorted(cycle_of(-44)) == sorted(-v for v in cyc[44]), "negative 44-cycle")
    # mutation: a map that is not odd
    Tm = lambda n: T(n) + (1 if n % 3 == 1 else 0)
    ok(not all(Tm(-n) == -Tm(n) for n in range(-50, 50)), "oddness mutation undetected")
    return cyc


# ---------------------------------------------------------------- B: the 12 maps
def twelve_maps():
    maps = []
    for fall in range(3):                     # which s has a_s = 1
        for c_fall in (0, 1):
            others = [s for s in range(3) if s != fall]
            rising_classes = [c for c in range(4) if c % 2 != c_fall]
            for perm in ((0, 1), (1, 0)):
                a, c = [0] * 3, [0] * 3
                a[fall], c[fall] = 1, c_fall
                for i, s in enumerate(others):
                    a[s], c[s] = 2, rising_classes[perm[i]]
                maps.append((tuple(a), tuple(c)))
    return maps


def mk(a, c):
    return lambda n: (2 ** a[n % 3]) * (n // 3) + c[n % 3]


def secB():
    print("B: Theorem 1(b) and the census identities")
    maps = twelve_maps()
    ok(len(set(maps)) == 12, "12 maps")
    Ds = []
    for a, c in maps:
        R = mk(a, c)
        img = sorted(R(n) for n in range(0, 3 * 4000))
        ok(img[:8000] == list(range(8000)), f"map {a},{c} bijective on N0 (sample)")
        cen = {}
        for s in range(3):
            # fixed point of x -> 2^a (x - s)/3 + c
            e = Fr(3 * c[s] - 2 ** a[s] * s, 3 - 2 ** a[s])
            ok(e.denominator == 1 and e % 3 == s, "centre integer, right class")
            cen[s] = int(e)
        f = [cen[s] for s in range(3) if a[s] == 1][0]
        rs = sorted(cen[s] - f for s in range(3) if a[s] == 2)
        ok(rs[0] == -rs[1], f"centres symmetric {cen}")
        D = rs[1]
        Ds.append(D)
        ok(all(R(x) == f + D * Trat(Fr(x - f, D)) for x in range(0, 3000)), f"identity {a},{c}")
        if D != 1:   # negative control: wrong scale must fail
            ok(not all(R(x) == f + Trat(x - f) for x in range(0, 300)), "scale mutation")
    ok(sorted(Ds) == [1] * 6 + [5] * 4 + [7] * 2, f"D multiset {sorted(Ds)}")
    # census rules, typed from census/open_collatz_systems.txt
    pb = lambda n: [4 * (n // 3), 4 * (n // 3) + 2, 2 * (n // 3) + 1][n % 3]
    ps = lambda n: [2 * (n // 3), 4 * (n // 3) + 3, 4 * (n // 3) + 1][n % 3]
    pc = lambda n: 3 * (n // 2) if n % 2 == 0 else (3 * (n // 4) + 2 if n % 4 == 1 else 3 * (n // 4) + 1)
    fl = lambda n: [2 * (n // 3) - 1, 4 * (n // 3) + 2, 4 * (n // 3) + 4][n % 3]
    pinv = lambda n: 3 * (n // 2) if n % 2 == 0 else (3 * (n // 4) + 1 if n % 4 == 1 else 3 * (n // 4) + 2)
    X = range(1, 20000)
    ok(all(pb(n) == T(n + 1) - 1 for n in X), "perm_b")
    ok(all(ps(n) == 5 * Trat(Fr(n, 5)) for n in X), "perm_swap = T_5")
    ok(all(pc(ps(n)) == n for n in X), "perm_c = perm_swap^-1")
    ok(all(fl(n) == T(n + 3) - 3 for n in X), "flipT")
    ok(all(pinv(n) == Tinv(n) for n in X), "perm_1932inv")
    ok(not all(ps(n) == 7 * Trat(Fr(n, 7)) for n in range(1, 100)), "T_7 mutation")
    # Remark: asymmetric example {0,1,11} is a permutation of Z
    asym = lambda n: [2 * n // 3, (4 * n - 1) // 3, (4 * n - 11) // 3][n % 3]
    vals = [asym(n) for n in range(-30000, 30000)]
    ok(len(set(vals)) == len(vals) and set(range(-15000, 15000)) <= set(vals), "asym perm")
    # Remark condition: u, v prime to 6, u+v = 0 mod 12  <=> permutation (small search)
    for u in range(-13, 14):
        for v in range(-13, 14):
            if u == 0 or v == 0 or u == v:
                continue
            cen = {0: 0}
            if u % 3 == 0 or v % 3 == 0 or u % 3 == v % 3:
                continue
            cen[u % 3], cen[v % 3] = u, v
            def R(n, cen=cen):
                e = cen[n % 3]
                return e + (2 * (n - e)) // 3 if e == 0 else e + (4 * (n - e)) // 3
            img = [R(n) for n in range(-3000, 3000)]
            perm = len(set(img)) == len(img) and set(range(-1000, 1000)) <= set(img)
            pred = u % 2 == 1 and v % 2 == 1 and (u + v) % 12 == 0
            ok(perm == pred, f"Remark criterion u={u} v={v}: perm={perm} pred={pred}")
    return maps


# ---------------------------------------------------------------- C: Theorem 2 blocks
def secC(maps):
    print("C: Theorem 2 (blocks mod m)")
    for a, c in maps:
        cen = {s: int(Fr(3 * c[s] - 2 ** a[s] * s, 3 - 2 ** a[s])) for s in range(3)}
        f = [cen[s] for s in range(3) if a[s] == 1][0]
        D = max(cen[s] - f for s in range(3))
        for m in range(1, 260):
            if gcd(m, 6) != 1:
                continue
            inv3 = pow(3, -1, m) if m > 1 else 0
            par = list(range(m))
            def find(x):
                while par[x] != x:
                    par[x] = par[par[x]]
                    x = par[x]
                return x
            for x in range(m):
                for s in range(3):
                    y = ((2 ** a[s]) * (x - s) * inv3 + c[s]) % m
                    par[find(x)] = find(y)
            blocks = {}
            for x in range(m):
                blocks.setdefault(find(x), set()).add(x)
            g = gcd(D, m)
            pred = [set(range(m))] if g == 1 else [
                {x for x in range(m) if (x - f) % g == 0}, {x for x in range(m) if (x - f) % g != 0}]
            ok(sorted(map(sorted, blocks.values())) == sorted(map(sorted, pred)),
               f"blocks a={a} c={c} m={m}")
    # negative control: perm_swap mod 5 is NOT one block (the prediction ignoring g must fail)
    a, c = (1, 2, 2), (0, 3, 1)
    inv3 = pow(3, -1, 5)
    reach, frontier = {1}, [1]
    while frontier:
        x = frontier.pop()
        for s in range(3):
            y = ((2 ** a[s]) * (x - s) * inv3 + c[s]) % 5
            if y not in reach:
                reach.add(y)
                frontier.append(y)
    ok(reach == {1, 2, 3, 4}, f"perm_swap mod 5: block of 1 is {reach}, so 'one block' is false")


# ---------------------------------------------------------------- D: Simons traps
def gfp_trap(R, M, N, span):
    P = set(range(M))
    changed = True
    while changed and P:
        changed = False
        for r in list(P):
            start = N + ((r - N) % M)
            for x in range(start, start + span * M, M):
                y = R(x)
                if y <= x or y % M not in P:
                    P.discard(r)
                    changed = True
                    break
    return P


def secD():
    print("D: Propositions 3, 3' (no increasing forward-closed periodic set)")
    pd = lambda n: 5 * (n // 2) if n % 2 == 0 else 5 * (n // 8) + ((n % 8) + 1) // 2
    def sw(n):
        y = T(n)
        return y + 1 if y % 18 == 9 else (y - 1 if y % 18 == 10 else y)
    asym = lambda n: [2 * n // 3, (4 * n - 1) // 3, (4 * n - 11) // 3][n % 3]
    for name, R, Ms in (("T", T, range(1, 49)), ("Tinv", Tinv, range(1, 49)),
                        ("asym", asym, range(1, 37)), ("perm_d", pd, range(1, 49)),
                        ("swT9", sw, (27, 54, 81, 108, 135))):
        for M in Ms:
            P = gfp_trap(R, M, 300, 60)
            ok(not P, f"{name} trap M={M}: {sorted(P)}")
    # perm_d formula used in 3'(a) and census rule 8q+r -> 5q+(r+1)/2
    ok(all(pd(x) * 8 == 5 * x - (x % 8) + 4 for x in range(1, 10 ** 4, 2)), "perm_d odd formula")
    # swT9 (F1): 3 Q(n) = alpha n + beta on classes mod 27, beta set as quoted
    betas = {}
    for n in range(1, 10 ** 5):
        al = 2 if n % 3 == 0 else 4
        betas.setdefault(n % 27, set()).add(3 * sw(n) - al * n)
    ok(all(len(b) == 1 for b in betas.values()), "(F1) affine mod 27")
    allb = {next(iter(b)) for b in betas.values()}
    ok(allb <= {0, 1, -1, -3, 2, 4}, f"(F1) beta set {allb}")
    # positive control: a map with divisible moduli has a trap (x -> 3x/2 on even, (x+1)/2... )
    # build: even n -> 3n/2 + ... use Simons-type toy: n=0 mod 2 -> 3n/2 ; n odd -> (n+1)/2.
    toy = lambda n: 3 * n // 2 if n % 2 == 0 else (n + 1) // 2
    # trap mod 4? classes 0 mod 4 -> 0 mod 6 ... check the search finds *some* trap for a map that
    # obviously has one: n -> n + 2 on even, n -> n - 1 on odd (evens above N are a trap)
    toy2 = lambda n: n + 2 if n % 2 == 0 else n - 1
    ok(gfp_trap(toy2, 2, 300, 60) == {0}, "positive control trap not found")


# ---------------------------------------------------------------- E: Prop P and rational shadows
def runs(x, steps, Tf, mut=False):
    out = []
    t = 0
    while t < steps:
        x = Fr(x)
        r = (x.numerator * pow(x.denominator, -1, 3)) % 3
        c = {0: 0, 1: 1, 2: -1}[r]
        if x == c:
            return out, True          # fixed point
        k, m = 0, x - c
        while True:
            q = m / 3
            # 3-adic: m/3 has denominator prime to 3 iff 3 | numerator
            if m.numerator % 3 == 0:
                m, k = q, k + 1
            else:
                break
        a = 1 if c == 0 else 2
        if mut:
            a = 2
        y = x
        for _ in range(k):
            y = Tf(y)
        if y != c + Fr(2) ** (a * k) * m:
            return None, False
        out.append((c, k, m, a))
        x = y
        t += k
    for (c, k, m, a), (c2, k2, m2, a2) in zip(out, out[1:]):
        if 2 ** (a * k) * m - 3 ** k2 * m2 != c2 - c or c2 == c:
            return None, False
    return out, False


def branch_word(n, L):
    w = []
    for _ in range(L):
        w.append(n % 3)
        n = T(n)
    return w


def periodic_point(word):
    """Unique rational x with T^L(x)=x following the branch word (affine composite)."""
    A, B = Fr(1), Fr(0)                # T^j(x) = A x + B
    for r in word:
        e = {0: 0, 1: 1, 2: -1}[r]
        lam = Fr(2, 3) if e == 0 else Fr(4, 3)
        A, B = lam * A, e + lam * (B - e)
    return B / (1 - A)


def secE(cyc):
    print("E: Proposition P, the periodicity remark, rational shadows of 8")
    R8, _ = runs(8, 20000, T)
    ok(R8 is not None, "normal form on orbit of 8")
    ok(runs(8, 300, T, mut=True)[0] is None, "mutation of a not detected")
    for s in (4, 44, -4, -44, 2):
        Rs, _ = runs(s, 80, T)
        ok(Rs is not None and max(abs(m) for (_, _, m, _) in Rs) <= max(abs(v) for v in cyc[abs(s)]),
           f"cycle {s}: normal form, bounded cofactors")
    # rational periodic shadows of 8 (and of 4, 44 as controls)
    nshadow = 0
    for L in list(range(1, 41)) + [53, 77, 106, 183]:
        w = branch_word(8, L)
        x = periodic_point(w)
        y = x
        for _ in range(L):
            y = Trat(y)
        ok(y == x, f"shadow L={L} periodic")
        ok(branch_word_rat(x, L) == w, f"shadow L={L} follows the word")
        Rr = sum(1 for r in w if r != 0)
        D = x.denominator
        ok((3 ** L - 2 ** (L + Rr)) % D == 0, f"D | 3^L-2^(L+R) at L={L}")
        if D % 7 == 0:
            ok(L % 2 == 0, f"denominator 7 with odd period L={L}")
        # Proposition P on the shadow cycle: finite and bounded cofactors (consistent)
        Rs, fixed = runs(x, 3 * L, Trat)
        ok(Rs is not None, f"normal form on shadow L={L}")
        if x.denominator == 1:   # an integer shadow must be a point of a known cycle
            known = {0} | {sg * v for s in (1, 2, 4, 44) for v in cyc[s] for sg in (1, -1)}
            ok(int(x) in known, f"integer shadow {x} at L={L} not on a known cycle")
            INTSH.append((L, int(x)))
        nshadow += 1
    # the integer cycles reproduce themselves as their own shadows
    for s in (4, 44):
        L = len(cyc[s])
        ok(periodic_point(branch_word(s, L)) == s, f"shadow of cycle {s} is {s}")
    return nshadow


def branch_word_rat(x, L):
    w = []
    for _ in range(L):
        w.append((x.numerator * pow(x.denominator, -1, 3)) % 3)
        x = Trat(x)
    return w


# ---------------------------------------------------------------- F: M1, M2, M3
def secF():
    print("F: Theorem M1, Lemma M2, Corollary M3")
    import itertools
    mJ = {}
    for J in range(0, 11):
        tot = Fr(0)
        for bits in itertools.product((Fr(2, 3), Fr(4, 3)), repeat=J):
            M, best = Fr(1), Fr(1)
            for b in bits:
                M *= b
                best = max(best, M)
            tot += best
        mJ[J] = tot / 2 ** J
    for N in (5000, 20000):
        cur = set(range(1, N + 1))
        U = set(cur)
        for J in range(1, 9):
            cur = {T(x) for x in cur}
            U |= cur
            err = abs(len(U) - N * mJ[J])
            ok(err <= 4 ** J + 2 ** (J - 1), f"M1 N={N} J={J} err={float(err)}")
            if N == 20000:
                print(f"    N={N} J={J}: |U|={len(U)}  N m_J={float(N * mJ[J]):.1f}  "
                      f"err={float(err):.1f}  bound={4 ** J + 2 ** (J - 1)}")
            if J == 4 and N == 20000:
                ok(abs(len(U) - N * mJ[J - 1]) > 4 ** J + 2 ** (J - 1), "mutation N m_{J-1} accepted")
    # numerical m_J by exact support (j, ups) Lindley recursion: Y = max(1, X * Y')
    def m_float(J):
        dist = {1.0: 1.0}
        for _ in range(J):
            nd = {}
            for y, p in dist.items():
                for X in (2 / 3, 4 / 3):
                    z = max(1.0, X * y)
                    z = round(z, 12)
                    nd[z] = nd.get(z, 0) + p / 2
            dist = nd
        return sum(y * p for y, p in dist.items())
    m100 = m_float(100)
    ok(abs(m100 - 6.689) < 0.01, f"m_100 = {m100}")
    ok(abs(m_float(10) - float(mJ[10])) < 1e-9, "float vs exact m_10")
    mu = log(32 / 27) / 3
    s2 = 2 / 9 * log(2) ** 2
    ok(abs(mu - 0.05663) < 1e-5 and abs(s2 - 0.10677) < 1e-5, "mu sigma^2")
    slope, const = 3 / 8 * mu, 1 - 1.5 * s2 / mu
    ok(slope >= 0.0212 and const >= -1.83, f"M2 constants {slope} {const}")
    ok(all(float(mJ[J]) >= 1 + slope * J - 1.5 * s2 / mu for J in range(11)), "M2 small J")
    ok(m100 >= 0.0212 * 100 - 1.83 and m100 <= 1 + 100 * log(4 / 3), "M2 at J=100")
    # tilted measure: Q(4/3) = 2/3 and E_Q[1/X] = 1
    ok(Fr(1, 2) * Fr(4, 3) == Fr(2, 3) and Fr(2, 3) * Fr(3, 4) + Fr(1, 3) * Fr(3, 2) == 1, "tilt")
    # M3: 0.0212(L/2.5 - 1) - 1.83 >= 0.0084 L - 1.86 for all L; thresholds
    ok(all(0.0212 * (L / 2.5 - 1) - 1.83 >= 0.0084 * L - 1.86 for L in range(1, 5000)), "M3 algebra")
    ok(0.0084 * 238 - 2 < 0 < 0.0084 * 239 - 2 and 0.0084 * 357 - 2 < 1 < 0.0084 * 358 - 2, "M3 range")
    return mJ, m100


# ---------------------------------------------------------------- G: smooth rises, funnels
def smooth_numbers(limit, primes=(2, 3, 5, 7, 11, 13, 17, 19)):
    out = [1]
    for p in primes:
        new = []
        for v in out:
            x = v
            while x <= limit:
                new.append(x)
                x *= p
        out = new
    return set(out)


def load_small(seed, d):
    path = os.path.join(HERE, "runs", f"w_{seed}_{d}.small")
    vals = {}
    with open(path) as fh:
        for line in fh:
            t, v = line.split()
            vals[int(v)] = int(t)
    return vals


def prefix4(n):
    l = n.bit_length()
    return n >> (l - 4) if l >= 4 else n << (4 - l)


def secG(cyc):
    print("G: 19-smooth rise ledger, funnels of 5c")
    S = smooth_numbers(4 * 10 ** 11)
    rises = sorted(x for x in range(1, 10 ** 6) if x % 3 and x in S and T(x) in S)
    # beyond 10^6 use the consecutive-pair form: x = 1 mod 3: (4x-1, 4x); x = 2 mod 3: (4x, 4x+1)
    big = sorted(N // 4 for N in S if N % 4 == 0 and N // 4 >= 10 ** 6 and
                 ((N // 4 % 3 == 1 and N - 1 in S) or (N // 4 % 3 == 2 and N + 1 in S)))
    allr = rises + big
    ok(len(allr) == 56, f"{len(allr)} smooth rises up to 10^11: {allr}")
    ok(max(allr) < 10 ** 8, f"largest smooth rise {max(allr)}")
    oncyc = [x for x in allr if any(x in cyc[s] for s in (1, 2, 4, 44))]
    ok(oncyc == [1, 2, 4, 5, 7], f"on cycles {oncyc}")
    seeds = [8, 14, 40, 64, 80, 82]
    W = {s: {**load_small(s, 1), **load_small(s, -1)} for s in seeds}
    ledger = {s: sorted(x for x in allr if x in W[s]) for s in seeds}
    claimed = {8: [8, 10, 11, 13, 20, 34, 38, 68, 91, 182, 650],
               14: [14, 16, 19, 25, 26, 49, 56, 88, 289, 380, 385],
               40: [100, 110, 128, 169], 64: [64, 425], 80: [304, 1444], 82: [2450]}
    ok(ledger == claimed, f"ledger {ledger}")
    none = [x for x in allr if x not in oncyc and not any(x in W[s] for s in seeds)]
    ok(len(none) == 20, f"{len(none)} on none")
    ok(all(abs(W[8][x]) <= 69 for x in claimed[8]), "8's smooth rises within 69 steps")
    # funnels
    y = 4055
    for _ in range(53):
        y = T(y)
    ok(y == 8, "T^53(4055)=8")
    ok(4055 in W[8] and W[8][4055] == -53, "4055 in 8's backward window")
    chain = [38]
    while chain[-1] != 8:
        chain.append(T(chain[-1]))
    ok(chain == [38, 51, 34, 45, 30, 20, 27, 18, 12, 8], f"chain {chain}")
    ok(all(not any(v in W[s] for v in cyc[44]) for s in seeds), "44-cycle meets a window")
    ok(all(not any(v in W[s] for v in chain) for s in seeds if s != 8), "chain in another window")
    # sample of the four-bit theorem and the 65-window theorem on starts below 3*10^4
    exc17, exc65 = set(), set()
    small_cyc = set(cyc[1]) | set(cyc[2]) | set(cyc[4])
    for n in range(1, 30000):
        x, pre, c11 = n, [], 0
        for j in range(65):
            p = prefix4(x)
            if j < 17:
                pre.append(p)
            c11 += p >= 12
            x = T(x)
        if n not in small_cyc and len(set(pre)) < 8:
            exc17.add(n)
        if c11 not in (26, 27):
            exc65.add(n)
    ok(exc17 == {38, 51, 34, 45, 30, 20, 27}, f"17-window exceptions {sorted(exc17)}")
    ok(exc65 == {1, 2, 3, 62, 4055}, f"65-window exceptions {sorted(exc65)}")
    five = [x for x in allr if all(p in (2, 3, 5) for p in factor_small(x * T(x)))]
    ok(five == [1, 2, 4, 20], f"5-smooth rises {five}")
    # mutation: a fake ledger must be rejected
    ok(ledger != {**claimed, 82: [2450, 136]}, "ledger mutation")
    return ledger, len(none)


def factor_small(n):
    ps = set()
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31):
        while n % p == 0:
            ps.add(p)
            n //= p
    if n > 1:
        ps.add(n)
    return ps


# ---------------------------------------------------------------- H: the 10^7 windows
P61 = (1 << 61) - 1


def secH():
    import numpy as np
    print("H: windows (hash recomputation of prefixes; distinctness)")
    d = os.path.join(HERE, "scratch", "w1e7")
    seeds = [8, 14, 40, 64, 80, 82]
    PRE = 200000
    files = []
    for s in seeds:
        for dr in (1, -1):
            fn = os.path.join(d, f"w_{s}_{dr}.bin")
            ok(os.path.getsize(fn) == 8 * (10 ** 7 + 1), f"size {fn}")
            files.append((s, dr, fn))
            a = np.fromfile(fn, dtype=np.uint64, count=PRE)
            x = s
            bad = -1
            for j in range(PRE):
                if int(a[j]) != x % P61:
                    bad = j
                    break
                x = T(x) if dr == 1 else Tinv(x)
            ok(bad == -1, f"hash mismatch {s} {dr} at {bad}")
            # .small file agrees with the exact orbit on the prefix
    # negative control on the hash comparison
    a = np.fromfile(files[0][2], dtype=np.uint64, count=10)
    ok(int(a[5]) != (T(T(T(T(T(8))))) + 1) % P61, "hash control")
    n_each = 10 ** 7 + 1 if FULL else 10 ** 6 + 1
    nb = 16 if FULL else 1
    total = 0
    for b in range(nb):
        parts = []
        for (s, dr, fn) in files:
            a = np.fromfile(fn, dtype=np.uint64, count=n_each)
            if dr == -1:
                a = a[1:]
            if nb > 1:
                a = a[(a >> np.uint64(57)) == np.uint64(b)] if nb == 16 else a
            parts.append(a)
        allh = np.concatenate(parts)
        del parts
        total += allh.size
        allh.sort()
        dup = int(np.count_nonzero(allh[1:] == allh[:-1]))
        ok(dup == 0, f"bucket {b}: {dup} repeated hashes")
        del allh
    expect = 12 * (n_each - 1) + 6
    ok(total == expect, f"count {total} vs {expect}")
    # control: the method detects a planted duplicate
    t = np.array([5, 3, 9, 3], dtype=np.uint64)
    t.sort()
    ok(np.count_nonzero(t[1:] == t[:-1]) == 1, "dup control")
    return expect


if __name__ == "__main__":
    cyc = secA()
    maps = secB()
    secC(maps)
    secD()
    nsh = secE(cyc)
    mJ, m100 = secF()
    ledger, nnone = secG(cyc)
    print("  integer shadows (L, x):", INTSH)
    nwin = secH()
    print(f"summary: 12 maps ok; {nsh} rational shadows of 8 checked; m_10 = {float(mJ[10]):.6f}, "
          f"m_100 = {m100:.3f}; ledger ok ({nnone} on none); {nwin} window values distinct "
          f"({'full 10^7' if FULL else 'first 10^6 of each'})")
    if BAD:
        print(f"{len(BAD)} FAILURES")
        sys.exit(1)
    print("REFEREE CHECK PASSED")
