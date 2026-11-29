"""CEGAR SAT search for automatic separators (needs python-sat; use ./.venv/bin/python).

Unknown: a DFA with k states over base-b digits, in one of the forms of exact.Auto:
  msb       : plain MSB-first DFA, start 0, delta[0][0] = 0
  lsb       : plain LSB-first DFA, start 0, acc(p) = acc(delta[p][0])
  mixM      : membership of n decided by an MSB DFA on floor(n/M) started in a
              state chosen (by the solver) for the class n mod M.
Constraints (each one NECESSARY for every separator S, so UNSAT proves that no
separator of that form and size exists):
  * T^j(seed') in S for the listed forward points (seed' = T(seed)),
  * T^{-j}(seed) not in S for the listed backward points,
  * x in S  =>  T(x) in S  for every sampled x.
Symmetry breaking: BFS normal form of Ulyantsev, Zakirzyanov,
Shalyto (2015).  Every DFA whose k states are all reachable is isomorphic to
exactly one DFA in BFS normal form; we run every k from 1 upward, so
UNSAT for all k' <= k proves "no separator with at most k states" (states of the
minimal DFA of the zero-padded language; in the mix form, of a DFA all of whose
states are reachable from the chosen starts; there the BFS order is taken from a
virtual root whose edges are the class starts, see _bfs).
A model is turned into an Auto and tested exactly (exact.violation); a
counterexample x adds the implications along x, T(x), T^2(x), ...
"""
import itertools
import json
import sys
import time

from pysat.solvers import Cadical153

from exact import Auto, violation, digits_lsb


