#!/usr/bin/env python3
"""Referee 2: independent check of round7/search.  Written from scratch.

Run:  ./.venv/bin/python referee2_check.py        (exits 1 on any failure)

Nothing here imports exact.py / sat.py / nmin.py / maps.py except section P, which
deliberately drives the AUTHOR's pipeline on maps with known separators.

  A  T, its inverse, the known cycles, no return of 8.
  B  my own exact inclusion checker (LSB tables built eagerly, carries flushed at each
     node), tested against brute force, a mutant, planted far-away violations, and the
     author's exact.violation verdicts (plain and mixed forms).
  C  my own SAT encoding (Minisat22, no symmetry breaking, nodes indexed by integer value
     rather than by trie): logged N_min(<=k) values are exactly sharp.
  D  re-encoded CEGAR instances (N = 3000, 300 + 301 orbit labels): UNSAT.
  E  my CEGAR (my SAT + my checker) finds the known separators of other maps; each is
     verified exactly, by brute force and by direct iteration.
  P  the author's pipeline (nmin) never reports UNSAT on a map with a known separator,
     for k at and above the separator's size (tests Lemma N(c) and the normal form).
  L  Lemma A and Lemma N: cycles, unions of cycles, minimal DFAs of L_N (own Moore
     minimisation), state bounds, consistency with the logs, the inflation step.
  G  claim 7 numbers from the logs, orbit positions with my own T.
  W  D4 wandering for j <= 11, failing at j = 12, by a DIFFERENT method: iterated exact
     images T^j(D4) as binary LSB automata (transducer for T^{-1}), then emptiness.
  R  seed-free search (claim 11), small k, plus a positive control.
"""
import glob
import json
import os
import random
import sys
import time
from collections import deque

from pysat.solvers import Minisat22

HERE = os.path.dirname(os.path.abspath(__file__))
NPASS = NFAIL = 0


def check(cond, msg):
    global NPASS, NFAIL
    if cond:
        NPASS += 1
    else:
        NFAIL += 1
        print("FAIL:", msg, flush=True)


def section(name):
    print(f"[{time.strftime('%H:%M:%S')}] {name}", flush=True)


# ============================================================== A. the map
def T(n):
    q, r = divmod(n, 3)
    if r == 0:
        return 2 * q
    return 4 * q + 1 if r == 1 else 4 * q + 3


def Tinv(y):
    if y % 2 == 0:
        return 3 * y // 2
    return (3 * y + 1) // 4 if y % 4 == 1 else (3 * y - 1) // 4


section("A  map")
check(all(Tinv(T(n)) == n for n in range(1, 300001)), "Tinv o T = id")
check(all(T(Tinv(n)) == n for n in range(1, 300001)), "T o Tinv = id")
CYCLES = [(1,), (2, 3), (4, 5, 7, 9, 6), (44, 59, 79, 105, 70, 93, 62, 83, 111, 74, 99, 66)]
for c in CYCLES:
    check(all(T(c[i]) == c[(i + 1) % len(c)] for i in range(len(c))), f"cycle {c}")
# no other cycle with an element below 2000 within 2000 steps (sanity only)
x, ret = 8, False
for _ in range(100000):
    x = T(x)
    if x == 8:
        ret = True
        break
check(not ret, "8 does not return within 1e5 steps")
FWD = {}
x = 8
for j in range(1, 5001):
    x = T(x)
    FWD.setdefault(x, j)
x = 8
for j in range(1, 5001):
    x = Tinv(x)
    FWD.setdefault(x, -j)
FWD[8] = 0
check(T(8) == 11, "T(8) = 11")


# =========================================== generic affine-on-classes maps
class Map:
    """Map given by a step function that is affine on classes mod P (for n >= n0).
    branches: (u, r0, v, s): x = u*q + r0 -> v*q + s for all q >= 0; points: small x."""

    def __init__(self, name, P, f, seed, inv=None):
        self.name, self.P, self.f, self.seed, self.inv = name, P, f, seed, inv
        self.branches, self.points = [], []
        for r in range(P):
            r0 = r if r else P
            while True:
                s, v = f(r0), f(r0 + P) - f(r0)
                good = v > 0 and s >= 1 and all(f(r0 + P * q) == v * q + s
                                                 for q in list(range(60)) + [10 ** 9 + 7, 10 ** 20 + 3])
                if good:
                    break
                self.points.append((r0, f(r0)))
                r0 += P
            self.branches.append((P, r0, v, s))
        # coverage: every x >= 1 is a point or in exactly one branch
        for x in range(1, 5 * P + 50):
            k = sum(1 for (u, r0, v, s) in self.branches if x >= r0 and (x - r0) % u == 0)
            k += sum(1 for (p, _) in self.points if p == x)
            assert k == 1, (name, x)


TMAP = Map("T", 3, T, 8, Tinv)


def SWAP_f(n):
    q, r = divmod(n, 3)
    return (2 * q, 4 * q + 3, 4 * q + 1)[r]


SWAP = Map("swap", 3, SWAP_f, 8)
T44 = Map("T44", 3, T, 44, Tinv)


def perm12_f(n):          # transcribed from round3/divergence/perm12_s7.md table
    if n % 6 == 0:
        return 2 * n - 9
    if n % 6 == 1:
        return 4 * n + 19
    if n % 6 == 2:
        return (2 * n + 8) // 3
    if n % 6 == 4:
        return 2 * n - 1
    if n % 6 == 5:
        return (2 * n - 7) // 3
    if n % 12 == 3:
        return (n + 3) // 3
    return 2 * n - 7      # n = 9 mod 12


PERM12 = Map("perm12", 12, perm12_f, 7)


