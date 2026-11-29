"""N_min(k): the least N such that NO DFA with exactly k states (BFS normal form) accepts
11 = T(8), rejects 8, and satisfies  x in S => T(x) in S  for every 1 <= x <= N.

Incremental: keep the current model; add the implication for x only if the model breaks it.
PROVED (README section 4): orbit of 8 infinite  <=>  sup_k N_min(<=k) = infinity,
where N_min(<=k) = max_{k' <= k} N_min(k').  So these numbers can neither prove nor refute
anything by themselves; they measure how fast certificates must grow.

usage: nmin.py MAP BASE FORM KMAX [NMAX [M]]   (FORM mix needs M)
"""
import json
import sys
import time

from maps import ALL
from sat import Builder


def nmin(mp, base, form, k, nmax, M=1):
    B = Builder(k, base, form, M, True)
    s = mp.seed
    B.add([B.A(mp.step(s))])
    B.add([-B.A(s)])
    if not B.solver.solve():
        B.solver.delete()
        return 0, 0
    S = B.model_auto()
    calls = 1
    for x in range(1, nmax + 1):
        if S.mem(x) and not S.mem(mp.step(x)):
            B.add([-B.A(x), B.A(mp.step(x))])
            calls += 1
            if not B.solver.solve():
                B.solver.delete()
                return x, calls
            S = B.model_auto()
        else:
            B.add([-B.A(x), B.A(mp.step(x))])   # keep it so later models respect it
    B.solver.delete()
    return None, calls


if __name__ == "__main__":
    a = sys.argv
    mp = ALL[a[1]]
    base, form, kmax = int(a[2]), a[3], int(a[4])
    nmax = int(a[5]) if len(a) > 5 else 10 ** 6
    M = int(a[6]) if len(a) > 6 else 1
    for k in range(1, kmax + 1):
        t0 = time.time()
        n, c = nmin(mp, base, form, k, nmax, M)
        print(json.dumps(dict(map=mp.name, base=base, form=form, M=M, k=k, nmin=n, solver_calls=c,
                              secs=round(time.time() - t0, 1))), flush=True)
