"""Exact checks for round7/search.  Run with ./.venv/bin/python check.py  (about 3-6 minutes).
Exits 0 only if every assertion passes.

 1. maps.py agrees with the census step functions (round 2 / round 3) on 1..20000.
 2. exact.violation agrees with an independent brute force and (msb) with the
    round-2 autolib.closure_violation verdict, on random DFAs; every returned
    witness is a genuine violation.
 3. Validation: the CEGAR search FINDS separators for perm12_s7, F1..F4, race_s21,
    swT2_8_s8 (mix, M = 2304); each is verified three ways.
 4. Controls with a periodic seed (permswap with seed 8, T with seed 44): UNSAT.
 5. T1932: small UNSAT bounds re-proved here (the large ones are in runs/*.jsonl).
 6. Core analysis (base 2, msb, k = 4): the minimal core lies on the orbit of 8.
 7. Labels-only J_min for base 2 msb, k <= 8.
 8. Wandering-set automata of README section 6 verified exactly for j <= J; D4 exactly for
    j <= 11 and failing at j = 12 (check_d4_wander.py).
 9. N_min(k) certificates: recomputed, sharp (N_min - 1 has a k-state witness), the
    periodic control saturates at max(cycle), and the set L_N of Lemma N is closed on [1,N];
    the automaton sizes of Lemma N(b) (check_lemmaN_bounds.py).
"""
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "..", "round2", "automata"))
sys.path.insert(0, os.path.join(HERE, "..", "..", "round3", "divergence"))

from exact import Auto, violation, certifies           # noqa: E402
from maps import ALL, T, T_inv, SWAP, T44, PERM12, FX10, SWT28, RACE, F  # noqa: E402
import sat                                              # noqa: E402

ok_count = 0


def ok(cond, msg):
    global ok_count
    assert cond, msg
    ok_count += 1


# ------------------------------------------------------------------ 1. maps
import systems as S3          # round 3 divergence systems   # noqa: E402
for sid, mp in [("perm12_s7", PERM12), ("fx10_64_s7", FX10), ("swT2_8_s8", SWT28), ("race_s21", RACE)]:
    st = S3.get(sid)["step"]
    ok(all(st(n) == mp.step(n) for n in range(1, 20001)), f"map {sid}")
    ok(S3.get(sid)["seed"] == mp.seed, f"seed {sid}")
ok(all(T_inv(T.step(n)) == n and T.step(T_inv(n)) == n for n in range(1, 100001)), "T inverse")
ok(all(SWAP.step(n) == SWAP.ref(n) for n in range(1, 20001)), "swap")
x, per = 8, None
for i in range(1, 100):
    x = SWAP.step(x)
    if x == 8:
        per = i
        break
ok(per is not None, "8 periodic under permswap")
x = 44
cyc = [44]
for _ in range(11):
    x = T.step(x)
    cyc.append(x)
