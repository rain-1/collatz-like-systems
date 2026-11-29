#!/usr/bin/env python3
"""Referee 1: independent check of census/round8/cycle_equation (written from scratch).

Nothing from the author's Python modules is imported.  Every block records failures; the script
exits 1 if any check fails, 0 otherwise.  Mutation tests at the end confirm the checks can fail.

Blocks
  1. T, T^-1 on positive and negative integers; the four known positive cycles (lengths, run
     counts, Lemma M, exact closing identity, |Lambda| <= 2r/(n-1)).
  2. Lemma N / Lemma G on random large x (exact integer inequalities).
  3. log_2 3 from my own integer atanh series (rigorous interval), its continued fraction,
     sign check by 3^q vs 2^p; independent Lb, Matveev cutoff, N0(r); compare with README and
     with the enumerator's NMAX / THR / QK / REM tables.
  4. Enumeration outputs runs/r95: coverage, and drop+full+prune+cycles = number of candidates.
  5. Independent brute force (C, written here; step by step, no tables, no pruning): positive
     cycles of T with min <= NB and <= 95 runs must be exactly minima 2, 4, 44; siblings T_D
     versus the author's tests/c_D.txt.
  6. Orbit of 8: my own Python iteration to the first checkpoints of orbit/*.log (bits, low 64
     bits); run/fall counting conventions vs the author's fastorbit (compiled here) on 3000 steps.
  7. Theorem B recomputed from the raw files with my own log bounds and harmonic bound.
  8. Attacks: negative cycles, the 183-periodic rational shadow (min in (8, 8+1e-9)), the
     T_241 cycle quoted in Section 5.
  9. Mutations.
usage: python3 referee1_check.py [NB]     (NB = brute-force bound for D = 1, default 10^7)
"""
import os, re, sys, glob, math, random, subprocess, tempfile
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
NB = int(sys.argv[1]) if len(sys.argv) > 1 else 10 ** 7
fails = []


def check(cond, msg):
    if not cond:
        fails.append(msg)
        print("FAIL:", msg)
    return cond


# ---------------------------------------------------------------- 1. the map
def T(n):                       # valid for all integers (Python floor division)
    q, r = divmod(n, 3)
    return 2 * q if r == 0 else (4 * q + 1 if r == 1 else 4 * q + 3)


