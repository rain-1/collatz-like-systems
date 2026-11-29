#!/usr/bin/env python3
"""verify_r112.py: check the finished r <= 112 enumeration and state what it proves.

usage: python3 verify_r112.py            full check; exit 0 only if the whole range is covered
       python3 verify_r112.py --partial  check the finished chunks only and report progress
       python3 verify_r112.py --selftest mutation tests (must all be detected), then exit

Checks
 1. NMAX in tables_112.h equals max_{r<=112} N0(r) from bounds.py (the tables themselves are
    checked by check_bounds.py, which this script runs too unless --partial).
 2. chunks.txt partitions [2, NMAX+1) into contiguous half-open intervals.
 3. For each chunk the last DONE line of progress.txt is used. out/out_ID.txt must exist, have that
    SHA-256, contain "RANGE LO HI" with the chunk's LO and HI, a HIST line with 113 entries, and
    drop+full+prune+overflow+cycles = #{n in [LO,HI) : 3 does not divide n} = sum(HIST).
 4. Coverage is recomputed from the RANGE lines alone: sorted, they must start at 2, end at NMAX+1,
    with no gap and no overlap.
 5. Every OVERFLOW n (none is expected) is re-run in exact Python integers without pruning
    (stop rules: drop below n, return to n, 112 runs).
 6. The cycles found are listed (CYCLE lines); each is re-derived in exact arithmetic (it must be
    a cycle of T with that minimum, run count and period).
 7. Old range: for every chunk that is a union of round8 r95 chunks, the cycles must agree and the
    counts must satisfy drop112 >= drop95 and prune112 <= prune95 + full95 (r <= 112 prunes less).
"""
import glob, hashlib, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OLD = os.path.join(HERE, "..", "..", "round8", "cycle_equation", "runs", "r95")
R0 = 112


def T(n):
    q, r = divmod(n, 3)
    return 2 * q if r == 0 else (4 * q + 1 if r == 1 else 4 * q + 3)


def count_cand(lo, hi):          # #{n in [lo, hi): n % 3 != 0}
    g = lambda x: x - (x + 2) // 3   # #{0 <= n < x : n % 3 != 0} (there are ceil(x/3) multiples of 3)
    return g(hi) - g(lo)


def runs_exact(n):
    """Follow n run by run in exact integers, no pruning. Returns ('drop'|'cycle'|'full', runs, steps)."""
    x, steps = n, 0
    for t in range(1, R0 + 1):
        c = {0: 0, 1: 1, 2: -1}[x % 3]
        y, k = x - c, 0
        while y % 3 == 0:
            y //= 3; k += 1
        x = c + (y << (k if c == 0 else 2 * k))
        steps += k
        if x < n:
            return "drop", t, steps
        if x == n:
            return "cycle", t, steps
    return "full", R0, steps


def cycle_check(n, runs, period):
    """n is the minimum of a cycle of T with the given number of runs and period (exact)."""
    orb, x = [n], T(n)
    while x != n and len(orb) <= period:
        orb.append(x); x = T(x)
    if x != n or len(orb) != period or min(orb) != n:
        return False
    # inside a run every point is congruent to its centre mod 3 (Lemma N), so runs = class changes
    cls = [0 if v % 3 == 0 else (1 if v % 3 == 1 else 2) for v in orb]
    r = sum(1 for i in range(period) if cls[i] != cls[i - 1]) if len(set(cls)) > 1 else 1
    return r == runs


def parse_out(path):
    txt = open(path).read()
    m = re.search(r"^RANGE (\d+) (\d+) drop=(\d+) full=(\d+) prune=(\d+) overflow=(\d+) cycles=(\d+)$", txt, re.M)
    h = re.search(r"^HIST((?: \d+)*)$", txt, re.M)
    if not m or not h:
        return None
    v = list(map(int, m.groups()))
    return dict(lo=v[0], hi=v[1], drop=v[2], full=v[3], prune=v[4], over=v[5], ncyc=v[6],
                hist=list(map(int, h.group(1).split())),
                cycles=[tuple(map(int, c)) for c in re.findall(r"^CYCLE min=(\d+) runs=(\d+) period=(\d+)$", txt, re.M)],
                overflow=[int(x) for x in re.findall(r"^OVERFLOW (\d+)$", txt, re.M)])


