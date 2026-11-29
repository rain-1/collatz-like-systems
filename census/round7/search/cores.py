"""UNSAT-core analysis for the T1932 separator search.

Hard facts: T(seed) in S, seed not in S.  Soft facts, one selector each:
  imp(x):  x in S => T(x) in S,   for x in a sample.
A minimal (irreducible) set of implications that is UNSAT at k states is
computed by deletion.  Output: the core, its implication graph, and the chains
that connect 11 forward and 8 backward.

usage: cores.py BASE FORM K [N]
"""
import json
import sys

from maps import T, T_inv
from sat import Builder


def core(base, form, k, sample, mp=T, verbose=False):
    B = Builder(k, base, form, 1, True)
    seed = mp.seed
    B.add([B.A(mp.step(seed))])
    B.add([-B.A(seed)])
    sel = {}
    for x in sample:
        s = next(B.ids)
        sel[s] = x
        B.add([-s, -B.A(x), B.A(mp.step(x))])
    assum = list(sel)
    if B.solver.solve(assumptions=assum):
        B.solver.delete()
        return None
    cur = list(B.solver.get_core() or [])
    # deletion-based minimisation
    i = 0
    while i < len(cur):
        trial = cur[:i] + cur[i + 1:]
        if not B.solver.solve(assumptions=trial):
            c2 = set(B.solver.get_core() or [])
            cur = [s for s in trial if s in c2]
        else:
            i += 1
        if verbose:
            print(i, len(cur), file=sys.stderr, flush=True)
    B.solver.delete()
    return sorted(sel[s] for s in cur)


def chains(core_xs, mp=T):
    """Split a core into maximal T-chains x, T x, T^2 x, ... (as lists)."""
    s = set(core_xs)
    heads = [x for x in s if T_inv(x) not in s]
    out = []
    for h in sorted(heads):
        c = [h]
        while mp.step(c[-1]) in s:
            c.append(mp.step(c[-1]))
        out.append(c + [mp.step(c[-1])])
    return out


if __name__ == "__main__":
    base, form, k = int(sys.argv[1]), sys.argv[2], int(sys.argv[3])
    N = int(sys.argv[4]) if len(sys.argv) > 4 else 400
    # sample: 1..N, the forward orbit of 11 (200 steps) and the backward orbit of 8 (200 steps)
    fwd, x = [], 11
    for _ in range(200):
        fwd.append(x)
        x = T.step(x)
    bwd, x = [], 8
    for _ in range(200):
        x = T_inv(x)
        bwd.append(x)
    sample = sorted(set(range(1, N + 1)) | set(fwd) | set(bwd))
    c = core(base, form, k, sample, verbose=False)
    if c is None:
        print(json.dumps(dict(base=base, form=form, k=k, N=N, status="SAT")))
        sys.exit(0)
    ch = chains(c)
    print(json.dumps(dict(base=base, form=form, k=k, N=N, core_size=len(c), core=c,
                          chains=ch)))
