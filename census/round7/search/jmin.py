"""For each k, the least J such that no k-state DFA accepts T^1(8..)..T^J(8) and
rejects 8, T^-1(8), ..., T^-(J-1)(8)  (labels only, no invariance constraints).
Also for random controls with the same bit lengths.  usage: jmin.py BASE FORM KMAX [SEEDS]"""
import json
import random
import sys

from labels import orbit_lists
from sat import Builder


def unsat(base, form, k, P, Q):
    B = Builder(k, base, form, 1, True)
    for n in P:
        B.add([B.A(n)])
    for n in Q:
        B.add([-B.A(n)])
    r = B.solver.solve()
    B.solver.delete()
    return not r


def jmin(base, form, k, P, Q, J0=1):
    J = J0
    while not unsat(base, form, k, P[:J], Q[:J]):
        J += 1
    return J


if __name__ == "__main__":
    base, form, kmax = int(sys.argv[1]), sys.argv[2], int(sys.argv[3])
    seeds = [int(s) for s in sys.argv[4].split(",")] if len(sys.argv) > 4 else []
    P, Q = orbit_lists(400)
    data = [("orbit", P, Q)]
    for sd in seeds:
        rnd = random.Random(sd)
        rl = lambda L: [rnd.randrange(1 << (x.bit_length() - 1), 1 << x.bit_length()) for x in L]
        while True:
            P2, Q2 = rl(P), rl(Q)
            if not set(P2) & set(Q2) and len(set(P2)) == len(P2) and len(set(Q2)) == len(Q2):
                break
        data.append((f"random{sd}", P2, Q2))
    for tag, P1, Q1 in data:
        J = 1
        row = []
        for k in range(1, kmax + 1):
            J = jmin(base, form, k, P1, Q1, J)
            row.append(J)
        print(json.dumps(dict(base=base, form=form, data=tag, jmin=row,
                              witness_last=dict(fwd=P1[row[-1]-1], bwd=Q1[row[-1]-1]))), flush=True)
