"""Automatic sets and an exact test of forward invariance T(S) <= S.

An `Auto` is one of
  order='msb': DFA reads base-b digits of floor(n/M) most significant first,
               starting in state start[n mod M]  (M = 1 is a plain MSB DFA);
  order='lsb': DFA reads base-b digits of n least significant first (M = 1).
Conventions (padding invariance, so the language is a set of integers):
  msb: delta[s][0] == s for every start state s;
  lsb: acc(p) == acc(delta[p][0]) for every state p.
Membership of 0 is irrelevant (only positive integers are considered).

violation(S, mp) decides exactly whether some positive x in S has mp(x) not in S.
For every branch x = u q + r -> y = v q + s and every t mod M, put q = M q' + t,
so x mod M and y mod M are fixed and floor(x/M), floor(y/M) are affine in q'.
It then explores, digit by digit of q' (least significant first), the finite
product of the two carries with the two least-significant-first acceptors
(for msb this is the subset automaton of the reversed DFA, built on the fly).
Termination: carries are bounded and the acceptor state spaces are finite.
"""
from collections import deque


def digits_lsb(n, b):
    out = []
    while n:
        n, d = divmod(n, b)
        out.append(d)
    return out


class Auto:
    def __init__(self, base, delta, acc, order="msb", M=1, start=None):
        self.base, self.delta, self.acc, self.order, self.M = base, delta, set(acc), order, M
        self.start = list(start) if start is not None else [0] * M
        assert order in ("msb", "lsb") and (order == "msb" or M == 1)
        self.k = len(delta)
        self._check_conv()

    def _check_conv(self):
        b, d = self.base, self.delta
        if self.order == "msb":
            for s in set(self.start):
                assert d[s][0] == s, "msb padding convention violated"
        else:
            for p in range(self.k):
                assert (p in self.acc) == (d[p][0] in self.acc), "lsb padding convention violated"

    def mem(self, n):
        if self.order == "lsb":
            st = 0
            for e in digits_lsb(n, self.base):
                st = self.delta[st][e]
            return st in self.acc
        st = self.start[n % self.M]
        for e in reversed(digits_lsb(n // self.M, self.base)):
            st = self.delta[st][e]
        return st in self.acc

    # least-significant-first acceptor for numbers w (= floor(n/M)) with n = c mod M
    def acceptor(self, c):
        b, d = self.base, self.delta
        if self.order == "lsb":
            return (0, lambda st, e: d[st][e], lambda st: st in self.acc)
        pre = [[[p for p in range(self.k) if d[p][e] == t] for t in range(self.k)] for e in range(b)]

        def step(R, e):
            out = set()
            for t in R:
                out.update(pre[e][t])
            return frozenset(out)
        s0 = self.start[c]
        return (frozenset(self.acc), step, lambda R: s0 in R)

    def to_json(self):
        return dict(base=self.base, delta=self.delta, acc=sorted(self.acc), order=self.order,
                    M=self.M, start=self.start)

    @staticmethod
    def from_json(j):
        return Auto(j["base"], j["delta"], j["acc"], j["order"], j.get("M", 1), j.get("start"))


def _imp_violation(S, a1, b1, c1, a2, b2, c2, max_states):
    """Least-ish q >= 1 (BFS) with S-member  M(a1 q + b1)+c1  and non-member M(a2 q + b2)+c2."""
    base = S.base
    i1, st1, f1 = S.acceptor(c1)
    i2, st2, f2 = S.acceptor(c2)
    start = (b1, b2, i1, i2, False)
    parent = {start: None}
    dq = deque([start])
    while dq:
        node = dq.popleft()
        k1, k2, s1, s2, nz = node
        if nz and k1 == 0 and k2 == 0 and f1(s1) and not f2(s2):
            ds = []
            while parent[node] is not None:
                node, e = parent[node]
                ds.append(e)
            q = 0
            for e in ds:              # ds is most significant digit first
                q = q * base + e
            return q
        for e in range(base):
            t1, t2 = a1 * e + k1, a2 * e + k2
            nxt = (t1 // base, t2 // base, st1(s1, t1 % base), st2(s2, t2 % base), nz or e != 0)
            if nxt not in parent:
                parent[nxt] = (node, e)
                if len(parent) > max_states:
                    raise RuntimeError("state budget exceeded")
                dq.append(nxt)
    return None


def violation(S, mp, max_states=3_000_000):
    """Return (x, mp(x)) with x >= 1, x in S, mp(x) not in S; or None (exact)."""
    M = S.M
    for x, y in mp.points:
        if S.mem(x) and not S.mem(y):
            return x, y
    for (u, r, v, s) in mp.branches:
        for t in range(M):
            X0, Y0 = u * t + r, v * t + s          # q' = 0
            if X0 >= 1 and S.mem(X0) and not S.mem(Y0):
                return X0, Y0
            q = _imp_violation(S, u, X0 // M, X0 % M, v, Y0 // M, Y0 % M, max_states)
            # x = u (M q + t) + r = M (u q) + X0 ; floor(x/M) = u q + X0//M
            if q is not None:
                x = u * (M * q + t) + r
                y = v * (M * q + t) + s
                assert mp.step(x) == y
                assert S.mem(x) and not S.mem(y), "internal error in violation()"
                return x, y
    return None


def certifies(S, mp):
    """None if S is a separator for mp's seed, else a reason string."""
    s = mp.seed
    if S.mem(s):
        return "seed accepted"
    if not S.mem(mp.step(s)):
        return "T(seed) rejected"
    v = violation(S, mp)
    if v is not None:
        return f"closure fails at {v[0]} -> {v[1]}"
    return None
