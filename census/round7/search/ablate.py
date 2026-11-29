"""Ablation: which constraints make the T1932 separator instance UNSAT at k states?

  labels : T^j(8) in S for 1 <= j <= J and T^-j(8) not in S for 0 <= j < J  (no implications)
  imps   : 11 in S, 8 not in S, and x in S => T(x) in S for 1 <= x <= N   (no other labels)
  offorb : labels as in `labels`, plus implications only for x <= N not within +-5000 steps of 8
           (whether such x lie on the orbit of 8 is unknown)
  full   : labels + all implications x <= N (the instance of sat.py, one CEGAR round)
All four sets of constraints are necessary for a separator, so UNSAT of any of them at k
proves that no separator with exactly k states (BFS normal form) exists.
PROVED (trivial): if S is a separator, S meets the orbit of 8 exactly in {T^j(8): j >= 1}.
So on-orbit implications add nothing beyond the labels; `labels` vs `offorb` vs `full`
measures what the implications at points not within +-5000 steps of 8 contribute.

usage: ablate.py BASE FORM KMIN KMAX [J N]   (run under `timeout`; the logged run used
an interrupt timer that CaDiCaL rejects, so it stopped at k = 16 (base 2) / 13 (base 3))
"""
import json
import sys
import time

from pysat.solvers import Cadical153  # noqa: F401
from labels import orbit_lists
from maps import T
from sat import Builder


def inst(base, form, k, kind, J, N, orb):
    B = Builder(k, base, form, 1, True)
    P, Q = orbit_lists(J)
    if kind in ("labels", "offorb", "full"):
        for n in P:
            B.add([B.A(n)])
        for n in Q:
            B.add([-B.A(n)])
    else:
        B.add([B.A(11)])
        B.add([-B.A(8)])
    if kind != "labels":
        for x in range(1, N + 1):
            if kind == "offorb" and x in orb:
                continue
            B.add([-B.A(x), B.A(T.step(x))])
    return B


def two_sided_orbit(L):
    from maps import T_inv
    s, x = {8}, 8
    for _ in range(L):
        x = T.step(x)
        s.add(x)
    x = 8
    for _ in range(L):
        x = T_inv(x)
        s.add(x)
    return s


if __name__ == "__main__":
    a = sys.argv
    base, form, kmin, kmax = int(a[1]), a[2], int(a[3]), int(a[4])
    J = int(a[5]) if len(a) > 5 else 300
    N = int(a[6]) if len(a) > 6 else 3000
    tl = float(a[7]) if len(a) > 7 else 300
    orb = two_sided_orbit(5000)
    for k in range(kmin, kmax + 1):
        for kind in ("labels", "imps", "offorb", "full"):
            t0 = time.time()
            B = inst(base, form, k, kind, J, N, orb)
            r = B.solver.solve()          # no time limit (CaDiCaL has no limited solve)
            st = "SAT" if r else "UNSAT"
            print(json.dumps(dict(base=base, form=form, k=k, kind=kind, J=J, N=N, status=st,
                                  secs=round(time.time() - t0, 1))), flush=True)
            B.solver.delete()