class Builder:
    def __init__(self, k, base, form, M=1, symbreak=True, selectors=False):
        self.k, self.b, self.form, self.M = k, base, form, M
        self.ids = itertools.count(1)
        self.cl = []
        self.solver = Cadical153()
        self.selectors = selectors
        K, B = k, base
        nv = lambda: next(self.ids)
        self.y = [[[nv() for _ in range(K)] for _ in range(B)] for _ in range(K)]
        self.f = [nv() for _ in range(K)]
        for i in range(K):
            for c in range(B):
                self.add([self.y[i][c][j] for j in range(K)])
                for j1 in range(K):
                    for j2 in range(j1 + 1, K):
                        self.add([-self.y[i][c][j1], -self.y[i][c][j2]])
        if form == "msb":
            self.add([self.y[0][0][0]])
        elif form == "lsb":
            for p in range(K):
                for j in range(K):
                    self.add([-self.y[p][0][j], -self.f[p], self.f[j]])
                    self.add([-self.y[p][0][j], self.f[p], -self.f[j]])
        else:  # mix
            self.z = [[nv() for _ in range(K)] for _ in range(M)]
            for c in range(M):
                self.add(self.z[c])
                for j1 in range(K):
                    for j2 in range(j1 + 1, K):
                        self.add([-self.z[c][j1], -self.z[c][j2]])
                    self.add([-self.z[c][j1], self.y[j1][0][j1]])
        if symbreak and (K > 1 or form == "mix"):
            self._bfs()
        self.node = {}
        self.avar = {}

    def add(self, c):
        self.solver.add_clause(c)

    def _bfs(self):
        """BFS normal form (Ulyantsev-Zakirzyanov-Shalyto), generic over a root.

        Positions: plain forms: state i at position i, state 0 is the root;
        mix: position 0 is a virtual root whose edges are the class starts z[c]
        (symbols ordered by c), state i at position i+1.  Every DFA all of whose
        states are reachable from the root has exactly one numbering in which
        states appear in BFS order (children in symbol order)."""
        K, B, y, nv = self.k, self.b, self.y, lambda: next(self.ids)
        if self.form == "mix":
            pos = lambda j: j + 1
            def E(p, j):
                return [self.z[c][j] for c in range(self.M)] if p == 0 else [y[p - 1][c][j] for c in range(B)]
            targets = list(range(K))
        else:
            pos = lambda j: j
            def E(p, j):
                return [y[p][c][j] for c in range(B)]
            targets = list(range(1, K))
        t, par, m = {}, {}, {}
        for j in targets:
            for p in range(pos(j)):
                t[p, j] = nv()
                ors = E(p, j)
                self.add([-t[p, j]] + ors)
                for v in ors:
                    self.add([-v, t[p, j]])
            for p in range(pos(j)):
                par[j, p] = nv()
                self.add([-par[j, p], t[p, j]])
                for q in range(p):
                    self.add([-par[j, p], -t[q, j]])
                self.add([par[j, p], -t[p, j]] + [t[q, j] for q in range(p)])
            self.add([par[j, p] for p in range(pos(j))])
            for p in range(pos(j)):
                ors = E(p, j)
                for c in range(len(ors)):
                    m[p, c, j] = nv()
                    self.add([-m[p, c, j], ors[c]])
                    for c2 in range(c):
                        self.add([-m[p, c, j], -ors[c2]])
                    self.add([m[p, c, j], -ors[c]] + [ors[c2] for c2 in range(c)])
        for a, j in enumerate(targets[:-1]):
            j2 = targets[a + 1]
            for p in range(pos(j)):
                for q in range(p):
                    self.add([-par[j, p], -par[j2, q]])
                nsym = len(E(p, j))
                for c in range(nsym):
                    for c2 in range(c):
                        self.add([-par[j, p], -par[j2, p], -m[p, c, j], -m[p, c2, j2]])

    # word of n and its root
    def word(self, n):
        if self.form == "lsb":
            return ("r",), digits_lsb(n, self.b)
        if self.form == "msb":
            return ("r",), list(reversed(digits_lsb(n, self.b)))
        return ("c", n % self.M), list(reversed(digits_lsb(n // self.M, self.b)))

    def state_of(self, key):
        """state vars (list of k literals; one of them true) for node key=(root, tuple(word))."""
        if key in self.node:
            return self.node[key]
        root, w = key
        K = self.k
        if len(w) == 0:
            if root == ("r",):
                v = [next(self.ids) for _ in range(K)]
                self.add([v[0]])
            else:
                v = self.z[root[1]]
            self.node[key] = v
            return v
        par = self.state_of((root, w[:-1]))
        d = w[-1]
        v = [next(self.ids) for _ in range(K)]
        for pp in range(K):
            for r in range(K):
                self.add([-par[pp], -self.y[pp][d][r], v[r]])
        self.node[key] = v
        return v

    def A(self, n):
        if n in self.avar:
            return self.avar[n]
        root, w = self.word(n)
        x = self.state_of((root, tuple(w)))
        a = next(self.ids)
        for r in range(self.k):
            self.add([-x[r], -self.f[r], a])
            self.add([-x[r], self.f[r], -a])
        self.avar[n] = a
        return a

    def model_auto(self):
        m = set(v for v in self.solver.get_model() if v > 0)
        K, B = self.k, self.b
        delta = [[next(j for j in range(K) if self.y[i][c][j] in m) for c in range(B)] for i in range(K)]
        acc = [i for i in range(K) if self.f[i] in m]
        if self.form == "mix":
            start = [next(j for j in range(K) if self.z[c][j] in m) for c in range(self.M)]
            return Auto(B, delta, acc, "msb", self.M, start)
        return Auto(B, delta, acc, self.form)


def orbit_data(mp, nfwd, nbwd, inv=None):
    fwd = []
    x = mp.step(mp.seed)
    for _ in range(nfwd):
        fwd.append(x)
        x = mp.step(x)
    bwd = [mp.seed]
    if inv is not None:
        x = mp.seed
        for _ in range(nbwd):
            x = inv(x)
            if x is None:
                break
            bwd.append(x)
    return fwd, bwd


def search_k(mp, k, base, form, M, fwd, bwd, sample, maxiter=400, symbreak=True, log=None,
             cex_len=12, deadline=None):
    """Return ('UNSAT', nimpl, iters) or ('FOUND', Auto, iters) or ('TIMEOUT', ...)."""
    B = Builder(k, base, form, M, symbreak)
    for n in fwd:
        B.add([B.A(n)])
    for n in bwd:
        B.add([-B.A(n)])
    imps = set()

    def imp(x):
        if x in imps:
            return
        imps.add(x)
        B.add([-B.A(x), B.A(mp.step(x))])
    for x in sample:
        imp(x)
    it = 0
    while True:
        it += 1
        if deadline is not None and time.time() > deadline:
            return ("TIMEOUT", len(imps), it)
        ok = B.solver.solve()
        if not ok:
            B.solver.delete()
            return ("UNSAT", len(imps), it)
        S = B.model_auto()
        v = violation(S, mp)
        if v is None:
            B.solver.delete()
            return ("FOUND", S, it)
        x = v[0]
        for _ in range(cex_len):
            imp(x)
            x = mp.step(x)
        if it >= maxiter:
            B.solver.delete()
            return ("GAVEUP", len(imps), it)


def run(mp, base, form, kmax, M=1, N=2000, nfwd=300, nbwd=300, inv=None, budget=1200, out=None, kmin=1):
    fwd, bwd = orbit_data(mp, nfwd, nbwd, inv)
    sample = list(range(1, N + 1)) + fwd + bwd
    t0 = time.time()
    res = []
    for k in range(kmin, kmax + 1):
        t1 = time.time()
        r = search_k(mp, k, base, form, M, fwd, bwd, sample, deadline=t0 + budget)
        rec = dict(map=mp.name, base=base, form=form, M=M, k=k, status=r[0],
                   iters=r[2], secs=round(time.time() - t1, 2))
        if r[0] == "FOUND":
            rec["auto"] = r[1].to_json()
        else:
            rec["impls"] = r[1]
        res.append(rec)
        line = json.dumps(rec)
        print(line, flush=True)
        if out:
            with open(out, "a") as fh:
                fh.write(line + "\n")
        if r[0] != "UNSAT":
            break
    return res


if __name__ == "__main__":
    import argparse
    from maps import ALL, T_inv
    ap = argparse.ArgumentParser()
    ap.add_argument("map")
    ap.add_argument("base", type=int)
    ap.add_argument("form", choices=["msb", "lsb", "mix"])
    ap.add_argument("kmax", type=int)
    ap.add_argument("--M", type=int, default=1)
    ap.add_argument("--N", type=int, default=2000)
    ap.add_argument("--budget", type=float, default=1200)
    ap.add_argument("--out", default=None)
    ap.add_argument("--kmin", type=int, default=1)
    ap.add_argument("--nfwd", type=int, default=300)
    a = ap.parse_args()
    mp = ALL[a.map]
    inv = T_inv if mp.name.startswith("T1932") else None
    run(mp, a.base, a.form, a.kmax, a.M, a.N, nfwd=a.nfwd, nbwd=a.nfwd, inv=inv, budget=a.budget, out=a.out, kmin=a.kmin)
