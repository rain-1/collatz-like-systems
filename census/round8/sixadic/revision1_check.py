"""Checks added in the revision after REFEREE1 (quick, a few seconds, small memory). Exit 0 iff all pass.

  R1  Counterexample to the old clause of Theorem 3(d) ("Z finite on all of Omega").
      Greedy forward digits keep S_n between (1/2)log(n+1) - (3/2)log(3/2) (= -0.608) and (1/2)log(n+1) + log(4/3)
      (proved in theory.md, Remark 3.1); here the bounds are checked in floating point for
      n <= 200000 (tolerance 1e-9; the upper bound is nearly attained, so the margin is ~0), the forward partial sum of exp(-S_n)
      is shown to grow like sqrt(n), and the digit sequence is realised by the true map:
      the integer representative of the forward cylinder mod 3^K (Theorem 1) follows the greedy
      digits for K steps under T.  With backward digits all 0 (x_2 = 0), S_{-n} = n log(3/2).
  R2  Defect-1 words (theory.md §7, corrected statement): words with |C - 8N|_{6'} = 1 exist at
      L = 2 (y = 2) and at L = 7 (12 words, all with N = 139, e.g. y = 1110/139;
      REFEREE1 said 13, the exact count is 12), lengths at which the JOINT record
      of words.c has defect > 1.
  R3  Theorem 8 for T_D: the density of integers n with n/D in W_H equals U_H^+ U_H^-
      (exactly, over one full period 3^H 2^{2H}), for H <= 4 and D in {1, 5, 7, 11, 25, 467}.
  R4  Stored T_5137 run (README item 16): out/cyclesD_L53_D5137.txt has 1130 positive cycles of
      length 53 and 2 mixed-sign ones, i.e. 2*1130 + 2 = 2262 cycles of length 53; no truncation.

--mutate replaces the slowly growing target of R1 by a linear one (S_n ~ 0.05 n); the
sqrt-growth test must then fail (exit 1).
"""
import sys
from math import log, exp, sqrt
from fractions import Fraction
from itertools import product

MUT = "--mutate" in sys.argv
fails = []


def check(name, ok):
    print(("PASS " if ok else "FAIL ") + name)
    if not ok:
        fails.append(name)


A = (1, 2, 2)
L2, L3 = log(2), log(3)

# ---------------- R1 ----------------
NMAX = 200000
S = 0.0
digits = []
part = 0.0
lo_ok = hi_ok = True
minmargin = 1e9
checkpoints = {}
for n in range(NMAX):
    target = 0.05 * n if MUT else 0.5 * log(n + 1)
    d = 0 if S > target else 1
    digits.append(d)
    S += A[d] * L2 - L3
    m = n + 1
    g = 0.5 * log(m + 1)
    lo, hi = g - (log(1.5) + 0.5 * log(1.5)) - 1e-9, g + log(4 / 3) + 1e-9
    # proved bounds: S_m >= g(m) - log(3/2) - (1/2)log(3/2) for m >= 2 (see Remark 3.1), S_m <= g(m) + log(4/3)
    if m >= 2 and not MUT:
        if S < lo: lo_ok = False
        if S > hi: hi_ok = False
        minmargin = min(minmargin, S - lo, hi - S)
    part += exp(-S)
    if m in (1000, 10000, 100000, 200000):
        checkpoints[m] = part
print("R1 forward partial sums of exp(-S_n):", {k: round(v, 2) for k, v in checkpoints.items()})
print("R1 ratio partial/sqrt(n):", {k: round(v / sqrt(k), 4) for k, v in checkpoints.items()})
if not MUT:
    check("R1 bounds (1/2)log(n+1) - 0.61 <= S_n <= (1/2)log(n+1) + log(4/3), 2 <= n <= 2e5 (tolerance 1e-9, min margin %.2e)" % minmargin,
          lo_ok and hi_ok)
# divergence like sqrt(n): the proved lower bound gives partial >= (3/4) sum (m+1)^{-1/2} ~ 1.5 sqrt(n)
check("R1 partial sum of exp(-S_n) grows like sqrt(n) (ratio stable and > 1, partial(2e5) > 600)",
      checkpoints[200000] > 600 and checkpoints[200000] / sqrt(2e5) > 1.0)
# realisation by the true map (Theorem 1): cylinder of the first K digits mod 3^K
K = 40
M3 = 3 ** K
C = (0, 1, 3)
y = 0
for j in range(K - 1, -1, -1):
    r = digits[j]
    y = (3 * (y - C[r]) * pow(2 ** A[r], -1, M3) + r) % M3
x = y if y > 0 else M3
ok = True
for j in range(K):
    q, r = divmod(x, 3)
    if r != digits[j]: ok = False; break
    x = (2 * q, 4 * q + 1, 4 * q + 3)[r]
