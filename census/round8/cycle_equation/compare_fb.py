"""Theorem C comparison: is x_F = T^F(8) equal to some y_j = T^{-j}(8), 1 <= j <= B ?

Reads the backward log (checkpoints every 10^6 steps with min/max bit length at block ends since the
previous checkpoint). An interval can contain x_F only if its bit-length range, widened by 40 on each
side (block interior) comes within 100 bits of bits(x_F); fastorbit's comparison mode itself replays
single steps once within 100 bits.  Those intervals are replayed from the saved state with the
target, and each iterate is compared exactly.  Prints TARGETHIT lines if any (there should be none).
usage: compare_fb.py BWDLOG XF.raw STATEDIR
"""
import sys, subprocess, re
log, xf, sdir = sys.argv[1:4]
b = open(xf, "rb").read()
bF = int.from_bytes(b[4:4 + int.from_bytes(b[:4], "big")], "big").bit_length()
cks = [(0, 4, 4, 4)]  # (step, bits at ck, minbits, maxbits) ; y_0 = 8
for line in open(log):
    m = re.match(r"CK (\d+) (\d+) \S+ (\d+) (\d+)", line)
    if m:
        cks.append(tuple(map(int, m.groups())))
end = int(re.search(r"END bwd (\d+)", open(log).read()).group(1))
todo = []
for i in range(1, len(cks)):
    s0, b0 = cks[i - 1][0], cks[i - 1][1]
    s1, b1, mn, mx = cks[i]
    lo, hi = min(mn, b0) - 40, max(mx, b0) + 40
    if lo <= bF + 100 and hi >= bF - 100:
        todo.append((s0, s1))
last = cks[-1][0]
if last < end:  # tail after the last checkpoint: bit range unknown -> always replay
    todo.append((last, end))
print("bits(x_F) =", bF, "; intervals to replay:", todo)
hits = 0
compared = 0
for s0, s1 in todo:
    env = {}
    if s0 > 0:
        env = {"START": "%s/bwd_%d.raw" % (sdir, s0), "STARTSTEP": str(s0)}
    import os
    e = dict(os.environ); e.update(env)
    out = subprocess.run(["./fastorbit3", "bwd", str(s1 - s0), "/dev/null", "100000000", xf],
                         capture_output=True, text=True, env=e).stdout
    hits += out.count("TARGETHIT")
    m = re.search(r"compared=(\d+)", out)
    compared += int(m.group(1))
    print(s0, s1, out.strip().splitlines()[-1])
print("iterates compared exactly:", compared, " hits:", hits)
sys.exit(1 if hits else 0)
