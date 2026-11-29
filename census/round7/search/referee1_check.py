"""Referee 1, independent checks for round7/search.  Written from scratch: it imports
nothing from this folder except to read logs.  Run:  ./.venv/bin/python referee1_check.py
Exit status 0 iff every check passes; failures are listed (the script continues).

R1  arithmetic facts: T bijection, the four cycles, permswap cycle, orbit positions,
    10^5 forward steps of 8 without return.
R2  an independent exact inclusion checker (carry product, q' = 0 inside the BFS,
    no separate zero case), tested against brute force on random DFAs (msb, lsb, mix).
R3  known separators of other maps verified with R2 and direct iteration; unions of
    cycles of T closed; broken cycles rejected.
R4  an independent SAT encoding (exactly-one node states, NO symmetry breaking, Glucose4
    instead of CaDiCaL): N_min(<=k) recomputed and compared with logs/nmin_*.out,
    periodic controls, CEGAR finds known separators, and UNSAT of sampled CEGAR
    instances (N = 3000, 300 + 300 labels) for T.
R5  Lemma N(b): minimal DFAs of L_N, and consistency with the logged N_min.
R6  Lemma A on a map with a known separator (perm12): S meets orbits as up-sets.
R7  the wandering set D4: exact for j <= 11 (pruned product), failure at j = 12,
    brute-force collision times.
R8  numerical claims of the README read off the logs (ratios, orbit positions).
"""
import glob
import itertools
import json
import os
import random
import re
import sys
import time
from collections import deque

from pysat.solvers import Glucose4

HERE = os.path.dirname(os.path.abspath(__file__))
FAIL = []
NOK = 0


def check(cond, msg):
    global NOK
    if cond:
        NOK += 1
    else:
        FAIL.append(msg)
        print("FAIL:", msg, flush=True)


def section(s):
    print(f"[{time.strftime('%H:%M:%S')}] {s}", flush=True)


# ------------------------------------------------------------------ maps (own)
def T(n):
    q, r = divmod(n, 3)
    if r == 0:
        return 2 * q
    if r == 1:
        return 4 * q + 1
    return 4 * q + 3