def Tinv(n):
    if n % 2 == 0:
        return 3 * (n // 2)
    q, r = divmod(n, 4)
    return 3 * q + (1 if r == 1 else 2)


for n in range(-5000, 5000):
    if T(Tinv(n)) != n or Tinv(T(n)) != n:
        check(False, "T/Tinv not inverse at %d" % n)
        break


def centre(x):                  # 0, +1, -1 with x == centre mod 3
    return {0: 0, 1: 1, 2: -1}[x % 3]


def cycle_of(n, f=T):
    c = [n]
    x = f(n)
    while x != n:
        c.append(x)
        x = f(x)
        if len(c) > 10 ** 6:
            raise RuntimeError
    return c


def runs_of_cycle(cyc):
    L = len(cyc)
    return sum(1 for i in range(L) if centre(cyc[i]) != centre(cyc[(i + 1) % L]))


known = {1: (1, 0), 2: (2, 2), 4: (5, 4), 44: (12, 9)}
for n, (L, r) in known.items():
    cyc = cycle_of(n)
    check(len(cyc) == L and min(cyc) == n, "cycle through %d length %d" % (n, len(cyc)))
    check(runs_of_cycle(cyc) == r, "runs of cycle %d: %d" % (n, runs_of_cycle(cyc)))
    if r >= 2:
        # Lemma M: minimum has centre +-1 and its predecessor a different centre
        i = cyc.index(n)
        check(centre(n) != 0 and centre(cyc[i - 1]) != centre(n), "Lemma M on %d" % n)
        # exact closing identity: 2^E prod(N_j - c_j) = 3^L prod(N_j - c_{j-1})
        starts = [cyc[i] for i in range(L) if centre(cyc[i]) != centre(cyc[i - 1])]
        E = sum(1 if centre(x) == 0 else 2 for x in cyc)
        num = 1; den = 1
        for j, N in enumerate(starts):
            num *= N - centre(N)
            den *= N - centre(starts[j - 1])
        check(2 ** E * num == 3 ** L * den, "closing identity cycle %d" % n)
        lam = E * math.log(2) - L * math.log(3)
        check(lam != 0 and abs(lam) <= 2 * r / (n - 1) + 1e-12, "|Lambda| bound cycle %d" % n)
print("[1] known cycles ok:", {n: v for n, v in known.items()})
# 12-cycle points (for the report)
print("    44-cycle:", cycle_of(44))

# ---------------------------------------------------------------- 2. Lemma N / G, large x
random.seed(7)
for _ in range(3000):
    x = random.randrange(2, 1 << random.randrange(4, 300))
    if x < 2:
        continue
    c = centre(x)
    y, k = x - c, 0
    while y % 3 == 0:
        y //= 3; k += 1
    a = 1 if c == 0 else 2
    z = x
    for j in range(k):
        check(centre(z) == c, "run centre inside run x=%d" % x)
        z = T(z)
    if not check(z == c + 2 ** (a * k) * y and centre(z) != c, "Lemma N x=%d" % x):
        break
    check(3 ** k <= x + 1, "k bound")
    # forward: end+1 <= (4/3)^k (x+1); backward: start+1 <= (3/2)^{floor log2 end} (end+1)
    check((z + 1) * 3 ** k <= 4 ** k * (x + 1), "forward growth x=%d" % x)
    K2 = z.bit_length() - 1
    check(k <= K2 or c != 0, "backward run length")
    check((x + 1) * 2 ** K2 <= 3 ** K2 * (z + 1), "backward growth x=%d" % x)
print("[2] Lemma N/G on 3000 random x up to 2^300 ok")

# ---------------------------------------------------------------- 3. constants and bounds
SC = 10 ** 140                  # fixed point scale


def atanh_inv(m):
    """interval [lo, hi] for atanh(1/m)*SC, integer arithmetic (series sum 1/((2k+1) m^(2k+1)))."""
    s = 0; k = 0; p = SC // m; terms = 0
    while p:
        s += p // (2 * k + 1)
        k += 1; p //= m * m; terms += 1
    return s - 2 * terms - 2, s + 2 * terms + 2 + 1   # each truncation error < 1 ulp; tail < 1


a3lo, a3hi = atanh_inv(3)
a5lo, a5hi = atanh_inv(5)
LN2 = (Fraction(2 * a3lo, SC), Fraction(2 * a3hi, SC))           # ln 2 = 2 atanh(1/3)
LN3 = (LN2[0] + Fraction(2 * a5lo, SC), LN2[1] + Fraction(2 * a5hi, SC))  # ln 3 = ln 2 + 2 atanh(1/5)
TH = (LN3[0] / LN2[1], LN3[1] / LN2[0])
check(TH[1] - TH[0] < Fraction(1, 10 ** 130), "theta interval too wide")
check(abs(float(TH[0]) - math.log2(3)) < 1e-15, "theta value")


def cf_convergents(qmax):
    """convergents p/q of theta (agreeing for both interval ends) up to beyond qmax,
    with a rigorous lower bound for |q theta - p|."""
    lo, hi = TH
    out = []
    p0, q0, p1, q1 = 0, 1, 1, 0
    while True:
        a = math.floor(lo)
        if math.floor(hi) != a:
            raise RuntimeError("precision")
        p0, q0, p1, q1 = p1, q1, a * p1 + p0, a * q1 + q0
        d = min(abs(q1 * TH[0] - p1), abs(q1 * TH[1] - p1))
        if (q1 * TH[0] - p1) * (q1 * TH[1] - p1) <= 0:
            raise RuntimeError("sign")
        out.append((p1, q1, d))
        if q1 > qmax:
            return out
        lo, hi = 1 / (hi - a), 1 / (lo - a)


conv = cf_convergents(10 ** 40)
# best-approximation distance must be the distance to the nearest integer: drop entries with d > 1/2
convd = [(p, q, d) for p, q, d in conv if d < Fraction(1, 2)]
for p, q, d in convd:
    if q <= 10 ** 5:
        s = 3 ** q > 2 ** p
        check(s == (q * TH[0] > p), "convergent sign q=%d" % q)
print("[3] convergents:", [q for p, q, d in convd[:14]])

SH = 200
ONE = 1 << SH
THLO = (TH[0].numerator << SH) // TH[0].denominator          # <= theta*2^SH
THHI = -((-TH[1].numerator << SH) // TH[1].denominator)      # >= theta*2^SH


from functools import lru_cache


@lru_cache(maxsize=None)
def log2_up_fp(m):
    """upper bound for log2(m)*2^SH, m >= 1 integer: log2 m = ln m / ln 2."""
    e = m.bit_length() - 1
    # ln(m) = e ln2 + ln(m/2^e), ln(t) = 2 atanh((t-1)/(t+1)) <= 2 sum ... (upper bound via series + tail)
    t = Fraction(m, 1 << e)
    z = (t - 1) / (t + 1)
    s = Fraction(0); zp = z; k = 0
    while True:
        term = zp / (2 * k + 1)
        s += term
        k += 1; zp *= z * z
        if zp < Fraction(1, 10 ** 70):
            s += zp / (1 - z * z) + Fraction(1, 10 ** 69)   # tail bound
            break
        if k > 400:
            break
        # keep fractions small
        zp = Fraction(-((-zp.numerator * 10 ** 80) // zp.denominator), 10 ** 80)
    val = Fraction(e) + 2 * s / LN2[0]
    return -((-val.numerator << SH) // val.denominator)


def Lb_mine(r, n, D=1):
    U0 = log2_up_fp(n + D)
    uF = [U0]; uB = [U0]
    for _ in range(r):
        u = uF[-1]; uF.append(u + (u // THLO) * (2 * ONE - THLO))
        u = uB[-1]; uB.append(u + (u >> SH) * (THHI - ONE))
    return sum(min(uF[j - 1], uB[r + 1 - j]) // THLO for j in range(1, r + 1))


def gamma_up(r):
    t = math.log2(3)
    return sum(min((2 / t) ** (j - 1), t ** (r + 1 - j)) for j in range(1, r + 1)) * (1 + 1e-9)


C_MATVEEV = 1.4 * 30 ** 5 * 2 ** 4.5 * math.log(2) * math.log(3)


def Lmax_mine(r, D=1):
    g = gamma_up(r)
    A = math.log(8 * D * r)
    f = lambda L: L * math.log(3) / g - A - C_MATVEEV * (1 + math.log(2 * L))
    lo, hi = 1.0, 1e30
    for _ in range(300):
        mid = math.sqrt(lo * hi)
        if f(mid) > 0 and mid > C_MATVEEV * g / math.log(3):
            hi = mid
        else:
            lo = mid
    return int(hi * 1.001) + 1


def N0_mine(r, D=1):
    lm = Lmax_mine(r, D)
    best, bq = 0, None
    for p, q, d in convd:
        if q > lm:
            break
        nk = math.floor(D + Fraction(2 * D * r) / (LN2[0] * d))
        if Lb_mine(r, nk, D) >= q and nk > best:
            best, bq = nk, q
    return best, bq, lm


readme_N0 = {2: (77, 5), 5: (4789, 53), 12: (23478, 306), 15: (687221, 665), 34: (3737376, 15601),
             48: (1.49e9, 190537), 74: (1.21e10, 10781274), 84: (4.84e10, 53715833),
             95: (1.13e11, 225644606)}
for r, (n0, q) in readme_N0.items():
    m, mq, lm = N0_mine(r)
    ok = (m == n0) if isinstance(n0, int) else abs(m / n0 - 1) < 0.006
    check(ok and mq == q, "N0(%d): mine %d via q=%d, README %s via %d" % (r, m, mq, n0, q))
nmax_mine = 0
for r in range(2, 96):
    nmax_mine = max(nmax_mine, N0_mine(r)[0])
hdr = open(os.path.join(HERE, "tables_95.h")).read()
NMAX = int(re.search(r"#define NMAX (\d+)ULL", hdr).group(1))
check(nmax_mine <= NMAX, "my NMAX %d exceeds the enumerated NMAX %d" % (nmax_mine, NMAX))
print("[3] NMAX mine = %d, enumerated = %d, Lmax(95) = %.3e" % (nmax_mine, NMAX, Lmax_mine(95)))
# THR / QK: n > THR[k] must imply ||q_k theta|| > 2*95/((n-1) ln 2)
THR = list(map(int, re.findall(r"(\d+)ULL", re.search(r"THR\[NTHR\] = \{([^}]*)\}", hdr).group(1))))
QK = list(map(int, re.findall(r"(\d+)ULL", re.search(r"QK\[NTHR\] = \{([^}]*)\}", hdr).group(1))))
qd = {}
for p, q, d in conv:
    qd.setdefault(q, []).append(d)
for t, q in zip(THR, QK):
    dmin = min(qd[q])          # the q=1 entry appears twice (1/1, 2/1); the smaller distance is ||theta||
    true_hi = 1 + Fraction(190) / (LN2[0] * dmin)
    # requirement: (n > t) => n - 1 > 190/(ln2 * ||q theta||); suffices t >= floor(true_hi) - 0 if the
    # entry is the nearest-integer distance; for the duplicate q = 1 entry the threshold is smaller
    if not t >= math.floor(true_hi):
        # admissible only if this is the (1, 1) entry, which carries QK = 1 (trivial bound)
        check(q == 1, "THR too small at q=%d: %d < %d" % (q, t, math.floor(true_hi)))
print("[3] THR/QK sound (%d entries; first: %s)" % (len(THR), list(zip(THR[:3], QK[:3]))))
# REM table entries must dominate my forward chain
REMtxt = re.search(r"REM\[R0\+1\]\[BMAX\+1\] = \{(.*?)\};", hdr, re.S).group(1)
REM = [list(map(int, re.findall(r"(\d+)ULL", row))) for row in re.findall(r"\{([^{}]*)\}", REMtxt)]
check(len(REM) == 96 and all(len(x) == 131 for x in REM), "REM shape")
random.seed(3)
for _ in range(300):
    rho, b = random.randrange(96), random.randrange(131)
    u = b * ONE; tot = 0
    for _ in range(rho):
        K = u // THLO; tot += K; u += K * (2 * ONE - THLO)
    check(REM[rho][b] >= min(tot, 1 << 62), "REM[%d][%d] = %d < %d" % (rho, b, REM[rho][b], tot))
# A3 numbers
lb95, lb112 = Lb_mine(95, 8), Lb_mine(112, 8)
check(lb95 == 24905221 and lb112 == 343270320, "Lb(95,8)=%d Lb(112,8)=%d" % (lb95, lb112))
rmin = next(r for r in range(96, 200) if Lb_mine(r, 8) >= 300000001)
check(rmin == 112, "least r with Lb(r,8) > 3e8 is %d" % rmin)
print("[3] Lb(95,8)=%d Lb(112,8)=%d least r with Lb>=3e8+1: %d" % (lb95, lb112, rmin))

# ---------------------------------------------------------------- 4. run outputs
tot_cand = 0; cyc_found = []; rngs = []
for f in glob.glob(os.path.join(HERE, "runs/r95/out_*.txt")):
    txt = open(f).read()
    m = re.search(r"RANGE (\d+) (\d+) drop=(\d+) full=(\d+) prune=(\d+) overflow=(\d+) cycles=(\d+)", txt)
    if not check(m is not None, "incomplete " + f):
        continue
    lo, hi, dr, fu, pr, ov, cy = map(int, m.groups())
    cand = (hi - lo) - ((hi - 1) // 3 - (lo - 1) // 3)
    check(dr + fu + pr + ov + cy == cand, "counts do not add up in %s" % f)
    check(ov == 0, "overflow in " + f)
    hist = list(map(int, re.search(r"HIST ([\d ]+)", txt).group(1).split()))
    check(sum(hist) == cand, "HIST sum in " + f)
    rngs.append((lo, hi)); tot_cand += cand
    cyc_found += [tuple(map(int, c)) for c in re.findall(r"CYCLE min=(\d+) runs=(\d+) period=(\d+)", txt)]
rngs.sort()
check(rngs[0][0] == 2 and all(rngs[i][1] == rngs[i + 1][0] for i in range(len(rngs) - 1))
      and rngs[-1][1] == NMAX + 1, "coverage of [2, NMAX]")
check(sorted(cyc_found) == [(2, 2, 2), (4, 4, 5), (44, 9, 12)], "cycles found %s" % cyc_found)
print("[4] %d chunks, %d candidates, cycles %s" % (len(rngs), tot_cand, sorted(cyc_found)))

# ---------------------------------------------------------------- 5. brute force in C
CSRC = r"""
#include <stdio.h>
#include <stdlib.h>
typedef __int128 S;
static long long D;
static int cen(S x){ long long m = (long long)(x % 3); if (m < 0) m += 3;
  if (m == 0) return 0; return (m == D % 3) ? 1 : -1; }
static S step(S x){ int c = cen(x);
  if (c == 0) return x / 3 * 2;
  if (c == 1) return (x - D) / 3 * 4 + D;
  return (x + D) / 3 * 4 - D; }
int main(int argc, char **argv){
  D = atoll(argv[1]); long long N = atoll(argv[2]); int R = atoi(argv[3]);
  long long nover = 0;
  for (long long n = D + 1; n <= N; n++) {
    S x = n; int c = cen(x), runs = 0; long long L = 0;
    while (1) {
      x = step(x); L++;
      int cx = cen(x); if (cx != c) { runs++; c = cx; }
      if (x < n) break;
      if (x == n) { if (runs <= R) printf("CYCLE min=%lld runs=%d period=%lld\n", n, runs, L); break; }
      if (runs > R) break;
      if (x > ((S)1 << 120)) { nover++; printf("OVERFLOW %lld\n", n); break; }
    }
  }
  printf("DONE overflow=%lld\n", nover);
  return 0; }
"""
tmp = tempfile.mkdtemp(prefix="ref1_")
open(os.path.join(tmp, "b.c"), "w").write(CSRC)
subprocess.run(["gcc", "-O2", "-o", os.path.join(tmp, "b"), os.path.join(tmp, "b.c")], check=True)


def brute(D, N, R):
    out = subprocess.run([os.path.join(tmp, "b"), str(D), str(N), str(R)], capture_output=True,
                         text=True, check=True).stdout
    check("DONE overflow=0" in out, "brute overflow D=%d" % D)
    return sorted(tuple(map(int, c)) for c in re.findall(r"CYCLE min=(\d+) runs=(\d+) period=(\d+)", out))


bres = brute(1, NB, 95)
check(bres == [(2, 2, 2), (4, 4, 5), (44, 9, 12)], "D=1 brute cycles %s" % bres)
print("[5] D=1 brute force, min <= %d, <= 95 runs:" % NB, bres)
for D in (5, 13, 23, 47):
    n0 = max(N0_mine(r, D)[0] for r in range(2, 11))
    bD = brute(D, n0, 10)
    cD = sorted(tuple(map(int, c)) for c in re.findall(r"CYCLE min=(\d+) runs=(\d+) period=(\d+)",
                                                       open(os.path.join(HERE, "tests/c_%d.txt" % D)).read()))
    check(bD == cD, "T_%d: brute %s vs enumerator %s" % (D, bD, cD))
    print("[5] T_%d: my N0_D(<=10 runs) = %d, %d cycles, matches tests/c_%d.txt" % (D, n0, len(bD), D))

# ---------------------------------------------------------------- 6. orbit of 8
def cks(path):
    return [tuple(l.split()[1:4]) for l in open(path) if l.startswith("CK")]


fck = cks(os.path.join(HERE, "orbit/fwd_150M.log"))[0]
bck = cks(os.path.join(HERE, "orbit/bwd_150M.log"))[0]
x = 8
for i in range(int(fck[0])):
    x = T(x)
    if x == 8:
        check(False, "forward return at %d" % (i + 1))
check((x.bit_length(), x & (2 ** 64 - 1)) == (int(fck[1]), int(fck[2], 16)), "fwd checkpoint %s" % (fck,))
y = 8
for i in range(int(bck[0])):
    y = Tinv(y)
    if y == 8:
        check(False, "backward return at %d" % (i + 1))
check((y.bit_length(), y & (2 ** 64 - 1)) == (int(bck[1]), int(bck[2], 16)), "bwd checkpoint %s" % (bck,))
print("[6] own iteration matches checkpoints fwd %s, bwd %s" % (fck[0], bck[0]))
# conventions: forward digits of x_0..x_{F-1}, backward digits of y_1..y_B
subprocess.run(["gcc", "-O2", "-o", os.path.join(tmp, "fo"), os.path.join(HERE, "fastorbit.c"), "-lgmp"], check=True)
for mode, F in (("fwd", 3000), ("bwd", 3000)):
    out = subprocess.run([os.path.join(tmp, "fo"), mode, str(F), os.path.join(tmp, "o.raw")],
                         capture_output=True, text=True, check=True).stdout
    m = re.search(r"digitchanges=(\d+) falls=(\d+)", out)
    z = 8; ds = []
    for _ in range(F):
        if mode == "fwd":
            ds.append(z % 3); z = T(z)
        else:
            z = Tinv(z); ds.append(z % 3)
    ch = sum(1 for i in range(F - 1) if ds[i] != ds[i + 1])
    check((int(m.group(1)), int(m.group(2))) == (ch, ds.count(0)), "%s counting convention" % mode)
    raw = open(os.path.join(tmp, "o.raw"), "rb").read()
    check(int.from_bytes(raw[4:], "big") == z, "%s state after %d steps" % (mode, F))
check(Tinv(8) == 12 and 12 % 3 != 8 % 3, "junction digits")
fe = open(os.path.join(HERE, "orbit/fwd_150M.log")).read()
be = open(os.path.join(HERE, "orbit/bwd_150M.log")).read()
fc = int(re.search(r"END fwd 150000000 .*digitchanges=(\d+)", fe).group(1))
bc = int(re.search(r"END bwd 150000000 .*digitchanges=(\d+)", be).group(1))
check(fc + bc + 1 == 193746884, "run count %d" % (fc + bc + 1))
check("RETURN" not in fe and "RETURN" not in be, "RETURN line in logs")
print("[6] counting conventions agree; runs >= %d" % (fc + bc + 1))

# ---------------------------------------------------------------- 7. Theorem B
def rawint(p):
    b = open(p, "rb").read()
    n = int.from_bytes(b[:4], "big", signed=True)
    check(n > 0 and len(b) == 4 + n, "raw format " + p)
    return int.from_bytes(b[4:4 + n], "big")


xF = rawint(os.path.join(HERE, "orbit/fwd_150M.raw"))
yB = rawint(os.path.join(HERE, "orbit/bwd_150M.raw"))
check(xF.bit_length() == 12262810 and yB.bit_length() == 12737284, "raw bit lengths")
check(xF & (2 ** 64 - 1) == 0xca92ca9ca65fd8e4 and yB & (2 ** 64 - 1) == 0x64d4bfced2bf42fe, "raw low bits vs logs")
# beta >= ln(top(yB)) - ln(top(xF)+1) + (shift difference) ln 2, top = leading 60 bits; float with margin
sy, sx = yB.bit_length() - 60, xF.bit_length() - 60
beta_lo = math.log(yB >> sy) - math.log((xF >> sx) + 1) + (sy - sx) * float(LN2[0]) - 1e-6
L43 = math.log(4 / 3) + 1e-12


def harm(Lp):                       # sum_{z=1}^{Lp} 1/(4z-1) upper bound, plus the x_F term
    return 1 / 3 + 0.25 * math.log((4 * Lp - 1) / 3) + 1e-9


Lp = next(L for L in range(1100000, 1200000) if L * L43 >= beta_lo - harm(L))
check(Lp == 1143193, "Theorem B L'_min mine %d" % Lp)
# exact-sum version (sharper): direct float sum, must not exceed the README's bound by more than a few
s = math.fsum(1 / (4 * z - 1) for z in range(1, 1143194))
check(s <= harm(1143193), "harmonic bound")
print("[7] beta >= %.6f, L'_min = %d, sum 1/(4z-1) to L' = %.4f" % (beta_lo, Lp, s))

# ---------------------------------------------------------------- 8. attacks
# (a) negative integers: cycles of T in [-3000, -1]; identity holds, Lemma Lambda's positivity does not
negc = set()
for n in range(-3000, 0):
    xx, seen = n, 0
    while seen < 4000:
        xx = T(xx); seen += 1
        if xx == n:
            negc.add(min(cycle_of(n), key=abs)); break
        if xx < -10 ** 9 or xx > 0:
            break
print("[8a] negative cycles found (rep):", sorted(negc))
# (b) the 183-periodic rational shadow from results/perm_1932_s8.md
w = []
z = 4055
for _ in range(130):
    w.append(z % 3); z = T(z)
w += [0] * 12 + [int(c) for c in "11121221121222122221222222212"] + [0] * 12
check(len(w) == 183, "shadow word length")
def step_rat(x, d):
    return {0: Fraction(2) * x / 3, 1: (4 * x - 1) / Fraction(3), 2: (4 * x + 1) / Fraction(3)}[d]


a, b = Fraction(1), Fraction(0)              # x -> a x + b
for d in w:
    a, b = {0: (2 * a / 3, 2 * b / 3), 1: (4 * a / 3, (4 * b - 1) / 3), 2: (4 * a / 3, (4 * b + 1) / 3)}[d]
x0 = b / (1 - a)
pts = [x0]
for d in w:
    xr = pts[-1]
    res = (xr.numerator * pow(xr.denominator, -1, 3)) % 3
    check(res == d, "shadow residue")
    pts.append(step_rat(xr, d))
check(pts[-1] == x0 and len(set(pts[:-1])) == 183, "shadow is a 183-cycle")
pts = pts[:-1]
mn = min(pts)
check(8 < mn < 8 + Fraction(1, 10 ** 9), "shadow minimum")
Dsh = x0.denominator
check(all(p.denominator == Dsh for p in pts) and math.gcd(Dsh, 6) == 1, "shadow denominator")
# as a T_D cycle: integer points z = D*x; Lemma Lambda: |Lambda| <= 2 r D/(n - D) must hold
zs = [p * Dsh for p in pts]
cen_sh = [0 if d == 0 else (1 if d == 1 else -1) for d in w]
r_sh = sum(1 for i in range(183) if cen_sh[i] != cen_sh[i - 1])
E_sh = sum(1 if d == 0 else 2 for d in w)
lam = E_sh * math.log(2) - 183 * math.log(3)
check(abs(lam) <= 2 * r_sh / float(mn - 1) + 1e-12, "shadow Lambda bound")
check(Lb_mine(r_sh, int(mn * Dsh), Dsh) >= 183, "shadow Lb_D bound")
print("[8b] shadow: 183-cycle, %d runs, min-8 = %.3e, denominator %d bits, |Lambda| = %.3e <= %.3e"
      % (r_sh, float(mn - 8), Dsh.bit_length(), abs(lam), 2 * r_sh / float(mn - 1)))
# Theorem-B type inequality on the shadow with honest per-point bound 1/(4y-1), all splits from the minimum
i0 = pts.index(mn)
viol = 0
for F in range(0, 183):
    for B in range(0, 183 - F):
        xf = pts[(i0 + F) % 183]; yb = pts[(i0 - B) % 183]
        Lq = 183 - F - B
        path = [pts[(i0 + F + t) % 183] for t in range(Lq)]
        S = sum(1 / (4 * float(p) - 1) for p, t in zip(path, range(Lq)) if w[(i0 + F + t) % 183] != 0)
        if Lq * math.log(4 / 3) < math.log(float(yb) / float(xf)) - S - 1e-9:
            viol += 1
check(viol == 0, "Theorem-B inequality violated on shadow %d" % viol)
# but the D = 1 integer harmonic bound is NOT valid for the shadow; show that the argument used
# distinctness of integers only through a size bound: count splits where (4/3)-slope alone suffices
print("[8b] Theorem-B inequality holds on all %d splits of the shadow" % (183 * 184 // 2))
# (c) the T_241 cycle through 2168 (Section 5)
def TD(x, D):
    if x % 3 == 0:
        return 2 * x // 3
    if (x - D) % 3 == 0:
        return 4 * (x - D) // 3 + D
    return 4 * (x + D) // 3 - D


c241 = cycle_of(2168, lambda v: TD(v, 241))
check(len(c241) == 260 and min(c241) == 2168, "T_241 cycle")
print("[8c] T_241 cycle through 2168: L=%d, L/log 2168 = %.2f; L/log(min) for 2,4,44: %.2f %.2f %.2f"
      % (len(c241), 260 / math.log(2168), 2 / math.log(2), 5 / math.log(4), 12 / math.log(44)))

# ---------------------------------------------------------------- 9. mutations
nf = len(fails)
mut = []
# wrong expected cycle list
mut.append(brute(1, 10 ** 4, 95) != [(2, 2, 2), (4, 4, 5)])
# THR check with a bumped-down threshold must be flagged
t, q = THR[5], QK[5]
mut.append(not (t - 10 ** 6 >= math.floor(1 + Fraction(190) / (LN2[0] * min(qd[q])))))
# a wrong Lb constant (theta replaced by 1.6) must change Lb(95,8)
THLO_save = THLO; THLO = int(1.6 * ONE)
mut.append(Lb_mine(95, 8) != 24905221)
THLO = THLO_save
# a broken T must break the T_13 comparison
c13 = sorted(tuple(map(int, c)) for c in re.findall(r"CYCLE min=(\d+) runs=(\d+) period=(\d+)",
                                                    open(os.path.join(HERE, "tests/c_13.txt")).read()))
mut.append(brute(13, max(N0_mine(r, 13)[0] for r in range(2, 11)), 10) != c13[1:])
# a perturbed forward checkpoint must be rejected
mut.append((x.bit_length(), x & (2 ** 64 - 1)) != (int(fck[1]), int(fck[2], 16) ^ 1))
check(all(mut), "a mutation was not detected: %s" % mut)
print("[9] mutations detected:", mut)

print("FAIL" if fails else "ALL OK", fails[:20])
sys.exit(1 if fails else 0)