def load(chunks_path, prog_path, outdir):
    chunks = [tuple(l.split()) for l in open(chunks_path) if l.strip()]
    chunks = [(i, int(a), int(b)) for i, a, b in chunks]
    rec = {}
    if os.path.exists(prog_path):
        for l in open(prog_path):
            f = l.split()
            if f and f[0] == "DONE":
                rec[f[1]] = (int(f[2]), int(f[3]), f[4], l.strip())   # last line wins (a re-run supersedes)
    res = {}
    for i, lo, hi in chunks:
        if i not in rec:
            continue
        p = os.path.join(outdir, "out_%s.txt" % i)
        res[i] = (rec[i], p)
    return chunks, res


def check_all(NMAX, chunks, res, partial, errs, info):
    # 2. partition
    pos = 2
    for i, lo, hi in chunks:
        if lo != pos or hi <= lo:
            errs.append("chunks.txt: chunk %s starts at %d, expected %d" % (i, lo, pos))
        pos = hi
    if pos != NMAX + 1:
        errs.append("chunks.txt ends at %d, need NMAX+1 = %d" % (pos, NMAX + 1))
    # 3. each finished chunk
    outs = []
    for i, lo, hi in chunks:
        if i not in res:
            if not partial:
                errs.append("chunk %s [%d, %d) not finished" % (i, lo, hi))
            continue
        (rlo, rhi, sha, line), p = res[i]
        if (rlo, rhi) != (lo, hi):
            errs.append("chunk %s: progress record is for [%d, %d)" % (i, rlo, rhi)); continue
        if not os.path.exists(p):
            errs.append("chunk %s: %s missing" % (i, p)); continue
        if hashlib.sha256(open(p, "rb").read()).hexdigest() != sha:
            errs.append("chunk %s: checksum mismatch" % i); continue
        o = parse_out(p)
        if o is None:
            errs.append("chunk %s: incomplete output" % i); continue
        if (o["lo"], o["hi"]) != (lo, hi):
            errs.append("chunk %s: RANGE %d %d differs from chunk [%d, %d)" % (i, o["lo"], o["hi"], lo, hi)); continue
        nc = count_cand(lo, hi)
        if o["drop"] + o["full"] + o["prune"] + o["over"] + o["ncyc"] != nc:
            errs.append("chunk %s: counts do not add up to %d candidates" % (i, nc))
        if len(o["hist"]) != R0 + 1 or sum(o["hist"]) != nc:
            errs.append("chunk %s: HIST wrong (len %d, sum %d, need %d)" % (i, len(o["hist"]), sum(o["hist"]), nc))
        if len(o["cycles"]) != o["ncyc"] or len(o["overflow"]) != o["over"]:
            errs.append("chunk %s: CYCLE/OVERFLOW lines disagree with counts" % i)
        if "secs=" in line:
            o["secs"] = float(line.split("secs=")[1].split()[0])
        o["id"] = i
        outs.append(o)
    # 4. coverage from the RANGE lines alone
    rng = sorted((o["lo"], o["hi"]) for o in outs)
    pos = 2
    for lo, hi in rng:
        if lo < pos:
            errs.append("overlap at %d" % lo)
        elif lo > pos and not partial:
            errs.append("gap [%d, %d)" % (pos, lo))
        pos = max(pos, hi)
    if not partial and pos != NMAX + 1:
        errs.append("coverage ends at %d, need %d" % (pos, NMAX + 1))
    covered = sum(hi - lo for lo, hi in rng)
    # 5. overflows
    over = [n for o in outs for n in o["overflow"]]
    extra = []
    for n in over:
        st, t, s = runs_exact(n)
        if st == "cycle":
            extra.append((n, t, s))
    # 6. cycles
    cyc = sorted(set(c for o in outs for c in o["cycles"]) | set(extra))
    for n, r, L in cyc:
        if not cycle_check(n, r, L) or runs_exact(n) != ("cycle", r, L):
            errs.append("reported cycle min=%d runs=%d period=%d does not check" % (n, r, L))
    info.update(outs=outs, covered=covered, over=over, cycles=cyc)
    return outs


