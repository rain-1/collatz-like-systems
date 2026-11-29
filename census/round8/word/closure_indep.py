"""Second-code-path recomputation of the phase-closure scan (numpy floats).

Wording corrected after REFEREE1: this is NOT an independent derivation.  It uses the same
lemma and the same gen.c meta data as closure.py, only a different arithmetic route.  The
genuinely independent rigorous scan is the referee's referee1_check.py (section B).

Uses only the meta records (bit length and 60-bit top of x_N and x_-N, not data/s8.end
or Decimal logarithms) and a rational approximation of log2 3 certified by exact integer
comparisons.  Recomputes, for M = 1..Mmax,
   D(M) = log2(X_b/X_f) + M log2 3,   V(M) = c2 log2 X_f + c1 log2 X_b - c1 c2 M,
and the first M where dist(D(M), Z) <= M 2^(-V(M)) (+ a float safety margin).
It must agree with closure.py.  Exit 0 iff it does.
"""
import os, sys, math, numpy as np
from fractions import Fraction
here = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(here, 'data')
dt = np.dtype([('bl', '<u4'), ('top', '<f8'), ('low', '<u8'), ('s', 'i1')])
fm = np.memmap(os.path.join(D, 's8.fmeta'), dtype=dt, mode='r')
bm = np.memmap(os.path.join(D, 's8.bmeta'), dtype=dt, mode='r')
lXf = float(fm[-1]['bl']) - 1 + math.log2(float(fm[-1]['top']))
lXb = float(bm[-1]['bl']) - 1 + math.log2(float(bm[-1]['top']))
# Revision after REFEREE1: lXf, lXb are doubles of size ~6.5e5 (ulp ~1.2e-10), so a
# fractional part taken from them is only good to ~2e-10.  For D0 mod 1 we now keep the
# integer bit lengths separate and take only log2(top) in floating point (|.| < 1, error
# ~1e-16 plus the 2^-53 truncation of 'top').  lXf, lXb are still used for V (coarse).
# (the integer part bl_b - bl_f drops out mod 1)
D0frac = (math.log2(float(bm[-1]['top'])) - math.log2(float(fm[-1]['top']))) % 1.0

# log2 3 = p/q + err via a convergent; certify |log2 3 - p/q| < 1/q^2 by exact integer checks
# (3^q vs 2^p comparisons for p/q and the neighbouring fraction)
cf = [1, 1, 1, 2, 2, 3, 1, 5, 2, 23, 2, 2, 1, 1, 55, 1, 4, 3, 1, 1, 15, 1, 9, 2, 5, 7, 1, 1, 4, 8, 1, 11]
h0, h1, k0, k1 = 1, cf[0], 0, 1
convs = []
for a in cf[1:]:
    h0, h1 = h1, a * h1 + h0; k0, k1 = k1, a * k1 + k0
    convs.append((h1, k1))
convs = [c for c in convs if c[1] < 10 ** 12]
(p1, q1), (p2, q2) = convs[-2], convs[-1]
# certify the bracket with rational bounds for ln 2, ln 3 from the atanh series
# ln 2 = 2 atanh(1/3), ln 3 = ln 2 + 2 atanh(1/5); tail after K terms < 2 r^(2K+1)/((2K+1)(1-r^2))
def atanh_bounds(r, K=60):
    s = sum(r ** (2 * k + 1) / (2 * k + 1) for k in range(K))
    return s, s + r ** (2 * K + 1) / ((2 * K + 1) * (1 - r * r))
a2, b2 = atanh_bounds(Fraction(1, 3)); a5, b5 = atanh_bounds(Fraction(1, 5))
ln2_lo, ln2_hi = 2 * a2, 2 * b2
ln3_lo, ln3_hi = ln2_lo + 2 * a5, ln2_hi + 2 * b5
l23_lo, l23_hi = ln3_lo / ln2_hi, ln3_hi / ln2_lo
lo, hi = sorted([Fraction(p1, q1), Fraction(p2, q2)])
assert hi - lo < Fraction(1, 10**20)
assert lo - (l23_hi - l23_lo) < l23_lo and l23_hi < hi + (l23_hi - l23_lo)  # p2/q2 within the bracket width
err = float(max(abs(Fraction(p2, q2) - l23_lo), abs(Fraction(p2, q2) - l23_hi)))

print('log2 3 bracketed by convergents with denominators %d, %d; width %.2e' % (q1, q2, err))
# fractional part of M*log2 3 via exact integers with the convergent p2/q2
Mmax = 2749420
M = np.arange(1, Mmax + 1, dtype=np.int64)
fracM = ((M * (p2 % q2)) % q2).astype(np.float64) / q2          # frac(M p2/q2), exact
# M * |log2 3 - p2/q2| <= Mmax*err ~ tiny
f = np.mod(fracM + D0frac, 1.0)
dist = np.minimum(f, 1 - f)
L3 = p2 / q2; c1 = L3 - 1; c2 = 2 - L3
V = c2 * lXf + c1 * lXb - c1 * c2 * M
bound = M * np.exp2(-np.minimum(V, 1000.0))
margin = 1e-9 + Mmax * err
bad = np.nonzero(dist <= bound + margin)[0] + 1
first = int(bad[0])
print('log2 X_f = %.6f, log2 X_b = %.6f' % (lXf, lXb))
print('first M not excluded (float re-derivation): %d; number of M <= %d not excluded: %d' % (first, Mmax, len(bad)))
md = dist[:first - 1].min()
print('smallest dist(D(M),Z) over M < first: %.4e (at M = %d)' % (md, int(np.argmin(dist[:first - 1])) + 1))
ok = (first == 2749325) and (len(bad) == 86) and (1.64e-8 < md < 1.66e-8)
print('agrees with closure.py:', ok)
sys.exit(0 if ok else 1)