def Ft(t):                # shiftT_s8.md: F_t(3q) = 2q + t, F_t(3q+1) = F_t(3q+2) = 4q + 6 - t
    def f(n):
        q, r = divmod(n, 3)
        return 2 * q + t if r == 0 else 4 * q + 6 - t
    return f


def fx10_f(n):            # round3 fx10_64_s7.md
    if n % 64 == 10:
        return 5 * n + 5
    return n // 2 if n % 2 == 0 else 5 * n + 1


x = 7
for _ in range(11):
    x = fx10_f(x)
FX10E = Map("fx10entry", 64, fx10_f, x)
FMAPS = {t: Map(f"F{t}", 3, Ft(t), 8) for t in range(1, 5)}


# ================================================ automata (my representation)
class DFA:
    """form 'msb' (M = 1), 'lsb' (M = 1) or 'mix' (MSB DFA on floor(n/M), start z[n mod M])."""

    def __init__(self, b, delta, acc, form, M=1, z=None):
        self.b, self.d, self.acc, self.form, self.M = b, delta, frozenset(acc), form, M
        self.z = list(z) if z is not None else [0] * M
        self.k = len(delta)

    def padded(self):
        if self.form == "lsb":
            return all((p in self.acc) == (self.d[p][0] in self.acc) for p in range(self.k))
        return all(self.d[s][0] == s for s in set(self.z))

    def mem(self, n):
        b = self.b
        if self.form == "lsb":
            st = 0
            while n:
                n, e = divmod(n, b)
                st = self.d[st][e]
            return st in self.acc
        w = n // self.M
        ds = []
        while w:
            w, e = divmod(w, b)
            ds.append(e)
        st = self.z[n % self.M]
        for e in reversed(ds):
            st = self.d[st][e]
        return st in self.acc

    def lsb_tables(self):
        """For each class c mod M: (init, table, accepting-set) of an LSB-first DFA that
        accepts the digits of w iff M*w + c is in the set. Built eagerly."""
        b = self.b
        if self.form == "lsb":
            tab = [list(r) for r in self.d]
            return [(0, tab, set(self.acc))]
        # reversed determinisation: subset R = {p : delta*(p, reverse(read so far)) in acc}
        pre = [[[] for _ in range(self.k)] for _ in range(b)]
        for p in range(self.k):
            for e in range(b):
                pre[e][self.d[p][e]].append(p)
        init = frozenset(self.acc)
        idx, order = {init: 0}, [init]
        tab = []
        i = 0
        while i < len(order):
            R = order[i]
            row = []
            for e in range(b):
                Q = frozenset(p for t in R for p in pre[e][t])
                if Q not in idx:
                    idx[Q] = len(order)
                    order.append(Q)
                row.append(idx[Q])
            tab.append(row)
            i += 1
        out = []
        for c in range(self.M):
            s0 = self.z[c]
            out.append((0, tab, {j for j, R in enumerate(order) if s0 in R}))
        return out