def old_compare(outs, errs):
    """7. compare with round8 r95 where a new chunk is a union of r95 chunks."""
    old = {}
    for f in glob.glob(os.path.join(OLD, "out_*.txt")):
        o = parse_out(f)
        if o:
            old[o["lo"]] = o
    if not old:
        return 0
    starts = sorted(old)
    n = 0
    for o in outs:
        lo, parts = o["lo"], []
        while lo in old and lo < o["hi"]:
            parts.append(old[lo]); lo = old[lo]["hi"]
        if lo != o["hi"] or not parts:
            continue
        n += 1
        d95 = sum(p["drop"] for p in parts); f95 = sum(p["full"] for p in parts)
        p95 = sum(p["prune"] for p in parts)
        c95 = sorted(c for p in parts for c in p["cycles"])
        if sorted(o["cycles"]) != c95:
            errs.append("chunk %s: cycles differ from r95" % o["id"])
        if not (o["drop"] >= d95 and o["prune"] <= p95 + f95):
            errs.append("chunk %s: counts inconsistent with r95" % o["id"])
    return n


def main():
    args = sys.argv[1:]
    partial = "--partial" in args
    hdr = open(os.path.join(HERE, "tables_112.h")).read()
    NMAX = int(re.search(r"#define NMAX (\d+)ULL", hdr).group(1))
    errs, info = [], {}
    # 1. NMAX re-derived
    sys.path.insert(0, HERE)
    import cf, bounds
    conv = cf.convergents(10 ** 60)
    nmax = max(bounds.N0(r, conv)[0] for r in range(2, R0 + 1))
    if nmax != NMAX:
        errs.append("NMAX %d != max N0 %d" % (NMAX, nmax))
    if "--selftest" in args:
        return selftest(NMAX)
    if not partial:
        rc = subprocess.run([sys.executable, os.path.join(HERE, "check_bounds.py")], cwd=HERE,
                            capture_output=True, text=True)
        if rc.returncode != 0:
            errs.append("check_bounds.py failed:\n" + rc.stdout[-2000:])
    chunks, res = load(os.path.join(HERE, "chunks.txt"), os.path.join(HERE, "progress.txt"),
                       os.path.join(HERE, "out"))
    outs = check_all(NMAX, chunks, res, partial, errs, info)
    ncmp = old_compare(outs, errs)
    tot = count_cand(2, NMAX + 1)
    done_c = sum(count_cand(o["lo"], o["hi"]) for o in outs)
    print("NMAX = %d; chunks finished: %d / %d; candidates covered: %d / %d (%.2f%%)"
          % (NMAX, len(outs), len(chunks), done_c, tot, 100.0 * done_c / tot))
    secs = [(o["hi"] - o["lo"], o["secs"]) for o in outs if "secs" in o]
    if secs:
        print("measured: %.1f CPU-h for the finished chunks, longest chunk %.0f s"
              % (sum(s for w, s in secs) / 3600, max(s for w, s in secs)))
    print("overflows: %d; chunks compared with round8 r95: %d" % (len(info["over"]), ncmp))
    print("cycles found (min, runs, period):", info["cycles"])
    if errs:
        print("ERRORS (%d):" % len(errs))
        for e in errs[:30]:
            print("  " + e)
        sys.exit(1)
    if partial:
        print("partial check OK (finished chunks are consistent); the theorem needs the full check")
        sys.exit(0)
    mins = [c[0] for c in info["cycles"]]
    print()
    print("THEOREM (r <= 112). Let T(3q) = 2q, T(3q+1) = 4q+1, T(3q+2) = 4q+3. Every cycle of T in the")
    print("positive integers other than the fixed point 1 that has at most 112 runs is one of the cycles")
    print("with minimum %s (runs, periods: %s)." % (", ".join(map(str, mins)),
          ", ".join("%d/%d" % (c[1], c[2]) for c in info["cycles"])))
    if mins == [2, 4, 44]:
        print("These are (2 3), (4 5 7 9 6) and the 12-cycle through 44. Hence a cycle through 8, if it")
        print("exists, has at least 113 runs (iteration-free; Theorem C of round8 already gives far more).")
    else:
        print("NEW CYCLES beyond (2 3), (4 ...), 44: check them independently before announcing anything.")
    print("Proof: Lemmas M, Lambda, G and Matveev's theorem (round8/cycle_equation, Theorem A1) bound the")
    print("minimum of an r-run cycle, r <= 112, by NMAX = %d; every candidate minimum n <= NMAX with" % NMAX)
    print("3 not dividing n was followed by enum112 (exact 128-bit heights) until it dropped below n,")
    print("returned to n, completed 112 runs, or fell short of the least admissible period.")
    sys.exit(0)


