"""Minimal UNSAT cores of the N_min certificates, classified by orbit.

For (base, form, k): sample = 1..N_min(k); compute an irreducible set of implications
x => T(x) (cores.core, deletion based) that with 11 in S, 8 not in S is UNSAT at k states.
Each core element is tagged: 'o+j' / 'o-j' (x = T^j(8) / T^-j(8)), 'cyc<len>' (known cycle),
or 'orb<m>' where m is the least element found in the orbit of x within 4000 steps both ways
(orbits that are neither the orbit of 8 nor a known cycle).

usage: core_classes.py BASE FORM K1 K2 NMINFILE
"""
import json
import sys

from cores import core
from maps import T, T_inv

idx, x = {8: 0}, 8
for j in range(1, 4000):
    x = T.step(x); idx.setdefault(x, j)
x = 8
for j in range(1, 4000):
    x = T_inv(x); idx.setdefault(x, -j)
CYC = {}
for c in [(1,), (2, 3), (4, 5, 7, 9, 6), (44, 59, 79, 105, 70, 93, 62, 83, 111, 74, 99, 66)]:
    for y in c:
        CYC[y] = len(c)


def tag(x):
    if x in idx:
        j = idx[x]
        return f"o{j:+d}"
    if x in CYC:
        return f"cyc{CYC[x]}"
    m, y, z = x, x, x
    for _ in range(4000):
        y, z = T.step(y), T_inv(z)
        m = min(m, y, z)
    return f"orb{m}"


if __name__ == "__main__":
    base, form, k1, k2, nf = int(sys.argv[1]), sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
    nm = {json.loads(l)["k"]: json.loads(l)["nmin"] for l in open(nf) if l.startswith("{")}
    for k in range(k1, k2 + 1):
        if k not in nm or not nm[k]:
            continue
        c = core(base, form, k, list(range(1, nm[k] + 1)))
        tags = [tag(x) for x in c]
        print(json.dumps(dict(base=base, form=form, k=k, nmin=nm[k], core_size=len(c),
                              core=list(zip(c, tags)),
                              n_on_orbit=sum(t.startswith("o") and not t.startswith("orb") for t in tags),
                              n_cycle=sum(t.startswith("cyc") for t in tags),
                              n_other=sum(t.startswith("orb") for t in tags))), flush=True)
