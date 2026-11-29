"""Seed-free search: a k-state automatic S with T(S) <= S and SOME entry point
z <= Z (z not in S, T(z) in S).  Any such S has a nonempty wandering entry set,
so it would prove that T has an infinite orbit (open); every hit is checked exactly.
Constraints are necessary, so UNSAT at k proves: no S with <= k states (all k)
is forward invariant with an entry point z <= Z.

usage: rigid.py BASE FORM KMAX Z [N]
"""
import json
import sys
import time

from exact import violation
from maps import T
from sat import Builder


def run(base, form, kmax, Z, N=3000, tlimit=1400, mp=T):
    t0 = time.time()
    for k in range(1, kmax + 1):
        B = Builder(k, base, form, 1, True)
        imps = set()

        def imp(x):
            if x not in imps:
                imps.add(x)
                B.add([-B.A(x), B.A(mp.step(x))])
        for x in range(1, N + 1):
            imp(x)
        sel = []
        for z in range(1, Z + 1):
            e = next(B.ids)
            sel.append(e)
            B.add([-e, -B.A(z)])
            B.add([-e, B.A(mp.step(z))])
        B.add(sel)
        it = 0
        while True:
            it += 1
            if not B.solver.solve():
                print(json.dumps(dict(base=base, form=form, Z=Z, N=N, k=k, status="UNSAT", iters=it,
                                      secs=round(time.time() - t0, 1))), flush=True)
                break
            S = B.model_auto()
            v = violation(S, mp)
            if v is None:
                print(json.dumps(dict(base=base, form=form, k=k, status="FOUND", auto=S.to_json())), flush=True)
                return S
            x = v[0]
            for _ in range(12):
                imp(x)
                x = mp.step(x)
            if time.time() - t0 > tlimit:
                print(json.dumps(dict(base=base, form=form, k=k, status="TIMEOUT")))
                return None
        B.solver.delete()


if __name__ == "__main__":
    a = sys.argv
    run(int(a[1]), a[2], int(a[3]), int(a[4]), int(a[5]) if len(a) > 5 else 3000)
