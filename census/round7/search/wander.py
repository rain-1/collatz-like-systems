"""Search for regular sets D with 8 in D and T^j(D) disjoint from D for 1 <= j <= J (F2).

Without further conditions D = {8} works for every J below the (unknown) return
time, so we also ask D to be "spread out": D must meet every dyadic block
[2^m, 2^(m+1)) for 3 <= m <= MMAX (on the sample).  The exact test of a
candidate uses the cylinder branches of T^j (F1): T^j(r + 3^j h) = c + 2^e h.

usage: wander.py BASE FORM J MMAX KMAX
"""
import json
import sys
import time
from collections import deque

from exact import Auto
from maps import T
from sat import Builder


def cylinders(j):
    """All (3^j, r, 2^e, c) with T^j(r + 3^j h) = c + 2^e h for h >= 0 (r >= 1)."""
    out = []
    M = 3 ** j
    for r in range(1, M + 1):
        x = r
        for _ in range(j):
            x = T.step(x)
        y2 = r + M
        for _ in range(j):
            y2 = T.step(y2)
        e = y2 - x
        assert e & (e - 1) == 0
        out.append((M, r, e, x))
    return out


def both_in(S, u, r, v, s, max_states=2_000_000):
    """Some h >= 0 with u h + r and v h + s both in S (S plain, M = 1)."""
    if S.mem(r) and S.mem(s):
        return 0
    b = S.base
    i1, st1, f1 = S.acceptor(0)
    i2, st2, f2 = S.acceptor(0)
    start = (r, s, i1, i2, False)
    parent = {start: None}
    dq = deque([start])
    while dq:
        node = dq.popleft()
        k1, k2, s1, s2, nz = node
        if nz and k1 == 0 and k2 == 0 and f1(s1) and f2(s2):
            ds = []
            while parent[node] is not None:
                node, e = parent[node]
                ds.append(e)
            h = 0
            for e in ds:
                h = h * b + e
            return h
        for e in range(b):
            t1, t2 = u * e + k1, v * e + k2
            nxt = (t1 // b, t2 // b, st1(s1, t1 % b), st2(s2, t2 % b), nz or e != 0)
            if nxt not in parent:
                parent[nxt] = (node, e)
                if len(parent) > max_states:
                    raise RuntimeError("budget")
                dq.append(nxt)
    return None


def wander_violation(S, J, cyl):
    for j in range(1, J + 1):
        for (u, r, v, s) in cyl[j]:
            h = both_in(S, u, r, v, s)
            if h is not None:
                x = u * h + r
                y = x
                for _ in range(j):
                    y = T.step(y)
                assert S.mem(x) and S.mem(y) and y == v * h + s
                return x, j
    return None


def search(base, form, J, mmax, kmax, N=3000, tlimit=1200):
    cyl = {j: cylinders(j) for j in range(1, J + 1)}
    t0 = time.time()
    for k in range(1, kmax + 1):
        B = Builder(k, base, form, 1, True)
        B.add([B.A(8)])
        sample = set(range(1, N + 1))
        added = set()

        def forbid(x):
            if x in added:
                return
            added.add(x)
            y = x
            for _ in range(J):
                y = T.step(y)
                B.add([-B.A(x), -B.A(y)])
        for x in sample:
            forbid(x)
        for m in range(3, mmax + 1):
            B.add([B.A(x) for x in range(1 << m, 1 << (m + 1)) if x <= N] or [B.A(1 << m)])
        it = 0
        while True:
            it += 1
            if not B.solver.solve():
                print(json.dumps(dict(base=base, form=form, J=J, mmax=mmax, k=k, status="UNSAT",
                                      iters=it, secs=round(time.time() - t0, 1))), flush=True)
                break
            S = B.model_auto()
            v = wander_violation(S, J, cyl)
            if v is None:
                acc_small = [n for n in range(1, 300) if S.mem(n)]
                print(json.dumps(dict(base=base, form=form, J=J, mmax=mmax, k=k, status="FOUND",
                                      iters=it, auto=S.to_json(), members_below_300=acc_small)),
                      flush=True)
                return S
            x, j = v
            for t in range(6):
                forbid(x)
                x = T.step(x)
            if time.time() - t0 > tlimit:
                print("timeout")
                return None
        B.solver.delete()


if __name__ == "__main__":
    a = sys.argv
    search(int(a[1]), a[2], int(a[3]), int(a[4]), int(a[5]))