def Tinv(n):
    if n % 2 == 0:
        return 3 * (n // 2)
    if n % 4 == 1:
        return 3 * ((n - 1) // 4) + 1
    return 3 * ((n - 3) // 4) + 2


def SW(n):  # permswap: 3q->2q, 3q+1->4q+3, 3q+2->4q+1
    q, r = divmod(n, 3)
    return (2 * q, 4 * q + 3, 4 * q + 1)[r]


def Ft(t):  # shiftT_s8.md: F_t(3q)=2q+t, F_t(3q+1)=F_t(3q+2)=4q+6-t
    def f(n):
        q, r = divmod(n, 3)
        return 2 * q + t if r == 0 else 4 * q + 6 - t
    return f


sys.path.insert(0, os.path.join(HERE, "..", "..", "round3", "divergence"))
import systems as S3  # noqa: E402  (reference step functions of round 3)


def branches_of(f, P):
    """(u, r0, v, s): f(u q + r0) = v q + s for all q >= 0, derived by sampling f and
    checked on many q (own derivation, independent of maps.py)."""
    out = []
    for r in range(P):
        r0 = r if r else P
        y0, y1 = f(r0), f(r0 + P)
        v, s = y1 - y0, y0
        rnd = random.Random(r)
        qs = list(range(0, 300)) + [rnd.randrange(10 ** 25) for _ in range(50)]
        assert all(f(r0 + P * q) == s + v * q for q in qs), ("not affine", r)
        assert v > 0 and s >= 1
        out.append((P, r0, v, s))
    return out


# ---------------------------------------------------------------- automata (own)
def lsbdigits(n, b):
    d = []
    while n:
        n, e = divmod(n, b)
        d.append(e)
    return d


class DFA:
    """form 'msb': MSB-first on floor(n/M) from start[n % M]; 'lsb': LSB-first on n."""

    def __init__(self, b, delta, acc, form, M=1, start=None):
        self.b, self.delta, self.acc, self.form, self.M = b, delta, set(acc), form, M
        self.start = list(start) if start is not None else [0] * M
        self.k = len(delta)
        if form == "msb":
            assert all(delta[s][0] == s for s in set(self.start))
        else:
            assert M == 1 and all((p in self.acc) == (delta[p][0] in self.acc) for p in range(self.k))

    def mem(self, n):
        if self.form == "lsb":
            p = 0
            for e in lsbdigits(n, self.b):
                p = self.delta[p][e]
            return p in self.acc
        p = self.start[n % self.M]
        for e in reversed(lsbdigits(n // self.M, self.b)):
            p = self.delta[p][e]
        return p in self.acc


def lsb_reader(S, c):
    """(init, step, accepts) reading floor(n/M) LSB first for n = c (mod M)."""
    if S.form == "lsb":
        return 0, (lambda p, e: S.delta[p][e]), (lambda p: p in S.acc), (lambda p: False)
    pre = {}
    for p in range(S.k):
        for e in range(S.b):
            pre.setdefault((e, S.delta[p][e]), []).append(p)

    def step(R, e):
        return frozenset(p for t in R for p in pre.get((e, t), ()))
    s0 = S.start[c]
    return frozenset(S.acc), step, (lambda R: s0 in R), (lambda R: len(R) == 0)


def pair_search(S, a1, c1, a2, c2, u, v, want1, want2, budget=5_000_000):
    """Exists q >= 0 with [S(M(u q + a1) + c1) == want1] and [S(M(v q + a2) + c2) == want2]?
    Returns such q or None.  q = 0 is the all-zero path (carries flush), not a special case."""
    b = S.b
    i1, st1, f1, dead1 = lsb_reader(S, c1)
    i2, st2, f2, dead2 = lsb_reader(S, c2)
    node0 = (a1, a2, i1, i2)
    par = {node0: None}
    dq = deque([node0])
    while dq:
        nd = dq.popleft()
        k1, k2, s1, s2 = nd
        if k1 == 0 and k2 == 0 and f1(s1) == want1 and f2(s2) == want2:
            ds = []
            while par[nd] is not None:
                nd, e = par[nd]
                ds.append(e)
            q = 0
            for e in ds:          # collected from the top digit down
                q = q * b + e
            return q
        for e in range(b):
            t1, t2 = u * e + k1, v * e + k2
            n1 = st1(s1, t1 % b)
            n2 = st2(s2, t2 % b)
            if want1 and dead1(n1):
                continue
            if want2 and dead2(n2):
                continue
            nxt = (t1 // b, t2 // b, n1, n2)
            if nxt not in par:
                par[nxt] = (nd, e)
                if len(par) > budget:
                    raise RuntimeError("budget")
                dq.append(nxt)
    return None


def inclusion_witness(S, brs, f):
    """x >= 1 with x in S and f(x) not in S, or None.  Exact for affine-on-classes f."""
    M = S.M
    for (u, r0, v, s) in brs:
        for t in range(M):
            X0, Y0 = u * t + r0, v * t + s
            q = pair_search(S, X0 // M, X0 % M, Y0 // M, Y0 % M, u, v, True, False)
            if q is not None:
                x = u * (M * q + t) + r0
                check(f(x) == v * (M * q + t) + s and S.mem(x) and not S.mem(f(x)),
                      "inclusion witness genuine")
                return x
    return None


def rand_dfa(rnd, b, k, form, M=1):
    while True:
        d = [[rnd.randrange(k) for _ in range(b)] for _ in range(k)]
        if form == "lsb":
            # acceptance constant on the functional graph of digit 0
            lab = {}
            for p in range(k):
                seen, x = [], p
                while x not in seen:
                    seen.append(x)
                    x = d[x][0]
                cyc = min(seen[seen.index(x):])
                lab[p] = cyc
            val = {c: rnd.random() < 0.5 for c in set(lab.values())}
            return DFA(b, d, [p for p in range(k) if val[lab[p]]], "lsb")
        st = [rnd.randrange(k) for _ in range(M)]
        for s in st:
            d[s][0] = s
        if all(d[s][0] == s for s in st):
            return DFA(b, d, [p for p in range(k) if rnd.random() < 0.5], "msb", M, st)


def brute_witness(S, f, lim):
    for x in range(1, lim):
        if S.mem(x) and not S.mem(f(x)):
            return x
    return None


def finite_set_dfa(F, b, comp=False):
    """MSB DFA for a finite set F (or its complement), built from value classes."""
    N = max(F)
    idx = {v: v for v in range(N + 1)}
    BIG = N + 1
    delta = []
    for v in range(N + 1):
        delta.append([(v * b + e) if v * b + e <= N else BIG for e in range(b)])
    delta.append([BIG] * b)
    acc = [v for v in range(1, N + 1) if (v in F) != comp] + ([BIG] if comp else [])
    return DFA(b, delta, acc, "msb")


# ================================================================== R1
section("R1 arithmetic facts")
check(all(Tinv(T(n)) == n and T(Tinv(n)) == n for n in range(1, 200001)), "T bijection on [1,2e5]")
CYC = [[1], [2, 3], [4, 5, 7, 9, 6], [44, 59, 79, 105, 70, 93, 62, 83, 111, 74, 99, 66]]
for c in CYC:
    check(all(T(c[i]) == c[(i + 1) % len(c)] for i in range(len(c))), f"cycle {c[:3]}")
x, sw = 8, [8]
while True:
    x = SW(x)
    if x == 8:
        break
    sw.append(x)
check(len(sw) == 11 and max(sw) == 27 and 11 in sw, f"permswap cycle through 8: {sw}")
pos = {}
x = 8
for j in range(1, 100001):
    x = T(x)
    check(x != 8, "8 returns") if x == 8 else None
    if x < 10 ** 6:
        pos.setdefault(x, j)
check(8 not in pos, "no return of 8 in 1e5 steps")
x = 8
for j in range(1, 3001):
    x = Tinv(x)
    if x < 10 ** 6:
        pos.setdefault(x, -j)
claimed = {129: 12, 243: -17, 273: -19, 511: 24, 681: 25, 15: 2, 27: -3, 30: -5, 45: -6,
           55: 9, 57: -10, 11: 1}
for v, j in claimed.items():
    check(pos.get(v) == j, f"orbit position {v}: claimed {j}, found {pos.get(v)}")
y = 32
for _ in range(12):
    y = T(y)
check(y == 8, "T^12(32) = 8")
y = 4055
for _ in range(53):
    y = T(y)
check(y == 8, "T^53(4055) = 8")
for v in (3, 40, 75, 142, 224, 258):
    check(v not in pos, f"{v} not within |j| <= 3000 of the orbit of 8")

# ================================================================== R2
section("R2 own exact checker vs brute force")
BR_T = branches_of(T, 3)
check(BR_T == [(3, 3, 2, 2), (3, 1, 4, 1), (3, 2, 4, 3)], f"T branches {BR_T}")
BR_SW = branches_of(SW, 3)
rnd = random.Random(424242)
nv = nc = 0
for trial in range(400):
    form = rnd.choice(["msb", "lsb", "mix"])
    b = rnd.choice([2, 3, 4, 6])
    k = rnd.randint(1, 4)
    if form == "mix":
        M = rnd.choice([2, 3, 4, 6, 9])
        S = rand_dfa(rnd, b, k, "msb", M)
    else:
        S = rand_dfa(rnd, b, k, form)
    f, brs = rnd.choice([(T, BR_T), (SW, BR_SW)])
    w = inclusion_witness(S, brs, f)
    bw = brute_witness(S, f, 4000)
    if w is None:
        nc += 1
        check(bw is None, f"own checker says closed, brute force finds {bw}")
    else:
        nv += 1
check(nv > 100 and nc > 30, f"enough violating ({nv}) and closed ({nc}) random instances")
print("  random DFAs: violating", nv, "closed", nc)

# R2b: the author's exact.violation against this checker on random mixed forms (the
# folder's own check compares mixed forms with nothing but the validation finds).
sys.path.insert(0, HERE)
import exact as AUTH  # noqa: E402
import maps as AMAPS  # noqa: E402
nmix = nagree = 0
for trial in range(300):
    b, k, M = rnd.choice([2, 3]), rnd.randint(1, 4), rnd.choice([2, 3, 4, 6, 9, 12, 36])
    S = rand_dfa(rnd, b, k, "msb", M)
    f, brs, amp = rnd.choice([(T, BR_T, AMAPS.T), (SW, BR_SW, AMAPS.SWAP)])
    mine = inclusion_witness(S, brs, f)
    theirs = AUTH.violation(AUTH.Auto(b, S.delta, S.acc, "msb", M, S.start), amp)
    nmix += 1
    nagree += (mine is None) == (theirs is None)
    if (mine is None) != (theirs is None):
        check(False, f"author's violation disagrees on mix M={M}: mine {mine}, theirs {theirs}")
check(nagree == nmix, "author's checker agrees on random mixed forms")
print("  author's exact.violation agrees with mine on", nagree, "of", nmix, "random mixed forms")

# ================================================================== R3
section("R3 known separators, unions of cycles")
for r in range(1, 5):
    for comb in itertools.combinations(CYC, r):
        F = set(x for c in comb for x in c)
        for b in (2, 3):
            for comp in (False, True):
                S = finite_set_dfa(F, b, comp)
                check(all(S.mem(n) == ((n in F) != comp) for n in range(1, 400)), "finite DFA")
                check(inclusion_witness(S, BR_T, T) is None, f"union of cycles {sorted(F)[:4]} comp={comp}")
for c in CYC[2:]:
    for drop in c:
        S = finite_set_dfa(set(c) - {drop}, 2)
        check(inclusion_witness(S, BR_T, T) is not None, f"broken cycle minus {drop} rejected")
# A separator for T may not be a finite union of cycles: cofinite-type tests
S = finite_set_dfa({8}, 2, comp=True)        # everything but 8: fails because T^-1(8) -> 8
check(inclusion_witness(S, BR_T, T) == Tinv(8), "complement of {8} fails exactly at T^-1(8)")


def classes_dfa(M, cls):
    """union of classes mod M, mix form over base 2 with two absorbing states."""
    st = [0 if c in cls else 1 for c in range(M)]
    return DFA(2, [[0, 0], [1, 1]], [0], "msb", M, st)


def verify_sep(name, S, f, brs, seed, lim=100000, steps=3000):
    check(not S.mem(seed) and S.mem(f(seed)), f"{name}: seed labels")
    check(inclusion_witness(S, brs, f) is None, f"{name}: exact inclusion")
    check(brute_witness(S, f, lim) is None, f"{name}: brute force to {lim}")
    r = random.Random(11)
    big = 0
    for _ in range(400):
        x = r.randrange(1, 10 ** 40)
        if S.mem(x):
            big += 1
            for _ in range(60):
                y = f(x)
                if not S.mem(y):
                    check(False, f"{name}: iteration leaves S at {x}")
                    break
                x = y
    x = f(seed)
    for _ in range(steps):
        if not S.mem(x) or x == seed:
            check(False, f"{name}: orbit of the seed leaves S")
            break
        x = f(x)


perm12 = S3.get("perm12_s7")["step"]
BR_P12 = branches_of(perm12, 12)
SEP_P12 = classes_dfa(12, {1, 5, 9, 11})
verify_sep("perm12 {1,5,9,11} mod 12", SEP_P12, perm12, BR_P12, 7)
fx10 = S3.get("fx10_64_s7")["step"]
BR_FX = branches_of(fx10, 64)
xs = 7
for _ in range(11):
    xs = fx10(xs)
SEP_FX = classes_dfa(64, {10, 20, 21, 42, 53, 55})
verify_sep("fx10 trap mod 64 (seed T^11(7))", SEP_FX, fx10, BR_FX, xs)
race = S3.get("race_s21")["step"]
BR_RACE = branches_of(race, 210)
# base 6 LSB: first nonzero digit is 3  <=>  v2(n) < v3(n)
SEP_RACE = DFA(6, [[0, 2, 2, 1, 2, 2], [1] * 6, [2] * 6], [1], "lsb")


def v(n, p):
    c = 0
    while n % p == 0:
        n //= p
        c += 1
    return c


check(all(SEP_RACE.mem(n) == (v(n, 2) < v(n, 3)) for n in range(1, 5000)), "race DFA = {v2<v3}")
# {v2<v3} is the round-3 divergence certificate: forward closed and CONTAINING 21 (it is not
# a separator in this folder's sense, which must exclude the seed).
check(SEP_RACE.mem(21) and inclusion_witness(SEP_RACE, BR_RACE, race) is None, "race {v2<v3} closed")
check(brute_witness(SEP_RACE, race, 100000) is None, "race {v2<v3} brute force")
# a DFA claimed to be a separator must also fail when it is one: perturb each one
for name, S, f, brs in [("perm12", classes_dfa(12, {1, 5, 9}), perm12, BR_P12),
                        ("fx10", classes_dfa(64, {10, 20, 21, 42, 53}), fx10, BR_FX)]:
    check(inclusion_witness(S, brs, f) is not None, f"{name}: perturbed separator rejected")

# ================================================================== R4
section("R4 own SAT encoding")


class Enc:
    def __init__(self, k, b, form, M=1):
        self.k, self.b, self.form, self.M = k, b, form, M
        self.n = 0
        self.s = Glucose4()
        self.d = [[[self.new() for _ in range(k)] for _ in range(b)] for _ in range(k)]
        self.a = [self.new() for _ in range(k)]
        for p in range(k):
            for e in range(b):
                self.exactly_one(self.d[p][e])
        if form == "msb":
            self.s.add_clause([self.d[0][0][0]])
        elif form == "lsb":
            for p in range(k):
                for q in range(k):
                    self.s.add_clause([-self.d[p][0][q], -self.a[p], self.a[q]])
                    self.s.add_clause([-self.d[p][0][q], self.a[p], -self.a[q]])
        else:
            self.z = [[self.new() for _ in range(k)] for _ in range(M)]
            for c in range(M):
                self.exactly_one(self.z[c])
                for p in range(k):
                    self.s.add_clause([-self.z[c][p], self.d[p][0][p]])
        self.node = {}
        self.lit = {}

    def new(self):
        self.n += 1
        return self.n

    def exactly_one(self, xs):
        self.s.add_clause(xs)
        for i in range(len(xs)):
            for j in range(i + 1, len(xs)):
                self.s.add_clause([-xs[i], -xs[j]])

    def state(self, root, w):
        key = (root, w)
        if key in self.node:
            return self.node[key]
        if not w:
            if root is None:
                xs = [self.new() for _ in range(self.k)]
                self.s.add_clause([xs[0]])
                for p in range(1, self.k):
                    self.s.add_clause([-xs[p]])
            else:
                xs = self.z[root]
        else:
            par = self.state(root, w[:-1])
            xs = [self.new() for _ in range(self.k)]
            self.exactly_one(xs)
            e = w[-1]
            for p in range(self.k):
                for q in range(self.k):
                    self.s.add_clause([-par[p], -self.d[p][e][q], xs[q]])
        self.node[key] = xs
        return xs

    def L(self, n):
        if n in self.lit:
            return self.lit[n]
        if self.form == "lsb":
            xs = self.state(None, tuple(lsbdigits(n, self.b)))
        elif self.form == "msb":
            xs = self.state(None, tuple(reversed(lsbdigits(n, self.b))))
        else:
            xs = self.state(n % self.M, tuple(reversed(lsbdigits(n // self.M, self.b))))
        y = self.new()
        for p in range(self.k):
            self.s.add_clause([-xs[p], -self.a[p], y])
            self.s.add_clause([-xs[p], self.a[p], -y])
        self.lit[n] = y
        return y

    def model(self):
        m = set(l for l in self.s.get_model() if l > 0)
        K, B = self.k, self.b
        d = [[next(q for q in range(K) if self.d[p][e][q] in m) for e in range(B)] for p in range(K)]
        acc = [p for p in range(K) if self.a[p] in m]
        if self.form == "mix":
            st = [next(q for q in range(K) if self.z[c][q] in m) for c in range(self.M)]
            return DFA(B, d, acc, "msb", self.M, st)
        return DFA(B, d, acc, self.form)


def my_nmin_le(f, seed, k, b, form, M=1, nmax=5000):
    """least N with no DFA of <= k states (no reachability, no symmetry breaking)
    satisfying f(seed) in S, seed not in S, x in S => f(x) in S for x <= N."""
    E = Enc(k, b, form, M)
    E.s.add_clause([E.L(f(seed))])
    E.s.add_clause([-E.L(seed)])
    if not E.s.solve():
        E.s.delete()
        return 0
    S = E.model()
    for x in range(1, nmax + 1):
        E.s.add_clause([-E.L(x), E.L(f(x))])
        if S.mem(x) and not S.mem(f(x)):
            if not E.s.solve():
                E.s.delete()
                return x
            S = E.model()
    E.s.delete()
    return None


def logged(name):
    rows = [json.loads(l) for l in open(os.path.join(HERE, "logs", name)) if l.startswith("{")]
    cum, mx = {}, 0
    for r in sorted(rows, key=lambda r: r["k"]):
        mx = max(mx, r["nmin"])
        cum[r["k"]] = mx
    return cum


for (b, form, M, kmax, fname) in [(2, "msb", 1, 9, "nmin_T_2msb.out"), (3, "lsb", 1, 8, "nmin_T_3lsb.out"),
                                  (2, "lsb", 1, 8, "nmin_T_2lsb.out"), (3, "msb", 1, 7, "nmin_T_3msb.out"),
                                  (6, "msb", 1, 5, "nmin_T_6msb.out"), (12, "lsb", 1, 4, "nmin_T_12lsb.out"),
                                  (5, "lsb", 1, 5, "nmin_T_5lsb.out"), (2, "mix", 36, 4, "nmin_T_2mix36.out")]:
    want = logged(fname)
    row = []
    for k in range(1, kmax + 1):
        t0 = time.time()
        got = my_nmin_le(T, 8, k, b, form, M)
        row.append(got)
        check(got == want[k], f"N_min(<={k}) {fname}: mine {got}, logged {want[k]}")
    print(f"  {fname}: mine {row}  logged {[want[k] for k in range(1, kmax + 1)]}", flush=True)

# periodic controls: N_min(<=k) <= max(cycle) (Lemma N(a)) and saturation
row = [my_nmin_le(T, 44, k, 2, "msb") for k in range(1, 9)]
want = logged("nmin_T44_2msb.out")
check(all(r is not None and r <= 111 for r in row) and row == [want[k] for k in range(1, 9)], f"T44 2msb {row}")
print("  T44 2msb:", row)
row = [my_nmin_le(SW, 8, k, 2, "msb") for k in range(1, 7)]
check(all(r is not None and r <= 27 for r in row) and row[-1] == 27, f"permswap 2msb {row}")
print("  swap 2msb:", row)


def my_cegar(f, brs, seed, b, form, kmax, M=1, N=500, labels=(), neg=()):
    for k in range(1, kmax + 1):
        E = Enc(k, b, form, M)
        E.s.add_clause([E.L(f(seed))])
        E.s.add_clause([-E.L(seed)])
        for x in labels:
            E.s.add_clause([E.L(x)])
        for x in neg:
            E.s.add_clause([-E.L(x)])
        done = set()

        def imp(x):
            if x not in done:
                done.add(x)
                E.s.add_clause([-E.L(x), E.L(f(x))])
        for x in range(1, N + 1):
            imp(x)
        while True:
            if not E.s.solve():
                break
            S = E.model()
            w = inclusion_witness(S, brs, f)
            if w is None:
                E.s.delete()
                return k, S
            for _ in range(15):
                imp(w)
                w = f(w)
        E.s.delete()
    return None, None


for name, f, P, seed, b, form, kmax, M, N in [
        ("perm12", perm12, 12, 7, 12, "msb", 3, 1, 500),
        ("F1", Ft(1), 3, 8, 2, "msb", 5, 1, 500),
        ("F2", Ft(2), 3, 8, 3, "lsb", 6, 1, 500),
        ("F3", Ft(3), 3, 8, 6, "lsb", 5, 1, 500),
        ("F4", Ft(4), 3, 8, 2, "msb", 7, 1, 500),
        ("race", race, 210, 21, 6, "lsb", 4, 1, 500),
        ("fx10 entry", fx10, 64, xs, 2, "mix", 2, 64, 2000),
        ("swT2_8", S3.get("swT2_8_s8")["step"], 54, 8, 2, "mix", 2, 2304, 8000)]:
    brs = branches_of(f, P)
    t0 = time.time()
    k, S = my_cegar(f, brs, seed, b, form, kmax, M, N)
    check(S is not None, f"own pipeline finds a separator for {name}")
    if S is not None:
        verify_sep(name + " (own find)", S, f, brs, seed, lim=50000, steps=1500)
        print(f"  {name}: found with k = {k} ({time.time() - t0:.1f}s)", flush=True)
        if name == "fx10 entry":
            cls = sorted(c for c in range(64) if S.start[c] in S.acc)
            check(cls == [10, 20, 21, 42, 53, 55], f"fx10 trap recovered {cls}")
        if name == "swT2_8":
            print("  swT2_8 separator classes mod 2304:", sum(S.start[c] in S.acc for c in range(2304)))

# sampled CEGAR UNSAT instances for T (N = 3000, 300 forward / 300 backward labels)
fw, x = [], 11
for _ in range(300):
    fw.append(x)
    x = T(x)
bw, x = [], 8
for _ in range(300):
    x = Tinv(x)
    bw.append(x)
for b, form, M, ks in [(2, "msb", 1, [7]), (3, "lsb", 1, [6]), (6, "lsb", 1, [4]), (12, "msb", 1, [3]),
                       (4, "msb", 1, [5]), (3, "mix", 36, [3])]:
    for k in ks:
        t0 = time.time()
        r, _ = my_cegar(T, BR_T, 8, b, form, k, M, N=3000, labels=fw, neg=bw)
        check(r is None, f"T CEGAR instance base {b} {form} M={M} k<={k} UNSAT in own encoding")
        print(f"  T base {b} {form} M={M}: UNSAT for all k <= {k} ({time.time() - t0:.1f}s)", flush=True)

# seed-free ("rigid") instance, small k, and its positive control on perm12
for b, form, kmax in [(2, "msb", 4), (3, "lsb", 3)]:
    for k in range(1, kmax + 1):
        E = Enc(k, b, form)
        for x in range(1, 3001):
            E.s.add_clause([-E.L(x), E.L(T(x))])
        sel = []
        for z in range(1, 201):
            e = E.new()
            sel.append(e)
            E.s.add_clause([-e, -E.L(z)])
            E.s.add_clause([-e, E.L(T(z))])
        E.s.add_clause(sel)
        check(not E.s.solve(), f"rigid base {b} {form} k={k} UNSAT")
        E.s.delete()
E = Enc(2, 12, "msb")
for x in range(1, 3001):
    E.s.add_clause([-E.L(x), E.L(perm12(x))])
sel = []
for z in range(1, 201):
    e = E.new()
    sel.append(e)
    E.s.add_clause([-e, -E.L(z)])
    E.s.add_clause([-e, E.L(perm12(z))])
E.s.add_clause(sel)
check(E.s.solve(), "rigid encoding is SAT for perm12 (positive control)")
E.s.delete()

# ================================================================== R5
section("R5 Lemma N(b): minimal DFAs of L_N")


def minimize(delta, acc, start, b):
    n = len(delta)
    seen, todo = {start}, [start]
    while todo:
        p = todo.pop()
        for q in delta[p]:
            if q not in seen:
                seen.add(q)
                todo.append(q)
    cls = {p: (p in acc) for p in seen}
    while True:
        sig = {p: (cls[p],) + tuple(cls[delta[p][e]] for e in range(b)) for p in seen}
        ids = {}
        new = {p: ids.setdefault(sig[p], len(ids)) for p in seen}
        if len(set(new.values())) == len(set(cls.values())):
            return len(ids)
        cls = new


def LN_states(N, b, form, orbit, with0):
    inL = lambda v: (v > N) or (v in orbit) or (with0 and v == 0)
    if form == "msb":
        BIG = N + 1
        delta = [[(v * b + e) if v * b + e <= N else BIG for e in range(b)] for v in range(N + 1)]
        delta.append([BIG] * b)
        acc = {v for v in range(N + 1) if inL(v)} | {BIG}
        return minimize(delta, acc, 0, b)
    L0 = 0
    while b ** L0 <= N:
        L0 += 1
    ids = {}
    nodes = [(v, l) for l in range(L0 + 1) for v in range(b ** l)]
    for i, nd in enumerate(nodes):
        ids[nd] = i
    BIG = len(nodes)
    delta = []
    for (v, l) in nodes:
        if l < L0:
            delta.append([ids[(v + e * b ** l, l + 1)] for e in range(b)])
        else:
            delta.append([ids[(v, l)]] + [BIG] * (b - 1))
    delta.append([BIG] * b)
    acc = {ids[(v, l)] for (v, l) in nodes if inL(v)} | {BIG}
    return minimize(delta, acc, ids[(0, 0)], b)


orb = set()
x = 8
for _ in range(5000):
    x = T(x)
    orb.add(x)
check(8 not in orb, "no return within 5000")
for fname, b, form in [("nmin_T_2msb.out", 2, "msb"), ("nmin_T_3lsb.out", 3, "lsb"),
                       ("nmin_T_3msb.out", 3, "msb"), ("nmin_T_2lsb.out", 2, "lsb"),
                       ("nmin_T_6msb.out", 6, "msb"), ("nmin_T_12lsb.out", 12, "lsb")]:
    cum = logged(fname)
    worst = None
    Ns = set(range(11, 160))
    for val in cum.values():
        Ns |= {val - 1, val, val + 1}
    for N in sorted(n for n in Ns if n >= 11):
        m = min(LN_states(N, b, form, orb, w0) for w0 in (False, True))
        check(m <= N + 2 if form == "msb" else True, f"L_N size bound N={N}")
        # L_N satisfies all constraints up to N with m states, so N_min(<=m) > N must hold
        for k, val in cum.items():
            if k >= m and val <= N:
                check(False, f"{fname}: L_{N} has {m} states but logged N_min(<={k}) = {val} <= {N}")
        worst = (N, m)
    print(f"  {fname}: L_N consistent with logs; e.g. N={worst[0]} needs {worst[1]} states", flush=True)

# ================================================================== R6
section("R6 Lemma A on perm12")
x, fwdp = 7, []
for _ in range(3000):
    x = perm12(x)
    fwdp.append(x)
inv = {}
for n in range(1, 10 ** 6):
    inv[perm12(n)] = n
x, back = 7, [7]
for _ in range(25):
    if x not in inv:
        break
    x = inv[x]
    back.append(x)
check(all(SEP_P12.mem(y) for y in fwdp) and not any(SEP_P12.mem(y) for y in back),
      "perm12: separator meets orbit of 7 as forward ray")
seen = set()
ncyc = 0
for n in range(1, 3000):
    if n in seen:
        continue
    x, cyc = n, [n]
    for _ in range(500):
        x = perm12(x)
        if x == n:
            break
        cyc.append(x)
    if x == n:
        ncyc += 1
        seen |= set(cyc)
        memb = {SEP_P12.mem(y) for y in cyc}
        check(len(memb) == 1, f"perm12 cycle through {n} split by separator")
print("  perm12 cycles below 3000 checked:", ncyc)

# ================================================================== R7
section("R7 wandering set D4")
D4re = re.compile(r"(10{3,})+")
D4 = DFA(2, [[0, 1], [2, 3], [4, 3], [3, 3], [0, 3]], [0], "msb")  # README / check.py automaton
check(all(D4.mem(n) == bool(D4re.fullmatch(bin(n)[2:])) for n in range(1, 1 << 16)), "D4 DFA = regex")
# LSB reader of D4 built by hand: state (z, seen) z = zeros since last 1 capped at 3; 8 = dead
lsb_states = [(z, s) for s in (0, 1) for z in range(4)]
sid = {st: i for i, st in enumerate(lsb_states)}
DEAD = 8
dl = []
for (z, s) in lsb_states:
    dl.append([sid[(min(z + 1, 3), s)], sid[(0, 1)] if z == 3 else DEAD])
dl.append([DEAD, DEAD])
D4L = DFA(2, dl, [sid[(z, 1)] for z in range(4)], "lsb")
check(all(D4L.mem(n) == D4.mem(n) for n in range(1, 1 << 16)), "D4 LSB reader")


def both_in_D4(u, r, vv, s):
    """exists h >= 0 with u h + r and vv h + s both in D4 (pruned on the dead state)."""
    start = (r, s, 0, 0)
    seen = {start}
    dq = deque([start])
    while dq:
        k1, k2, p1, p2 = dq.popleft()
        if k1 == 0 and k2 == 0 and p1 in D4L.acc and p2 in D4L.acc:
            return True
        for e in (0, 1):
            t1, t2 = u * e + k1, vv * e + k2
            n1, n2 = dl[p1][t1 & 1], dl[p2][t2 & 1]
            if n1 == DEAD or n2 == DEAD:
                continue
            nx = (t1 >> 1, t2 >> 1, n1, n2)
            if nx not in seen:
                seen.add(nx)
                dq.append(nx)
    return False


t0 = time.time()
first_bad = None
for j in range(1, 13):
    M3 = 3 ** j
    bad = 0
    for r in range(1, M3 + 1):
        c, c2 = r, r + M3
        for _ in range(j):
            c, c2 = T(c), T(c2)
        e = c2 - c
        if both_in_D4(M3, r, e, c):
            bad += 1
    if bad and first_bad is None:
        first_bad = j
    print(f"  j = {j}: cylinders meeting D4 twice: {bad}  ({time.time() - t0:.0f}s)", flush=True)
check(first_bad == 12, f"D4 wanders exactly for j <= 11, first failure at {first_bad}")
els = [n for n in range(8, 1 << 22, 8) if D4re.fullmatch(bin(n)[2:])]
Dset = set(els)
coll = set()
for n in els:
    y = n
    for j in range(1, 70):
        y = T(y)
        if y in Dset:
            coll.add(j)
check(sorted(coll)[:3] == [12, 41, 65], f"D4 brute-force collision times {sorted(coll)[:5]}")

# ================================================================== R8
section("R8 numbers read from logs")
mxratio, where = 0, None
files = sorted(glob.glob(os.path.join(HERE, "logs", "nmin_T_*.out")))
check(len(files) == 14, f"fourteen N_min cases ({len(files)})")
for fpath in files:
    cum = logged(os.path.basename(fpath))
    for k, val in cum.items():
        if k >= 8 and val / k ** 2 > mxratio:
            mxratio, where = val / k ** 2, (os.path.basename(fpath), k, val)
check(mxratio <= 4.7, f"max ratio {mxratio} at {where}")
print("  max N_min(<=k)/k^2 for k >= 8:", round(mxratio, 3), where)
c2 = logged("nmin_T_2msb.out")
check(c2[27] == 513 and logged("nmin_T_12msb.out")[18] == 1071, "headline N_min values")
jumps = sorted(set(c2.values()) - {0})
print("  base 2 msb jump values and orbit positions:", [(v, pos.get(v)) for v in jumps])

print(f"\n{NOK} checks passed, {len(FAIL)} failed")
for m in FAIL:
    print("  FAILED:", m)
sys.exit(1 if FAIL else 0)
