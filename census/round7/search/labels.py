"""Labels-only separation: least k such that some k-state DFA (BFS normal form,
same conventions as sat.py) accepts every point of list P and rejects every point
of list Q.  No invariance constraints.  Used to compare the orbit of 8 with
random controls.  usage: labels.py BASE FORM J [random SEED]"""
import json
import random
import sys
import time

from maps import T, T_inv
from sat import Builder


def min_sep(base, form, P, Q, kmax=60, tlimit=1500):
    t0 = time.time()
    for k in range(1, kmax + 1):
        B = Builder(k, base, form, 1, True)
        for n in P:
            B.add([B.A(n)])
        for n in Q:
            B.add([-B.A(n)])
        ok = B.solver.solve()
        B.solver.delete()
        if ok:
            return k, round(time.time() - t0, 1)
        if time.time() - t0 > tlimit:
            return f">{k}", round(time.time() - t0, 1)
    return None, None


def orbit_lists(J):
    P, x = [], 11
    for _ in range(J):
        P.append(x)
        x = T.step(x)
    Q, x = [8], 8
    for _ in range(J - 1):
        x = T_inv(x)
        Q.append(x)
    return P, Q


if __name__ == "__main__":
    base, form, J = int(sys.argv[1]), sys.argv[2], int(sys.argv[3])
    P, Q = orbit_lists(J)
    tag = "orbit"
    if len(sys.argv) > 5:
        rnd = random.Random(int(sys.argv[5]))
        # random control: same bit lengths, random values, disjoint
        def rl(L):
            out = []
            for x in L:
                L2 = x.bit_length()
                out.append(rnd.randrange(1 << (L2 - 1), 1 << L2) if L2 > 1 else 1)
            return out
        P, Q = rl(P), rl(Q)
        Q = [q for q in Q if q not in set(P)]
        tag = f"random{sys.argv[5]}"
    k, secs = min_sep(base, form, P, Q)
    print(json.dumps(dict(base=base, form=form, J=J, data=tag, min_k=k, secs=secs)))
