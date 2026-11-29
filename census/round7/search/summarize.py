"""Print, for every run file, the largest K such that every k = 1..K is UNSAT (no gaps),
from runs/*.jsonl (sat.py, CEGAR with N = 3000 and 300+300 orbit labels) and
logs/nmin_*.out (nmin.py: implications on [1, N_min(k)] only)."""
import glob
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def contiguous(recs, unsat):
    ks = {r["k"]: r for r in recs}
    K = 0
    while K + 1 in ks and unsat(ks[K + 1]):
        K += 1
    return K, ks


out = {}
for f in sorted(glob.glob(os.path.join(HERE, "runs", "*.jsonl"))):
    recs = [json.loads(l) for l in open(f) if l.startswith("{")]
    K, ks = contiguous(recs, lambda r: r["status"] == "UNSAT")
    found = [r for r in recs if r["status"] == "FOUND"]
    print(f"{os.path.basename(f):24s} UNSAT for all k <= {K:3d}   found={len(found)}")
    out[os.path.basename(f)] = K
for f in sorted(glob.glob(os.path.join(HERE, "logs", "nmin_*.out"))):
    recs = [json.loads(l) for l in open(f) if l.startswith("{")]
    K, ks = contiguous(recs, lambda r: r["nmin"] is not None)
    row = [ks[k]["nmin"] for k in range(1, K + 1)]
    mx = 0
    cum = []
    for v in row:
        mx = max(mx, v)
        cum.append(mx)
    print(f"{os.path.basename(f):24s} UNSAT for all k <= {K:3d}   N_min(<=k): {cum}")
