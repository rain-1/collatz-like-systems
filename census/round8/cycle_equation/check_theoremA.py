"""Exact check for Theorem A (all cycles with at most 95 runs).  Exits 0 on success, 1 on failure.

1. Lemma N (normal form) and Lemma G (growth bounds) on all run starts 2 <= x < 3*10^5.
2. Convergents of log_2 3: recomputed at two precisions, p/q sign checked by exact integer
   comparison 3^q vs 2^p for q <= 10^5.
3. Matveev cutoff Lmax(r) and the bound N0(r) for r <= 95; NMAX of the tables used = max N0.
4. The enumeration output runs/r95/out_*.txt: the chunks cover [2, NMAX] without gaps, no
   overflow, and the cycles found are exactly those with minima 2, 4, 44.
5. Mutation tests: the checks above must fail on deliberately wrong inputs.
"""
import glob, re, sys
from decimal import Decimal, getcontext
import cf
from bounds import N0, lb_runs, lmax_matveev, gamma

fail = []


def T(n):
    q, r = divmod(n, 3)
    return 2 * q if r == 0 else (4 * q + 1 if r == 1 else 4 * q + 3)


def run(x):
    c = {0: 0, 1: 1, 2: -1}[x % 3]
    y, k = x - c, 0
    while y % 3 == 0:
        y //= 3; k += 1
    return c, k, y


# 1. normal form and one-run growth bounds
TH = float(cf.THETA)
for x in range(2, 300000):
    c, k, m = run(x)
    a = 1 if c == 0 else 2
    z = x
    for _ in range(k):
        z = T(z)
    if z != c + 2 ** (a * k) * m or run(z)[0] == c:
        fail.append("normal form %d" % x); break
    if 3 ** k > x + 1:
        fail.append("k bound %d" % x); break
    K = 0
    while 3 ** (K + 1) <= x + 1:
        K += 1
    if (z + 1) * 3 ** K > 4 ** K * (x + 1):  # end+1 <= (4/3)^K (x+1)
        fail.append("forward growth %d" % x); break
    # backward: start + 1 <= (3/2)^{floor log2 end} (end + 1)
    K2 = z.bit_length() - 1
    if (x + 1) * 2 ** K2 > 3 ** K2 * (z + 1):
        fail.append("backward growth %d" % x); break

# 2. convergents
conv = cf.convergents(10 ** 60)
getcontext().prec = 200
th2 = Decimal(3).ln() / Decimal(2).ln()
for p, q, lo, hi in conv[:40]:
    d = abs(q * th2 - p)          # 200-digit recomputation; must agree to 1e-170
    if not (abs(d - lo) < Decimal(10) ** -170 and abs(d - hi) < Decimal(10) ** -170):
        fail.append("convergent precision q=%d" % q)
for i, (p, q, lo, hi) in enumerate(conv):
    if q > 10 ** 5:
        break
    s = 1 if 3 ** q > 2 ** p else -1          # sign of q*theta - p
    if s != (1 if (i % 2 == 0) else -1):      # convergents alternate, starting below
        fail.append("convergent sign q=%d" % q)
for i in range(1, len(conv) - 1):
    if not conv[i + 1][3] < conv[i][2]:
        fail.append("distances not decreasing at %d" % i)

# 3. bounds
nmax = 0
for r in range(2, 96):
    n0, q, lm = N0(r, conv)
    nmax = max(nmax, n0)
    if lm >= conv[-1][1]:
        fail.append("not enough convergents r=%d" % r)
hdr = open("tables_95.h").read()
NMAX = int(re.search(r"#define NMAX (\d+)ULL", hdr).group(1))
if NMAX != nmax:
    fail.append("NMAX mismatch %d %d" % (NMAX, nmax))


# 4. enumeration output
def check_runs(path_glob, NMAX, expect=(2, 4, 44)):
    errs = []
    ranges, cycles, over = [], [], 0
    files = glob.glob(path_glob)
    for f in files:
        txt = open(f).read()
        m = re.search(r"RANGE (\d+) (\d+) .*overflow=(\d+) cycles=(\d+)", txt)
        if not m:
            errs.append("incomplete " + f); continue
        ranges.append((int(m.group(1)), int(m.group(2))))
        over += int(m.group(3))
        cycles += [int(v) for v in re.findall(r"CYCLE min=(\d+)", txt)]
    ranges.sort()
    pos = 2
    for lo, hi in ranges:
        if lo != pos:
            errs.append("gap at %d" % pos)
        pos = hi
    if pos != NMAX + 1:
        errs.append("coverage ends at %d, need %d" % (pos, NMAX + 1))
    if over:
        errs.append("overflows %d" % over)
    if sorted(cycles) != sorted(expect):
        errs.append("cycles %s" % sorted(cycles))
    return errs


errs = check_runs("runs/r95/out_*.txt", NMAX)
fail += errs

# 5. mutations: wrong expectation, wrong coverage, wrong convergent sign must be detected
if not check_runs("runs/r95/out_*.txt", NMAX, expect=(2, 4)):
    fail.append("mutation (missing cycle) not detected")
if not check_runs("runs/r95/out_*.txt", NMAX + 10):
    fail.append("mutation (coverage) not detected")
p, q = conv[8][0], conv[8][1]
if (3 ** q > 2 ** (p + 1)) == (3 ** q > 2 ** p):
    fail.append("mutation (sign) not detected")

print("NMAX =", NMAX, " Lmax(95) = %.3e" % lmax_matveev(95), " Gamma_95 = %.3e" % gamma(95))
print("FAIL" if fail else "OK", fail[:10])
sys.exit(1 if fail else 0)