def selftest(NMAX):
    """Mutations of a synthetic, fully consistent job must be detected."""
    import tempfile, shutil
    ok = True
    d = tempfile.mkdtemp()
    try:
        N = 3000
        bnds = [2, 1000, 2000, N + 1]
        chunks = [("%03d" % i, a, b) for i, (a, b) in enumerate(zip(bnds, bnds[1:]))]

        def write_job(chunks, mutate=None):
            os.makedirs(os.path.join(d, "out"), exist_ok=True)
            prog = []
            for i, lo, hi in chunks:
                hist = [0] * (R0 + 1); cnt = dict(drop=0, full=0, cycle=0); cyc = []
                for n in range(lo, hi):
                    if n % 3 == 0:
                        continue
                    st, t, s = runs_exact(n)
                    hist[t] += 1; cnt[st] += 1
                    if st == "cycle":
                        cyc.append("CYCLE min=%d runs=%d period=%d" % (n, t, s))
                if mutate == "drop_cycle" and cyc:
                    cyc = []
                txt = "".join(c + "\n" for c in cyc)
                txt += "RANGE %d %d drop=%d full=%d prune=0 overflow=0 cycles=%d\n" % (lo, hi, cnt["drop"], cnt["full"], len(cyc))
                txt += "HIST " + " ".join(map(str, hist)) + "\n"
                p = os.path.join(d, "out", "out_%s.txt" % i)
                open(p, "w").write(txt)
                prog.append("DONE %s %d %d %s x secs=1\n" % (i, lo, hi, hashlib.sha256(txt.encode()).hexdigest()))
            open(os.path.join(d, "chunks.txt"), "w").write("".join("%s %d %d\n" % c for c in chunks))
            open(os.path.join(d, "progress.txt"), "w").write("".join(prog))

        def run(Nmax, chunks_override=None, partial=False):
            errs, info = [], {}
            ch, res = load(os.path.join(d, "chunks.txt"), os.path.join(d, "progress.txt"), os.path.join(d, "out"))
            check_all(Nmax, chunks_override or ch, res, partial, errs, info)
            return errs, info

        write_job(chunks)
        errs, info = run(N)
        good = not errs and [c[0] for c in info["cycles"]] == [2, 4, 44]
        print("selftest baseline consistent:", good, errs[:3]); ok &= good
        tests = {}
        tests["larger NMAX (uncovered tail)"] = run(N + 10)[0]
        lines = open(os.path.join(d, "progress.txt")).readlines()
        open(os.path.join(d, "progress.txt"), "w").write("".join(lines[:1] + lines[2:]))
        tests["missing chunk record"] = run(N)[0]
        write_job(chunks)
        with open(os.path.join(d, "out", "out_001.txt"), "a") as f:
            f.write("CYCLE min=1001 runs=3 period=7\n")
        tests["tampered output (checksum)"] = run(N)[0]
        write_job([("000", 2, 1000), ("001", 1000, 2000), ("002", 1990, N + 1)])
        tests["overlapping chunks"] = run(N)[0]
        write_job([("000", 2, 1000), ("001", 1001, 2000), ("002", 2000, N + 1)])
        tests["gap between chunks"] = run(N)[0]
        write_job(chunks, mutate="drop_cycle")
        tests["cycle line removed (counts)"] = run(N)[0]
        for k, e in tests.items():
            print("selftest %-30s detected: %s" % (k, bool(e)))
            ok &= bool(e)
    finally:
        shutil.rmtree(d)
    print("SELFTEST", "OK" if ok else "FAIL")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