ok(T.step(x) == 44 and sorted(cyc) == sorted([44, 59, 79, 105, 70, 93, 62, 83, 111, 74, 99, 66]), "44-cycle")
for t in range(1, 5):
    f = F(t)
    ok(all(f.step(n) == f.ref(n) for n in range(1, 20001)), f"F{t}")
    # shiftT identity: H_t(F_t(n)) = J(H_t(n)) on the parity class, J(3q)=2q+2 (q>=1)
    s = 3 * (4 - t)
    J = lambda u: (2 * (u // 3) + 2) if u % 3 == 0 else (4 * (u // 3) + (1 if u % 3 == 1 else 3))
    ok(all((f.step(n) + s) // 2 == J((n + s) // 2) for n in range(1, 5000) if n % 2 == t % 2), f"F{t} conj")


# ------------------------------------------- 2. exact checker vs brute force
import autolib                # noqa: E402


def brute(S, mp, lim):
    for x in range(1, lim):
        if S.mem(x) and not S.mem(mp.step(x)):
            return x
    return None


def lsb_to_msb(S):
    """Reverse-determinise an LSB DFA into an MSB DFA (independent of exact.py)."""
    b = S.base
    start = frozenset(S.acc)
    idx, todo, delta, acc = {start: 0}, [start], [], []
    while todo:
        R = todo.pop(0)
        row = []
        for d in range(b):
            R2 = frozenset(p for p in range(S.k) if S.delta[p][d] in R)
            if R2 not in idx:
                idx[R2] = len(idx)
                todo.append(R2)
            row.append(idx[R2])
        delta.append(row)
        acc.append(0 in R)
    return dict(base=b, delta=delta, acc={i for i, a in enumerate(acc) if a})


rnd = random.Random(2026)
nviol = 0
for trial in range(240):
    b = rnd.choice([2, 3, 6])
    k = rnd.randint(1, 4)
    order = rnd.choice(["msb", "lsb"])
    d = [[rnd.randrange(k) for _ in range(b)] for _ in range(k)]
    if order == "msb":
        d[0][0] = 0
        acc = {i for i in range(k) if rnd.random() < 0.6}
    else:
        # enforce acc(p) = acc(delta(p,0)) by choosing acc constant on 0-orbits
        acc = set()
        comp = {}
        for p in range(k):
            q, seen = p, []
            while q not in seen:
                seen.append(q)
                q = d[q][0]
            comp[p] = min(seen[seen.index(q):])
        lab = {c: rnd.random() < 0.6 for c in set(comp.values())}
        acc = {p for p in range(k) if lab[comp[p]]}
    S = Auto(b, d, acc, order)
    mp = rnd.choice([T, SWAP, PERM12])
    v = violation(S, mp)
    bf = brute(S, mp, 3000)
    if v is not None:
        nviol += 1
        x, y = v
        ok(S.mem(x) and not S.mem(y) and mp.step(x) == y, "witness genuine")
    else:
        ok(bf is None, f"exact says closed but brute force finds {bf}")
    if mp is T:
        dfa = dict(base=b, delta=d, acc=acc) if order == "msb" else lsb_to_msb(S)
        av = autolib.closure_violation(dfa, [(3, 0, 2, 0), (3, 1, 4, 1), (3, 2, 4, 3)])
        ok((av is None) == (v is None), "autolib verdict agrees")
ok(nviol > 50, "enough violating instances tested")


# ---------------- 2b. BFS symmetry breaking never excludes a DFA (soundness of UNSAT)
from sat import Builder       # noqa: E402


def reachable(d):
    seen, todo = {0}, [0]
    while todo:
        p = todo.pop()
        for q in d[p]:
            if q not in seen:
                seen.add(q)
                todo.append(q)
    return len(seen) == len(d)


def lab_sat(k, b, form, lab, symbreak):
    B = Builder(k, b, form, 1, symbreak)
    for n, a in lab:
        B.add([B.A(n)] if a else [-B.A(n)])
    r = B.solver.solve()
    B.solver.delete()
    return r


ntest = 0
while ntest < 150:
    b = rnd.choice([2, 3])
    k = rnd.randint(2, 5)
    form = rnd.choice(["msb", "lsb"])
    d = [[rnd.randrange(k) for _ in range(b)] for _ in range(k)]
    if form == "msb":
        d[0][0] = 0
    if not reachable(d):
        continue
    if form == "msb":
        acc = {i for i in range(k) if rnd.random() < 0.5}
    else:
        comp = {}
        for p in range(k):
            q, seen = p, []
            while q not in seen:
                seen.append(q)
                q = d[q][0]
            comp[p] = min(seen[seen.index(q):])
        lab0 = {c: rnd.random() < 0.5 for c in set(comp.values())}
        acc = {p for p in range(k) if lab0[comp[p]]}
    S = Auto(b, d, acc, form)
    lab = [(n, S.mem(n)) for n in range(1, 400)]
    ok(lab_sat(k, b, form, lab, True), "symmetry breaking excluded a genuine DFA")
    ntest += 1
# with random labels, the least k is the same with and without symmetry breaking
for trial in range(12):
    b = rnd.choice([2, 3])
    form = rnd.choice(["msb", "lsb"])
    lab = [(n, rnd.random() < 0.5) for n in rnd.sample(range(1, 200), 14)]
    m1 = next(k for k in range(1, 30) if lab_sat(k, b, form, lab, True))
    m2 = next(k for k in range(1, 30) if lab_sat(k, b, form, lab, False))
    ok(m1 == m2, "min k with and without symmetry breaking")


def lab_sat_mix(k, b, M, lab, symbreak):
    B = Builder(k, b, "mix", M, symbreak)
    for n, a in lab:
        B.add([B.A(n)] if a else [-B.A(n)])
    r = B.solver.solve()
    B.solver.delete()
    return r


ntest = 0
while ntest < 80:
    b, k, M = rnd.choice([2, 3]), rnd.randint(1, 4), rnd.choice([2, 3, 6])
    d = [[rnd.randrange(k) for _ in range(b)] for _ in range(k)]
    starts = [rnd.randrange(k) for _ in range(M)]
    for st in set(starts):
        d[st][0] = st
    seen, todo = set(starts), list(set(starts))
    while todo:
        p = todo.pop()
        for q in d[p]:
            if q not in seen:
                seen.add(q)
                todo.append(q)
    if len(seen) < k or any(d[st][0] != st for st in set(starts)):
        continue
    acc = {i for i in range(k) if rnd.random() < 0.5}
    S = Auto(b, d, acc, "msb", M, starts)
    ok(lab_sat_mix(k, b, M, [(n, S.mem(n)) for n in range(1, 300)], True), "mix symmetry breaking")
    ntest += 1
for trial in range(8):
    b, M = rnd.choice([2, 3]), rnd.choice([2, 3, 6])
    lab = [(n, rnd.random() < 0.5) for n in rnd.sample(range(1, 200), 16)]
    m1 = next(k for k in range(1, 30) if lab_sat_mix(k, b, M, lab, True))
    m2 = next(k for k in range(1, 30) if lab_sat_mix(k, b, M, lab, False))
    ok(m1 == m2, "mix min k with and without symmetry breaking")


# ------------------------------------------------------ 3. validation finds
def residue_check_union(S, mp):
    """S of mix form whose reachable states are absorbing all/none: S is a union of
    classes mod M.  Exact check by residues: mp is affine on classes mod P with
    slope a/c, so mp(n + c*P*M) = mp(n) mod M."""
    M = S.M
    for st in set(S.start):
        ok(all(S.delta[st][e] == st for e in range(S.base)), "absorbing")
    member = [S.start[c] in S.acc for c in range(M)]
    L = 1
    for (a, bb, c) in mp.rules:
        L = max(L, c)
    span = L * mp.P * M
    for n in range(1, span + 1):
        if member[n % M] and not member[mp.step(n) % M]:
            return n
    return None


def verify_three_ways(S, mp):
    ok(certifies(S, mp) is None, f"{mp.name}: exact product check")          # way 1
    lim = 200000 if mp.P < 100 else 60000
    ok(not S.mem(mp.seed) and S.mem(mp.step(mp.seed)), "seed facts")
    ok(brute(S, mp, lim) is None, f"{mp.name}: brute force to {lim}")       # way 2
    r = random.Random(7)
    for _ in range(3000):
        x = r.randrange(1, 10 ** 30)
        if S.mem(x):
            ok(S.mem(mp.step(x)), f"{mp.name}: random large x")
    if S.M == 1:                                                              # way 3
        dfa = S.to_json()
        dfa = dict(base=S.base, delta=S.delta, acc=S.acc) if S.order == "msb" else lsb_to_msb(S)
        okv = autolib.closure_violation(dfa, mp.branches) is None
        # the autolib verdict is exact; its seed test:
        ok(okv and autolib.accepts(dfa, mp.step(mp.seed)) and not autolib.accepts(dfa, mp.seed),
           f"{mp.name}: autolib")
    else:
        ok(residue_check_union(S, mp) is None, f"{mp.name}: residue check")
    # orbit of the seed stays in S for 2000 steps and never returns
    x = mp.step(mp.seed)
    for _ in range(2000):
        ok(S.mem(x) and x != mp.seed, "orbit in S")
        x = mp.step(x)


found = {}
for mp, base, form, kmax, M, N in [(PERM12, 12, "msb", 4, 1, 500), (PERM12, 2, "lsb", 9, 1, 500),
                                   (F(1), 2, "msb", 4, 1, 500), (F(2), 3, "lsb", 6, 1, 500),
                                   (F(3), 6, "lsb", 4, 1, 500), (F(4), 2, "msb", 7, 1, 500),
                                   (RACE, 6, "lsb", 5, 1, 500), (RACE, 3, "msb", 6, 1, 500),
                                   (SWT28, 2, "mix", 2, 2304, 8000),
                                   (ALL["fx10_64_entry"], 2, "mix", 2, 64, 3000)]:
    res = sat.run(mp, base, form, kmax, M=M, N=N, budget=600)
    ok(res[-1]["status"] == "FOUND", f"validation {mp.name} {base} {form}")
    S = Auto.from_json(res[-1]["auto"])
    verify_three_ways(S, mp)
    found[mp.name, base, form] = S
S = found["swT2_8_s8", 2, "mix"]
ncls = sum(S.start[c] in S.acc for c in range(2304))
print("swT2_8 separator classes mod 2304:", ncls)
S = found["fx10_64_entry", 2, "mix"]
cls = sorted(c for c in range(64) if S.start[c] in S.acc)
print("fx10 separator classes mod 64:", cls)
ok(cls == [10, 20, 21, 42, 53, 55], "fx10 trap recovered")

# ------------------------------------------------------------ 4. controls
for mp in (SWAP, T44):
    for base, form in [(2, "msb"), (3, "lsb"), (6, "msb")]:
        res = sat.run(mp, base, form, 6, N=300, budget=300)
        ok(all(r["status"] == "UNSAT" for r in res) and len(res) == 6, f"control {mp.name}")

# --------------------------------------------- 5. small T1932 bounds re-proved
for base, form, kk in [(2, "msb", 12), (2, "lsb", 10), (3, "msb", 10), (3, "lsb", 10),
                       (4, "msb", 9), (6, "msb", 8), (6, "lsb", 8), (12, "msb", 7), (12, "lsb", 7)]:
    res = sat.run(T, base, form, kk, N=2000, inv=T_inv, budget=900)
    ok(len(res) == kk and all(r["status"] == "UNSAT" for r in res), f"T1932 {base} {form} <= {kk}")
for M in (6, 12, 36):
    res = sat.run(T, 2, "mix", 3, M=M, N=2000, inv=T_inv, budget=600)
    ok(len(res) == 3 and all(r["status"] == "UNSAT" for r in res), f"T1932 mix {M}")

# ----------------------------------------------------------- 6. a core
import cores                  # noqa: E402
orb = set()
x = 8
for _ in range(3000):
    orb.add(x)
    x = T.step(x)
x = 8
for _ in range(3000):
    orb.add(x)
    x = T_inv(x)
fwd, x = [], 11
for _ in range(200):
    fwd.append(x)
    x = T.step(x)
bwd, x = [], 8
for _ in range(200):
    x = T_inv(x)
    bwd.append(x)
c = cores.core(2, "msb", 4, sorted(set(range(1, 301)) | set(fwd) | set(bwd)))
ok(c is not None and all(z in orb for z in c), "core on orbit")
print("base-2 msb k=4 core:", c)

# ------------------------------------------------------ 7. J_min, base 2 msb
import jmin                   # noqa: E402
from labels import orbit_lists  # noqa: E402
P, Q = orbit_lists(60)
row, J = [], 1
for k in range(1, 9):
    J = jmin.jmin(2, "msb", k, P, Q, J)
    row.append(J)
ok(row == [1, 3, 3, 6, 8, 12, 19, 21], f"jmin row {row}")
# and the value is sharp: J-1 is SAT
for k, J in enumerate(row, 1):
    if J > 1:
        ok(not jmin.unsat(2, "msb", k, P[:J - 1], Q[:J - 1]), "jmin sharp")

# ------------------------------------------------------ 8. wandering sets
import wander                 # noqa: E402
cyl = {j: wander.cylinders(j) for j in range(1, 7)}
for j in range(1, 7):
    for (u, r, v, s) in cyl[j][:50]:
        for h in range(5):
            y = u * h + r
            for _ in range(j):
                y = T.step(y)
            ok(y == v * h + s, "cylinder")
D1 = Auto(2, [[0, 1], [0, 2], [2, 2]], [0], "msb")                  # no '11', even
D2 = Auto(2, [[0, 1], [2, 1], [3, 1], [4, 1], [1, 1]], [0, 4], "msb")
D4 = Auto(2, [[0, 1], [2, 3], [4, 3], [3, 3], [0, 3]], [0], "msb")  # every 1 followed by >= 3 zeros
cyl = {j: wander.cylinders(j) for j in range(1, 6)}
for D, J, sharp in [(D1, 1, True), (D2, 3, True), (D4, 5, False)]:
    ok(D.mem(8), "8 in D")
    ok(wander.wander_violation(D, J, cyl) is None, f"D wandering up to {J}")
    if sharp:
        ok(wander.wander_violation(D, J + 1, cyl) is not None, "sharpness")
# D4 is not wandering forever: 32 and 8 = T^12(32) are both in D4 (and 32 = T^-12(8))
y = 32
for _ in range(12):
    y = T.step(y)
ok(D4.mem(32) and y == 8 and D4.mem(8), "D4 fails at j = 12")
ok(all(not (D4.mem(x) and D4.mem(T.step(x))) for x in range(1, 20000)), "D4 j=1 brute")
# REFEREE1 repair: D4 wanders exactly for j <= 11 and fails at j = 12 (independent exact check)
import subprocess             # noqa: E402
_r = subprocess.run([sys.executable, os.path.join(HERE, "check_d4_wander.py")], capture_output=True, text=True)
ok(_r.returncode == 0 and "FAILURES: 0" in _r.stdout, "check_d4_wander.py: D4 wanders for j <= 11, not j = 12")

# ------------------------------------------- 9. N_min certificates (nmin.py)
import nmin as NM             # noqa: E402


def closed_upto(S, mp, N):
    return all(not (S.mem(x) and not S.mem(mp.step(x))) for x in range(1, N + 1))


def model_upto(mp, base, form, k, N):
    B = Builder(k, base, form, 1, True)
    B.add([B.A(mp.step(mp.seed))])
    B.add([-B.A(mp.seed)])
    for x in range(1, N + 1):
        B.add([-B.A(x), B.A(mp.step(x))])
    r = B.solver.solve()
    S = B.model_auto() if r else None
    B.solver.delete()
    return S


REC = {(2, "msb"): [0, 3, 15, 27, 27, 30, 40, 45, 55, 57, 75, 129],
       (3, "lsb"): [0, 5, 12, 29, 39, 45, 51, 60, 90, 99]}
for (base, form), row in REC.items():
    for k, want in enumerate(row, 1):
        got, _ = NM.nmin(T, base, form, k, 10 ** 5)
        ok(got == want, f"nmin {base} {form} k={k}: {got} != {want}")
        if want > 0:
            S = model_upto(T, base, form, k, want - 1)       # sharp: N_min - 1 is satisfiable
            ok(S is not None and S.k == k and S.mem(11) and not S.mem(8) and closed_upto(S, T, want - 1),
               "nmin sharpness witness")
            ok(not closed_upto(S, T, want) or S.mem(8) or not S.mem(11), "witness must fail at N_min")
# control: seed 44 on the 12-cycle saturates at max(cycle) = 111
for k in range(3, 15):
    got, _ = NM.nmin(T44, 2, "msb", k, 10 ** 4)
    ok(got is not None and got <= 111, "T44 nmin <= 111")
ok(NM.nmin(T44, 2, "msb", 14, 10 ** 4)[0] == 111, "T44 saturates at 111")
# Lemma N, direction (b): L_N = (forward orbit of 8 within [1,N]) u (N, oo) is closed on [1,N]
for N in (129, 273, 1000):
    fw, x = set(), 8
    for _ in range(5000):
        x = T.step(x)
        if x <= N:
            fw.add(x)
    ok(8 not in fw, "no return within 5000 steps")
    mem = lambda n: n > N or n in fw
    ok(mem(11) and not mem(8) and all(not mem(x) or mem(T.step(x)) for x in range(1, N + 1)), "L_N")
# REFEREE1 repair: the state bounds of Lemma N(b) in MSB, LSB and mixed form
_r = subprocess.run([sys.executable, os.path.join(HERE, "check_lemmaN_bounds.py")], capture_output=True, text=True)
ok(_r.returncode == 0 and "FAILURES: 0" in _r.stdout, "check_lemmaN_bounds.py")

# --------------------------- 10. unions of known cycles are forward invariant (sanity)
import itertools as _it       # noqa: E402


def finite_msb(F, base=2, complement=False):
    """MSB DFA (padding convention) for a finite set F, or for its complement."""
    words = {()}
    for n in F:
        d = tuple(reversed(digits_lsb(n, base)))
        for i in range(1, len(d) + 1):
            words.add(d[:i])
    idx = {w: i for i, w in enumerate(sorted(words, key=lambda w: (len(w), w)))}
    sink = len(idx)
    delta = []
    for w in sorted(idx, key=idx.get):
        row = []
        for e in range(base):
            if w == () and e == 0:
                row.append(idx[()])
            else:
                row.append(idx.get(w + (e,), sink))
        delta.append(row)
    delta.append([sink] * base)
    vals = {idx[w]: int("".join(map(str, w)) or "0", base) for w in idx}
    acc = [i for i, v in vals.items() if v in F and i != idx[()]]
    if complement:
        acc = [i for i in range(sink + 1) if i not in acc and i != idx[()]]
    return Auto(base, delta, acc, "msb")


from exact import digits_lsb  # noqa: E402
cycles = [[1], [2, 3], [4, 5, 7, 9, 6], [44, 59, 79, 105, 70, 93, 62, 83, 111, 74, 99, 66]]
for r in range(1, 5):
    for comb in _it.combinations(cycles, r):
        F = set(x for c in comb for x in c)
        for base in (2, 3):
            for comp in (False, True):
                S = finite_msb(F, base, comp)
                ok(all(S.mem(n) == ((n in F) != comp) for n in range(1, 500)), "finite DFA")
                ok(violation(S, T) is None, "union of cycles (or complement) must be closed")

# and a set that is NOT closed: the 5-cycle minus one point
S = finite_msb({4, 5, 7, 9}, 2)
ok(violation(S, T) is not None, "broken cycle must be detected")
print("all", ok_count, "checks passed")
sys.exit(0)