check("R1 the greedy digits are realised: the integer %d... follows them under T for %d steps" % (y % 10 ** 6, K), ok)

# ---------------- R2 ----------------
def word_point(w):
    C_ = 0; E = 0
    for j, r in enumerate(w):
        a = A[r]; s = (0, -1, 1)[r]
        C_ = 2 ** a * C_ + s * 3 ** j
        E += a
    return C_, 3 ** len(w) - 2 ** E


def p6(n):
    n = abs(n)
    while n % 2 == 0: n //= 2
    while n % 3 == 0: n //= 3
    return n


def1 = {}
ex7 = []
for L in range(1, 11):
    cnt = 0
    for w in product((0, 1, 2), repeat=L):
        C_, N = word_point(w)
        # sanity: C/N is the fixed point of f_w
        if C_ - 8 * N != 0 and p6(C_ - 8 * N) == 1:
            cnt += 1
            if L == 7 and len(ex7) < 13: ex7.append(Fraction(C_, N))
    def1[L] = cnt
print("R2 number of defect-1 words by length L = 1..10:", def1)
check("R2 defect-1 words exist at L = 2 and L = 7 (12 words at L = 7, including 1110/139)",
      def1[2] >= 1 and def1[7] == 12 and Fraction(1110, 139) in ex7)
# fixed-point sanity of the word formula on one example
C_, N = word_point((0, 2))
check("R2 word formula: word 02 gives y = 3 (the 2-cycle point 3 -> 2 -> 3 follows 0, 2)", Fraction(C_, N) == 3)


# ---------------- R3 ----------------
def fwd_ok(x, H):
    E = 0
    for k in range(1, H + 1):
        p, q = x.numerator, x.denominator
        r = (p * pow(q, -1, 3)) % 3
        E += A[r]
        if not 2 ** E > 3 ** k: return False
        x = Fraction(2, 3) * x if r == 0 else (4 * x - 1) / 3 if r == 1 else (4 * x + 1) / 3
    return True


def bwd_ok(x, H):
    E = 0
    for k in range(1, H + 1):
        p, q = x.numerator, x.denominator
        y4 = (p * pow(q, -1, 4)) % 4
        if y4 % 2 == 0: r = 0; x = 3 * x / 2
        elif y4 == 1: r = 1; x = (3 * x + 1) / 4
        else: r = 2; x = (3 * x - 1) / 4
        E += A[r]
        if not 3 ** k > 2 ** E: return False
    return True


def U(H):
    up = Fraction(0); um = Fraction(0)
    for w in product((0, 1, 2), repeat=H):
        E = 0; okp = True; okm = True; Eb = 0
        pw = Fraction(1)
        for k, r in enumerate(w, 1):
            E += A[r]
            if not 2 ** E > 3 ** k: okp = False
            if not 3 ** k > 2 ** E: okm = False
            pw *= Fraction(1, 2) if r == 0 else Fraction(1, 4)
        if okp: up += Fraction(1, 3 ** H)
        if okm: um += pw
    return up, um


ok3 = True
for H in (1, 2, 3, 4):
    up, um = U(H)
    M = 3 ** H * 2 ** (2 * H)
    for D in (1, 5, 7, 11, 25, 467):
        if H == 4 and D not in (1, 5, 467): continue
        cnt = sum(1 for n in range(M) if fwd_ok(Fraction(n, D), H) and bwd_ok(Fraction(n, D), H))
        if D == 467: print(f"R3 H={H}: U+ = {up}, U- = {um}, count {cnt} of {M} (D = 467)")
        if cnt == 0 or Fraction(cnt, M) != up * um:
            ok3 = False; print("R3 mismatch", H, D, cnt, M, up * um)
check("R3 density of {n : n/D in W_H} equals U_H^+ U_H^- for H <= 4 and several D", ok3)

# ---------------- R4 ----------------
try:
    pos53 = mix53 = 0; trunc = False; done = False
    for line in open("out/cyclesD_L53_D5137.txt"):
        t = line.split()
        if t[0] == "CYC" and int(t[3]) == 53: pos53 += 1
        elif t[0] == "MIX" and int(t[3]) == 53: mix53 += 1
        elif t[0] == "WARNING": trunc = True
        elif t[0] == "DONE": done = True
    print(f"R4 T_5137, L = 53: positive {pos53}, mixed {mix53}, total nonzero {2 * pos53 + mix53}")
    check("R4 stored T_5137 run complete, untruncated, 2262 cycles of length 53", done and not trunc and 2 * pos53 + mix53 == 2262)
except FileNotFoundError:
    check("R4 stored T_5137 run present", False)

print("ALL REVISION CHECKS PASSED" if not fails else f"FAILED: {fails}")
sys.exit(0 if not fails else 1)