def my_violation(S, mp, flush=True, budget=4_000_000):
    """Exact: return (x, f(x)) with x in S, f(x) not in S, or None."""
    for (x, y) in mp.points:
        if S.mem(x) and not S.mem(y):
            return (x, y)
    M, b = S.M, S.b
    tabs = S.lsb_tables()

    def fl(st, c, tab):
        while c:
            c, e = divmod(c, b)
            st = tab[st][e]
        return st
    for (u, r0, v, s) in mp.branches:
        for t in range(M):
            X, Y = u * t + r0, v * t + s            # x = u*M*q' + X, y = v*M*q' + Y
            cx, cy = X % M, Y % M
            ix, tx, ax = tabs[cx]
            iy, ty, ay = tabs[cy]
            start = (X // M, Y // M, ix, iy)
            par = {start: None}
            dq = deque([start])
            while dq:
                node = dq.popleft()
                kx, ky, sx, sy = node
                if flush:
                    good = fl(sx, kx, tx) in ax and fl(sy, ky, ty) not in ay
                else:   # MUTANT: ignores the pending carries
                    good = sx in ax and sy not in ay
                if good:
                    digs = []
                    while par[node] is not None:
                        node, e = par[node]
                        digs.append(e)
                    qq = 0
                    for e in digs:
                        qq = qq * b + e
                    x = u * (M * qq + t) + r0
                    return (x, mp.f(x))
                for e in range(b):
                    a1, a2 = u * e + kx, v * e + ky
                    nxt = (a1 // b, a2 // b, tx[sx][a1 % b], ty[sy][a2 % b])
                    if nxt not in par:
                        par[nxt] = (node, e)
                        dq.append(nxt)
                        if len(par) > budget:
                            raise RuntimeError("budget")
    return None


def genuine(S, mp, w):
    return w is not None and S.mem(w[0]) and not S.mem(w[1]) and mp.f(w[0]) == w[1]


def brute(S, mp, lim):
    for x in range(1, lim):
        if S.mem(x) and not S.mem(mp.f(x)):
            return x
    return None


def rand_dfa(rng, b, form, k, M=1):
    while True:
        d = [[rng.randrange(k) for _ in range(b)] for _ in range(k)]
        acc = {p for p in range(k) if rng.random() < 0.5}
        z = [rng.randrange(k) for _ in range(M)]
        if form == "lsb":
            for p in range(k):     # repair padding: d[p][0] must have the same acceptance
                same = [j for j in range(k) if (j in acc) == (p in acc)]
                d[p][0] = rng.choice(same)
            return DFA(b, d, acc, "lsb")
        for s in set(z if form == "mix" else [0]):
            d[s][0] = s
        return DFA(b, d, acc, form, M, z if form == "mix" else None)


def to_author(S):
    sys.path.insert(0, HERE)
    from exact import Auto
    if S.form == "lsb":
        return Auto(S.b, S.d, S.acc, "lsb")
    return Auto(S.b, S.d, S.acc, "msb", S.M, S.z)


def author_map(mp):
    sys.path.insert(0, HERE)
    import maps as AM
    return {"T": AM.T, "swap": AM.SWAP}[mp.name]


section("B  exact inclusion checker")
sys.path.insert(0, HERE)
rng = random.Random(20261128)
nviol = nclosed = nfar = nmut_disagree = nauth = 0
for trial in range(500):
    b = rng.choice([2, 3, 4, 6])
    form = rng.choice(["msb", "lsb", "mix"])
    M = rng.choice([2, 3, 4, 6, 9, 12, 36]) if form == "mix" else 1
    k = rng.randint(1, 5)
    S = rand_dfa(rng, b, form, k, M)
    check(S.padded(), "random DFA padded")
    mp = rng.choice([TMAP, SWAP])
    w = my_violation(S, mp)
    br = brute(S, mp, 4000)
    if w is None:
        nclosed += 1
        check(br is None, f"checker says closed but brute finds {br}")
    else:
        nviol += 1
        check(genuine(S, mp, w), "witness genuine")
        if br is None:
            nfar += 1
    wm = my_violation(S, mp, flush=False)
    if (wm is None) != (w is None) or (wm is not None and not genuine(S, mp, wm)):
        nmut_disagree += 1
    # author's checker verdict must agree
    av = __import__("exact").violation(to_author(S), author_map(mp))
    check((av is None) == (w is None), f"author's violation verdict differs (trial {trial})")
    nauth += 1
print(f"   random DFAs: {nviol} violating ({nfar} only beyond 4000), {nclosed} closed; "
      f"mutant disagreed on {nmut_disagree}; author agreed on {nauth}")
check(nviol > 100 and nclosed > 100, "both verdicts well represented")
check(nmut_disagree > 0, "the carry-ignoring mutant is caught (the test can fail)")
# planted far-away violations
for L in (20, 40, 75):
    # S = {n : n < 2^L}: binary MSB DFA of words of length <= L; T(2^L - 1) > 2^L
    d = [[min(i + 1, L + 1) if not (i == 0 and e == 0) else 0 for e in range(2)] for i in range(L + 2)]
    d[L + 1] = [L + 1, L + 1]
    S = DFA(2, d, set(range(L + 1)), "msb")
    w = my_violation(S, TMAP)
    check(genuine(S, TMAP, w) and w[0] >= 2 ** (L - 2), f"planted violation at 2^{L}")
    Sc = DFA(2, d, {L + 1}, "msb")              # n >= 2^L: T(3q) = 2q falls back
    w = my_violation(Sc, TMAP)
    check(genuine(Sc, TMAP, w), f"planted violation n >= 2^{L}")


# ================================================ C. my SAT encoding
class Enc:
    def __init__(self, k, b, form, M=1):
        self.k, self.b, self.form, self.M = k, b, form, M
        self.nv = 0
        self.s = Minisat22()
        K = k
        self.t = [[[self.new() for _ in range(K)] for _ in range(b)] for _ in range(K)]
        self.f = [self.new() for _ in range(K)]
        for p in range(K):
            for e in range(b):
                self.onehot(self.t[p][e])
        if form == "msb":
            self.s.add_clause([self.t[0][0][0]])
        elif form == "lsb":
            for p in range(K):
                for j in range(K):
                    self.s.add_clause([-self.t[p][0][j], -self.f[p], self.f[j]])
                    self.s.add_clause([-self.t[p][0][j], self.f[p], -self.f[j]])
        else:
            self.z = [[self.new() for _ in range(K)] for _ in range(M)]
            for c in range(M):
                self.onehot(self.z[c])
                for j in range(K):
                    self.s.add_clause([-self.z[c][j], self.t[j][0][j]])
        self.node = {}
        self.memv = {}

    def new(self):
        self.nv += 1
        return self.nv

    def onehot(self, v):
        self.s.add_clause(v)
        for i in range(len(v)):
            for j in range(i + 1, len(v)):
                self.s.add_clause([-v[i], -v[j]])

    def _child(self, par, e):
        v = [self.new() for _ in range(self.k)]
        self.onehot(v)
        for p in range(self.k):
            for j in range(self.k):
                self.s.add_clause([-par[p], -self.t[p][e][j], v[j]])
        return v

    def st(self, key):
        """msb: key = n (value; state after reading canonical digits of n, 0 -> start)
           mix: key = (c, w);  lsb: key = (v, l) prefix of value v and length l."""
        if key in self.node:
            return self.node[key]
        b = self.b
        if self.form == "msb":
            n = key
            if n == 0:
                v = [self.new() for _ in range(self.k)]
                self.s.add_clause([v[0]])
                self.onehot(v)
            else:
                v = self._child(self.st(n // b), n % b)
        elif self.form == "mix":
            c, w = key
            v = self.z[c] if w == 0 else self._child(self.st((c, w // b)), w % b)
        else:
            val, l = key
            if l == 0:
                v = [self.new() for _ in range(self.k)]
                self.s.add_clause([v[0]])
                self.onehot(v)
            else:
                v = self._child(self.st((val % b ** (l - 1), l - 1)), val // b ** (l - 1))
        self.node[key] = v
        return v

    def A(self, n):
        if n in self.memv:
            return self.memv[n]
        if self.form == "msb":
            key = n
        elif self.form == "mix":
            key = (n % self.M, n // self.M)
        else:
            l, m = 0, n
            while m:
                m //= self.b
                l += 1
            key = (n, l)
        x = self.st(key)
        a = self.new()
        for p in range(self.k):
            self.s.add_clause([-x[p], -self.f[p], a])
            self.s.add_clause([-x[p], self.f[p], -a])
        self.memv[n] = a
        return a

    def imp(self, x, fx):
        self.s.add_clause([-self.A(x), self.A(fx)])

    def model(self):
        m = set(l for l in self.s.get_model() if l > 0)
        d = [[next(j for j in range(self.k) if self.t[p][e][j] in m) for e in range(self.b)]
             for p in range(self.k)]
        acc = {p for p in range(self.k) if self.f[p] in m}
        if self.form == "mix":
            z = [next(j for j in range(self.k) if self.z[c][j] in m) for c in range(self.M)]
            return DFA(self.b, d, acc, "msb", self.M, z)
        return DFA(self.b, d, acc, self.form)


def read_nmin(fname):
    recs = [json.loads(l) for l in open(os.path.join(HERE, "logs", fname)) if l.startswith("{")]
    cum, mx = {}, 0
    for r in sorted(recs, key=lambda r: r["k"]):
        if r["nmin"] is None:
            break
        mx = max(mx, r["nmin"])
        cum[r["k"]] = mx
    return cum


def sharp(mp, b, form, M, k, V):
    """my N_min(<=k) == V : SAT with implications on [1, V-1], UNSAT after adding V."""
    E = Enc(k, b, form, M)
    E.s.add_clause([E.A(mp.f(mp.seed))])
    E.s.add_clause([-E.A(mp.seed)])
    for x in range(1, V):
        E.imp(x, mp.f(x))
    okSAT = True
    if V >= 1:
        okSAT = E.s.solve()
        if okSAT:
            S = E.model()
            okSAT = (S.padded() and S.mem(mp.f(mp.seed)) and not S.mem(mp.seed)
                     and all(not S.mem(x) or S.mem(mp.f(x)) for x in range(1, V)))
        E.imp(V, mp.f(V))
    unsat = not E.s.solve()
    E.s.delete()
    return okSAT, unsat


section("C  N_min(<=k) sharp under my encoding")
CASES = [("nmin_T_2msb.out", 2, "msb", 1, 10), ("nmin_T_3lsb.out", 3, "lsb", 1, 8),
         ("nmin_T_4msb.out", 4, "msb", 1, 7), ("nmin_T_4lsb.out", 4, "lsb", 1, 6),
         ("nmin_T_6lsb.out", 6, "lsb", 1, 5), ("nmin_T_12msb.out", 12, "msb", 1, 4),
         ("nmin_T_5msb.out", 5, "msb", 1, 5), ("nmin_T_2lsb.out", 2, "lsb", 1, 9),
         ("nmin_T_3mix36.out", 3, "mix", 36, 4), ("nmin_T_2mix36.out", 2, "mix", 36, 4),
         ("nmin_T44_2msb.out", 2, "msb", 1, 8), ("nmin_swap_2msb.out", 2, "msb", 1, 6)]
for fname, b, form, M, kmax in CASES:
    cum = read_nmin(fname)
    mp = T44 if "T44" in fname else (SWAP if "swap" in fname else TMAP)
    t0 = time.time()
    for k in range(1, kmax + 1):
        a, u = sharp(mp, b, form, M, k, cum[k])
        check(a and u, f"{fname} k={k}: logged N_min(<=k) = {cum[k]} not sharp ({a}, {u})")
    print(f"   {fname}: k <= {kmax} sharp ({time.time() - t0:.0f}s)", flush=True)


# ================================================ D. CEGAR instances re-encoded
section("D  CEGAR instances (N = 3000 + labels) UNSAT under my encoding")
fw, x = [], 8
for _ in range(300):
    x = T(x)
    fw.append(x)
bw, x = [8], 8
for _ in range(300):
    x = Tinv(x)
    bw.append(x)
for (b, form, M, kmax) in [(2, "lsb", 1, 6), (3, "msb", 1, 6), (4, "lsb", 1, 5),
                           (6, "msb", 1, 4), (2, "mix", 12, 3), (3, "mix", 18, 3)]:
    for k in range(1, kmax + 1):
        E = Enc(k, b, form, M)
        for n in fw:
            E.s.add_clause([E.A(n)])
        for n in bw:
            E.s.add_clause([-E.A(n)])
        for n in set(range(1, 3001)) | set(fw) | set(bw):
            E.imp(n, T(n))
        check(not E.s.solve(), f"CEGAR b={b} {form} M={M} k={k} should be UNSAT")
        E.s.delete()
    print(f"   b={b} {form} M={M}: UNSAT for k <= {kmax}", flush=True)


# ================================================ E. my CEGAR finds known separators
def my_cegar(mp, b, form, M, kmax, N=600, labels=40):
    fwl, x = [], mp.f(mp.seed)
    for _ in range(labels):
        fwl.append(x)
        x = mp.f(x)
    for k in range(1, kmax + 1):
        E = Enc(k, b, form, M)
        for n in fwl:
            E.s.add_clause([E.A(n)])
        E.s.add_clause([-E.A(mp.seed)])
        done = set()

        def add(n):
            if n not in done:
                done.add(n)
                E.imp(n, mp.f(n))
        for n in range(1, N + 1):
            add(n)
        for _ in range(300):
            if not E.s.solve():
                break
            S = E.model()
            w = my_violation(S, mp)
            if w is None:
                E.s.delete()
                return k, S
            x = w[0]
            for _ in range(15):
                add(x)
                x = mp.f(x)
        E.s.delete()
    return None, None


def verify_sep(S, mp, lim, iters=60):
    if S.mem(mp.seed) or not S.mem(mp.f(mp.seed)):
        return False
    if my_violation(S, mp) is not None:
        return False
    if brute(S, mp, lim) is not None:
        return False
    rr = random.Random(5)
    mem = [n for n in (rr.randrange(1, 10 ** 40) for _ in range(4000)) if S.mem(n)][:200]
    for n in mem:
        for _ in range(iters):
            n = mp.f(n)
            if not S.mem(n):
                return False
    x = mp.f(mp.seed)
    for _ in range(1500):
        if not S.mem(x):
            return False
        x = mp.f(x)
    return len(mem) > 0


section("E  my CEGAR finds known separators")
for mp, b, form, M, kmax in [(PERM12, 12, "msb", 1, 3), (FMAPS[1], 2, "msb", 1, 4),
                             (FMAPS[3], 6, "lsb", 1, 4), (FMAPS[2], 3, "lsb", 1, 6),
                             (FX10E, 2, "mix", 64, 2)]:
    t0 = time.time()
    k, S = my_cegar(mp, b, form, M, kmax)
    check(S is not None and verify_sep(S, mp, 30000), f"separator for {mp.name} found and verified")
    extra = ""
    if mp is FX10E and S is not None:
        cls = sorted(c for c in range(64) if S.mem(c + 64 * 1000))
        check(cls == [10, 20, 21, 42, 53, 55] and all(S.mem(c + 64 * 7) == (c in cls) for c in range(64)),
              "fx10 trap recovered")
        extra = f" classes {cls}"
    print(f"   {mp.name}: k = {k}{extra} ({time.time() - t0:.0f}s)", flush=True)
# known hand separator perm12 {1,5,9,11} mod 12 as a base-12 MSB DFA (2 states)
# state = "last digit is 1, 5, 9 or 11"; start 0 (empty word, value 0)
S12 = DFA(12, [[(1 if e in (1, 5, 9, 11) else 0) for e in range(12)] for _ in range(2)], {1}, "msb")
check(S12.padded() and verify_sep(S12, PERM12, 100000), "perm12 hand separator {1,5,9,11} mod 12")
S12b = DFA(12, [[(1 if e in (1, 5, 9) else 0) for e in range(12)] for _ in range(2)], {1}, "msb")
check(my_violation(S12b, PERM12) is not None, "perm12 separator minus class 11 is rejected")

# ================================================ P. the author's pipeline on known separators
section("P  author's nmin never UNSAT where a separator exists (k >= its size)")
sys.path.insert(0, HERE)
import maps as AM          # noqa: E402
import nmin as AN          # noqa: E402
for name, b, form, ks in [("perm12_s7", 12, "msb", (2, 3, 4, 5)), ("F1", 2, "msb", (2, 3, 4, 5, 6)),
                          ("F3", 6, "lsb", (3, 4, 5))]:
    for k in ks:
        n, _ = AN.nmin(AM.ALL[name], b, form, k, 2500)
        check(n is None, f"author's nmin reports UNSAT for {name} at k={k} (N={n})")
n, _ = AN.nmin(AM.ALL["perm12_s7"], 12, "msb", 1, 2500)
check(n is not None, "perm12 at k = 1 must be UNSAT (control)")
print("   perm12 k=2..5, F1 k=2..6, F3 k=3..5: no UNSAT up to 2500", flush=True)


# ================================================ L. Lemmas A and N
section("L  Lemma A, Lemma N")


def finite_msb(F, complement=False):
    """binary MSB DFA (trie + sink) for a finite set F of positive integers."""
    d, acc = [[0, None]], set()
    for n in F:
        st = 0
        for ch in bin(n)[2:]:
            e = int(ch)
            if d[st][e] is None:
                d.append([None, None])
                d[st][e] = len(d) - 1
            st = d[st][e]
        acc.add(st)
    sink = len(d)
    d.append([sink, sink])
    d = [[sink if t is None else t for t in row] for row in d]
    if complement:
        acc = set(range(len(d))) - acc - {0}
    return DFA(2, d, acc, "msb")


import itertools  # noqa: E402
nun = 0
for r in range(1, 5):
    for comb in itertools.combinations(CYCLES, r):
        F = set(itertools.chain(*comb))
        for comp in (False, True):
            S = finite_msb(F, comp)
            check(S.padded() and my_violation(S, TMAP) is None, f"union of cycles {comb} comp={comp}")
            nun += 1
for c in CYCLES[2:]:
    for y in c:
        S = finite_msb(set(c) - {y})
        check(genuine(S, TMAP, my_violation(S, TMAP)), "broken cycle rejected")
S = finite_msb({8}, True)
w = my_violation(S, TMAP)
check(genuine(S, TMAP, w) and w == (12, 8), "complement of {8} fails exactly at 12 -> 8")
print(f"   {nun} unions/complements closed; broken cycles rejected", flush=True)

# Lemma A on a bijection with a known separator: perm12 and its cycles
seen, cyc12 = set(), []
for n in range(1, 3000):
    if n in seen:
        continue
    x, path = n, [n]
    for _ in range(400):
        x = perm12_f(x)
        if x == n:
            cyc12.append(path)
            break
        path.append(x)
    seen.update(path)
check(len(cyc12) > 0, "perm12 has cycles below 3000")
check(all(len({S12.mem(y) for y in c}) == 1 for c in cyc12), "perm12 separator meets each cycle all-or-nothing")
x, ok_ray = 7, True
for _ in range(2000):
    x = perm12_f(x)
    ok_ray &= S12.mem(x)
check(ok_ray and not S12.mem(7), "perm12 separator contains the forward ray, not the seed")
inv12 = {perm12_f(n): n for n in range(1, 400000)}
x, ok_back = 7, True
for _ in range(25):
    if x not in inv12:
        break
    x = inv12[x]
    ok_back &= not S12.mem(x)
check(ok_back, "perm12 separator excludes the backward orbit of 7 (Lemma A shape)")


def moore_min_size(delta, acc, starts):
    """number of Myhill-Nerode classes reachable from starts (complete DFA)."""
    n = len(delta)
    reach, st = set(starts), list(starts)
    while st:
        p = st.pop()
        for q in delta[p]:
            if q not in reach:
                reach.add(q)
                st.append(q)
    R = sorted(reach)
    cls = {p: (p in acc) for p in R}
    while True:
        sig = {p: (cls[p],) + tuple(cls[q] for q in delta[p]) for p in R}
        ids, new = {}, {}
        for p in R:
            new[p] = ids.setdefault(sig[p], len(ids))
        if len(set(new.values())) == len(set(cls.values())):
            return len(set(new.values()))
        cls = new


def LN_msb(F, N, b, zero=False):
    BIG = N + 1
    d = [[v * b + e if v * b + e <= N else BIG for e in range(b)] for v in range(N + 1)] + [[BIG] * b]
    acc = {v for v in F if 1 <= v <= N} | {BIG} | ({0} if zero else set())
    return d, acc


def LN_lsb(F, N, b, zero=False):
    """generic (value, length) states while b^l <= N, then two sinks."""
    idx, states, l = {}, [], 0
    while b ** l <= N:
        for v in range(b ** l):
            idx[(v, l)] = len(states)
            states.append((v, l))
        l += 1
    A, Z = len(states), len(states) + 1        # A: Sigma*, Z: Sigma* minus 0*
    mem = lambda v: v > N or v in F or (zero and v == 0)
    d = []
    for (v, l) in states:
        row = []
        for e in range(b):
            w = v + e * b ** l
            row.append(idx[(w, l + 1)] if (w, l + 1) in idx else (A if mem(w) else Z))
        d.append(row)
    d.append([A] * b)
    d.append([Z] + [A] * (b - 1))
    acc = {idx[s] for s in states if mem(s[0])} | {A}
    return d, acc


orbF = {n for n, j in FWD.items() if j >= 1}
# bounds and consistency with the logs: if m(L_N) <= k then N_min(<=k) > N
for fname, b, form, Nmax in [("nmin_T_2msb.out", 2, "msb", 520), ("nmin_T_3msb.out", 3, "msb", 300),
                             ("nmin_T_3lsb.out", 3, "lsb", 280), ("nmin_T_2lsb.out", 2, "lsb", 250),
                             ("nmin_T_12msb.out", 12, "msb", 400)]:
    cum = read_nmin(fname)
    kmaxlog = max(cum)
    bad = 0
    best = {}
    for N in range(11, Nmax + 1):
        F = {n for n in orbF if n <= N}
        ms = []
        for zero in (False, True):
            d, acc = (LN_msb if form == "msb" else LN_lsb)(F, N, b, zero)
            ms.append(moore_min_size(d, acc, [0]))
        m = min(ms)
        bound = N + 2 if form == "msb" else b * N / (b - 1) + 2
        check(max(ms) <= bound, f"Lemma N(b) bound {fname} N={N}: {ms} > {bound}")
        for k in range(m, kmaxlog + 1):
            if cum[k] <= N:
                bad += 1
        best[N] = m
    check(bad == 0, f"{fname}: some k has m(L_N) <= k but logged N_min(<=k) <= N ({bad})")
    print(f"   {fname}: L_N minimal sizes consistent with log for N <= {Nmax}; "
          f"m(L_{Nmax}) = {best[Nmax]}", flush=True)


# inflation step of Lemma N(c): copy a state, redirect a non-tree edge
def inflate(S, rng):
    d = [list(r) for r in S.d]
    k, b = len(d), S.b
    # BFS tree from the start
    tree, seenst, dq = set(), {0}, deque([0])
    while dq:
        p = dq.popleft()
        for e in range(b):
            q = d[p][e]
            if q not in seenst:
                seenst.add(q)
                tree.add((p, e))
                dq.append(q)
    cand = [(p, e) for p in range(k) for e in range(b) if (p, e) not in tree
            and not (S.form == "msb" and p == 0 and e == 0)]
    p, e = rng.choice(cand)
    s = d[p][e]
    d.append(list(d[s]))
    acc = set(S.acc) | ({k} if s in S.acc else set())
    d[p][e] = k
    return DFA(b, d, acc, S.form)


rr = random.Random(11)
for trial in range(60):
    b = rr.choice([2, 3])
    form = rr.choice(["msb", "lsb"])
    S = rand_dfa(rr, b, form, rr.randint(1, 4))
    S2 = S
    for _ in range(3):
        S2 = inflate(S2, rr)
    same = all(S.mem(n) == S2.mem(n) for n in range(0, 3000))
    check(same and S2.padded() and S2.k == S.k + 3, "inflation preserves language and padding")
section("G  claim 7 numbers")
files = sorted(glob.glob(os.path.join(HERE, "logs", "nmin_T_*.out")))
check(len(files) == 14, f"fourteen T cases ({len(files)})")
worst = (0, None)
for f in files:
    cum = read_nmin(os.path.basename(f))
    for k, v in cum.items():
        if k >= 8 and v / k ** 2 > worst[0]:
            worst = (v / k ** 2, os.path.basename(f), k, v)
print("   max N_min(<=k)/k^2 for k >= 8:", worst)
check(worst[0] <= 4.7 and abs(worst[0] - 1053 / 225) < 1e-9, "ratio claim 4.68")
cum = read_nmin("nmin_T_2msb.out")
check(cum[27] == 513 and read_nmin("nmin_T_12msb.out")[18] == 1071, "headline values")
jumps = sorted({v for k, v in cum.items() if v > 0 and (k == 1 or v > cum.get(k - 1, 0))})
on = sorted(v for v in jumps if v in FWD and abs(FWD[v]) <= 3000)
off = sorted(v for v in jumps if v not in on)
print("   jumps on orbit (|j|<=3000):", [(v, FWD[v]) for v in on], " others:", off)
check(len(jumps) == 20 and on == [15, 27, 30, 45, 55, 57, 129, 243, 273, 511], "jump split 10/10")
check({FWD[v] for v in on} == {2, -3, -5, -6, 9, -10, 12, -17, -19, 24}, "orbit indices")
j19 = sorted({v for k, v in cum.items() if k <= 19 and v > 0 and v > cum.get(k - 1, 0)})
check(len(j19) == 15 and sum(1 for v in j19 if v in on) == 9, "k <= 19: 9 of 15")
for m in (14, 40, 64, 80, 82):
    check(m not in FWD or abs(FWD[m]) > 4000, f"{m} not within 4000 steps of 8")

# ================================================ W. D4 by iterated images
section("W  D4 by iterated exact images")


def d4_lsb():
    """states: (z, seen) z = zeros since last 1 / start (capped 3), plus DEAD."""
    st = [(z, s) for s in (False, True) for z in range(4)] + ["D"]
    ix = {q: i for i, q in enumerate(st)}
    D = ix["D"]
    d = []
    for q in st:
        if q == "D":
            d.append([D, D])
            continue
        z, s = q
        d.append([ix[(min(z + 1, 3), s)], ix[(0, True)] if z >= 3 else D])
    acc = {ix[(z, True)] for z in range(4)}
    return d, acc, ix[(0, False)]


def lsb_mem(d, acc, s0, n):
    st = s0
    while n:
        st = d[st][n & 1]
        n >>= 1
    return st in acc


def minimise(d, acc, s0):
    reach, stk = {s0}, [s0]
    while stk:
        p = stk.pop()
        for q in d[p]:
            if q not in reach:
                reach.add(q)
                stk.append(q)
    R = sorted(reach)
    cls = {p: int(p in acc) for p in R}
    while True:
        sig = {p: (cls[p], cls[d[p][0]], cls[d[p][1]]) for p in R}
        ids, new = {}, {}
        for p in R:
            new[p] = ids.setdefault(sig[p], len(ids))
        if len(ids) == len(set(cls.values())):
            break
        cls = new
    nd = [None] * len(ids)
    nacc = set()
    for p in R:
        nd[new[p]] = [new[d[p][0]], new[d[p][1]]]
        if p in acc:
            nacc.add(new[p])
    return nd, nacc, new[s0]


def image(d, acc, s0):
    """LSB DFA of T(C) = {y >= 1 : Tinv(y) in C}, for an LSB DFA C (0 not in C)."""
    def fl(c, carry):
        while carry:
            c = d[c][carry & 1]
            carry >>= 1
        return c
    idx, order = {}, []

    def get(q):
        if q not in idx:
            idx[q] = len(order)
            order.append(q)
        return idx[q]
    get(("I",))
    nd, i = [], 0
    while i < len(order):
        q = order[i]
        if q[0] == "I":
            row = [get(("R", 0, s0)), get(("O",))]
        elif q[0] == "O":           # y = 1 + 2*b1 (mod 4): eps = +1 -> carry 1, eps = -1 -> carry 2
            row = [get(("R", 1, s0)), get(("R", 2, s0))]
        else:
            _, cy, c = q
            row = []
            for e in (0, 1):
                t = 3 * e + cy
                row.append(get(("R", t >> 1, d[c][t & 1])))
        nd.append(row)
        i += 1

    def accq(q):
        while q[0] != "R":
            q = order[nd[idx[q]][0]]
        return fl(q[2], q[1]) in acc
    nacc = {j for j, q in enumerate(order) if accq(q)}
    return minimise(nd, nacc, 0)


d0, a0, s00 = minimise(*d4_lsb())
def in_D4_def(n):
    """every 1 is followed (towards the low end) by at least three 0s"""
    ps = [i for i in range(n.bit_length()) if n >> i & 1]
    return n >= 1 and ps[0] >= 3 and all(ps[i + 1] - ps[i] >= 4 for i in range(len(ps) - 1))


check(not lsb_mem(d0, a0, s00, 0) and all(lsb_mem(d0, a0, s00, n) == in_D4_def(n)
                                          for n in range(1, 1 << 15)), "D4 LSB DFA vs definition")
cur = (d0, a0, s00)
hits = {}
for j in range(1, 13):
    cur = image(*cur)
    d, a, s0 = cur
    # brute check of the image automaton: y in T^j(D4) iff Tinv^j(y) in D4
    def tinvj(y, j=j):
        for _ in range(j):
            y = Tinv(y)
        return y
    check(all(lsb_mem(d, a, s0, y) == lsb_mem(d0, a0, s00, tinvj(y)) for y in range(1, 6000)),
          f"image automaton j={j} vs brute")
    # emptiness of D4 cap T^j(D4)
    start = (s00, s0)
    par = {start: None}
    dq = deque([start])
    wit = None
    while dq:
        node = dq.popleft()
        if node[0] in a0 and node[1] in a:
            bits = []
            while par[node] is not None:
                node, e = par[node]
                bits.append(e)
            wit = 0
            for e in bits:          # bits collected from the end -> most significant first
                wit = 2 * wit + e
            break
        for e in (0, 1):
            nx = (d0[node[0]][e], d[node[1]][e])
            if nx not in par:
                par[nx] = (node, e)
                dq.append(nx)
    hits[j] = wit
    if wit is not None:
        x0 = tinvj(wit)
        check(lsb_mem(d0, a0, s00, wit) and lsb_mem(d0, a0, s00, x0), f"D4 witness j={j}")
    print(f"   j={j:2d}: |T^j(D4)| = {len(d)} states, D4 cap T^j(D4) "
          f"{'empty' if wit is None else 'contains ' + str(wit)}", flush=True)
check(all(hits[j] is None for j in range(1, 12)), "D4 wanders for j <= 11")
check(hits[12] is not None, "D4 fails at j = 12")
# brute collision times
el = []


def gen(top, val):
    if val:
        el.append(val)
    for p in range(3, top + 1):
        gen(p - 4, val | (1 << p))


gen(21, 0)
ES = set(el)
times = set()
for n in el:
    y = n
    for j in range(1, 70):
        y = T(y)
        if y in ES:
            times.add(j)
check(sorted(times)[:3] == [12, 41, 65], f"brute collision times {sorted(times)[:3]}")
x = 32
for _ in range(12):
    x = T(x)
check(x == 8, "T^12(32) = 8")

# ================================================ R. seed-free (claim 11), small k
section("R  seed-free search, small k")


def seedfree(mp, b, form, k, N, Z):
    E = Enc(k, b, form)
    for n in range(1, N + 1):
        E.imp(n, mp.f(n))
    sel = []
    for z in range(1, Z + 1):
        e = E.new()
        sel.append(e)
        E.s.add_clause([-e, -E.A(z)])
        E.s.add_clause([-e, E.A(mp.f(z))])
    E.s.add_clause(sel)
    r = E.s.solve()
    E.s.delete()
    return r


for (b, form, kmax) in [(2, "msb", 5), (3, "lsb", 4), (2, "lsb", 4)]:
    for k in range(1, kmax + 1):
        check(not seedfree(TMAP, b, form, k, 3000, 200), f"seed-free T b={b} {form} k={k} UNSAT")
check(seedfree(PERM12, 12, "msb", 2, 3000, 200), "seed-free positive control perm12 SAT")

# ================================================ X. mixed form of Lemma N(b), N(c)
section("X  Lemma N for the mixed form (bound N + 2M; inflation with several start loops)")


def LN_mix(F, N, b, M):
    """one DFA, disjoint copies per class c: states (c, v) v <= floor(N/M), plus BIG_c."""
    d, acc, z = [], set(), []
    for c in range(M):
        top = N // M
        base_i = len(d)
        big = base_i + top + 1
        for v in range(top + 1):
            d.append([base_i + v * b + e if v * b + e <= top else big for e in range(b)])
            n = M * v + c
            if n > N or (1 <= n <= N and n in F):
                acc.add(base_i + v)
        d.append([big] * b)
        acc.add(big)
        z.append(base_i)
    return DFA(b, d, acc, "mix", M, z)


rx = random.Random(3)
for (N, b, M) in [(60, 2, 6), (100, 3, 4), (150, 2, 12), (90, 3, 36), (200, 2, 36)]:
    F = {n for n in orbF if n <= N}
    S = LN_mix(F, N, b, M)
    # N + 2M counts the states as built (each class: floor(N/M) + 2 states)
    check(S.k <= N + 2 * M and S.padded(), f"mix L_N size {S.k} <= {N + 2 * M}")
    check(all(S.mem(n) == (n > N or n in F) for n in list(range(1, 4 * N)) +
              [rx.randrange(1, 10 ** 25) for _ in range(300)]), f"mix L_N language N={N} M={M}")


def inflate_mix(S, rng):
    d = [list(r) for r in S.d]
    k, b = len(d), S.b
    starts = list(dict.fromkeys(S.z))
    tree, seenst, dq = set(), set(starts), deque(starts)
    while dq:
        p = dq.popleft()
        for e in range(b):
            q = d[p][e]
            if q not in seenst:
                seenst.add(q)
                tree.add((p, e))
                dq.append(q)
    cand = [(p, e) for p in range(k) for e in range(b) if p in seenst and (p, e) not in tree
            and not (p in starts and e == 0)]
    if not cand:
        return None
    p, e = rng.choice(cand)
    s = d[p][e]
    d.append(list(d[s]))
    acc = set(S.acc) | ({k} if s in S.acc else set())
    d[p][e] = k
    return DFA(b, d, acc, "mix", S.M, S.z)


ninf = 0
for trial in range(80):
    b = rx.choice([2, 3])
    M = rx.choice([2, 3, 4, 6])
    S = rand_dfa(rx, b, "mix", rx.randint(1, 4), M)
    S2 = S
    for _ in range(3):
        S3 = inflate_mix(S2, rx)
        check(S3 is not None, "mix inflation: a non-tree, non-forced-loop edge exists")
        S2 = S3 if S3 is not None else S2
    ok = S2.padded() and all(S.mem(n) == S2.mem(n) for n in range(1, 4000))
    check(ok, "mix inflation preserves language and the start-loop convention")
    ninf += ok
print(f"   mix L_N built and checked; {ninf}/80 triple inflations of random mixed DFAs OK", flush=True)

print(f"\nreferee2_check: {NPASS} passed, {NFAIL} failed")
sys.exit(1 if NFAIL else 0)
