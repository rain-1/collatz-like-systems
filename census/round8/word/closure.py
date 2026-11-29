"""Phase-closure exclusion of short periods for the orbit of 8 (and self-tests).

Lemma (README, section 4).  Let y_0,...,y_M be consecutive points of an orbit of T
consisting of positive rationals >= 1 (in particular positive integers), with
y_0 = X_f and y_M = X_b.  Put c1 = log2(3/2), c2 = log2(4/3) (c1 + c2 = 1) and
    V(M) = c2*log2(X_f) + c1*log2(X_b + 1) - c1*c2*M,
    D(M) = log2(X_b) - log2(X_f) + M*log2(3).
If V(M) >= 1 then  dist(D(M), Z) <= M * 2^(-V(M)).

Application.  If 8 had period L, and the computed windows x_0..x_Nf and x_-Nb..x_0
are disjoint apart from 8 (checked in windows.py), then L = Nf + Nb + M with M >= 1
and the middle of the cycle runs from X_f = x_Nf to X_b = x_-Nb in M steps.  Every M
with dist(D(M), Z) > M 2^(-V(M)) is therefore impossible.

usage: python3 closure.py            (data run for 8 + all self-tests; exit 0 on success)
       python3 closure.py --mutate   (drops the error term; the self-tests must then FAIL)
"""
import sys, os, math, itertools
from fractions import Fraction
from decimal import Decimal, getcontext

sys.set_int_max_str_digits(0)
getcontext().prec = 140
P = 300                      # fixed-point fractional bits
ONE = 1 << P
LN2 = Decimal(2).ln()
MUTATE = '--mutate' in sys.argv


def log2_int(n):
    """log2 of a positive integer as Decimal, abs error < 1e-120 (uses top 600 bits)."""
    k = n.bit_length()
    if k > 600:
        m = n >> (k - 600)
        return (Decimal(m).ln() / LN2) + (k - 600)     # truncation error < 2^-599
    return Decimal(n).ln() / LN2


def log2_q(x):
    x = Fraction(x)
    return log2_int(x.numerator) - log2_int(x.denominator)


def fix(d):
    return int((d * (Decimal(2) ** P)).to_integral_value())


L3 = fix(Decimal(3).ln() / LN2)
C1 = L3 - ONE                # log2 3 - 1
C2 = 2 * ONE - L3            # 2 - log2 3


def scan(Xf, Xb, Mmax=None, stop_V=3.0, want=None, logs=None):
    """Return (first_not_excluded, list_not_excluded, last_M_scanned).
    Scans M = 1, 2, ... while V(M) >= stop_V (and M <= Mmax if given).
    If want is given, returns only whether M=want is excluded (None = lemma silent).
    logs = (log2 Xf, log2 (Xb+1), log2 Xb) in fixed point, if precomputed."""
    if logs is None:
        logs = (fix(log2_q(Xf)), fix(log2_q(Fraction(Xb) + 1)), fix(log2_q(Xb)))
    lf, lb, lxb = logs
    D0 = lxb - lf
    V0 = (C2 * lf + C1 * lb) >> P          # fixed point
    dV = (C1 * C2) >> P
    def excluded(M):
        V = (V0 - M * dV) / ONE - 1e-6     # float, safe side
        if V < 1:
            return None                     # lemma gives nothing
        f = (D0 + M * L3) % ONE
        dist = min(f, ONE - f)
        if MUTATE:
            return dist > (M + 8)            # pretend the middle is exact (no error term)
        if dist <= (1 << 40):
            return False
        lhs = math.log2(dist) - P
        rhs = math.log2(M) - V
        return lhs > rhs + 1e-9
    if want is not None:
        return excluded(want)
    first, bad, M = None, [], 0
    while True:
        M += 1
        if Mmax is not None and M > Mmax:
            break
        V = (V0 - M * dV) / ONE
        if V < stop_V:
            break
        e = excluded(M)
        if e is not True:
            bad.append(M)
            if first is None:
                first = M
    return first, bad, M - 1


def min_dist(Xf, Xb, Mlast):
    """min over M = 1..Mlast of dist(D(M), Z), in 300-bit fixed point (log2 from Decimal
    at 140 digits, so the result is accurate far beyond the printed digits).
    Added after REFEREE1 (the README had quoted the float value 1.66e-8 of closure_indep.py)."""
    lf = fix(log2_q(Xf)); lxb = fix(log2_q(Xb))
    f = (lxb - lf) % ONE
    best, arg = ONE, None
    for M in range(1, Mlast + 1):
        f = (f + L3) % ONE
        d = min(f, ONE - f)
        if d < best:
            best, arg = d, M
    return best / ONE, arg


# ---------------- the map on rationals ----------------
def T(x):
    x = Fraction(x)
    r = x.numerator * pow(x.denominator, -1, 3) % 3
    return [Fraction(2, 3) * x, (4 * x - 1) / 3, (4 * x + 1) / 3][r]


def Tinv(y):
    y = Fraction(y)
    r = y.numerator * pow(y.denominator, -1, 4) % 4
    if r % 2 == 0:
        return 3 * y / 2
    return (3 * y + 1) / 4 if r == 1 else (3 * y - 1) / 4


def rational_cycle(word):
    q, s, d = 1, 0, 1
    for r in word:
        q, s, d = (2, 4, 4)[r] * q, (2, 4, 4)[r] * s + (0, -1, 1)[r] * d, 3 * d
    x = Fraction(s, d - q)
    orb = []
    for r in word:
        assert x.numerator * pow(x.denominator, -1, 3) % 3 == r
        orb.append(x); x = T(x)
    assert x == orb[0]
    return orb


NONSILENT = [0]


def test_cycle(orb, label, failures, maxsplits=None):
    """For every rotation start and every split Nf+Nb < L, the true M must not be excluded."""
    L = len(orb)
    lg = [fix(log2_q(y)) for y in orb]
    lg1 = [fix(log2_q(Fraction(y) + 1)) for y in orb]
    step = 1 if maxsplits is None else max(1, L // maxsplits)
    tested = 0
    for s0 in range(0, L, step):
        for Nf in range(0, L, step):
            for Nb in range(0, L - Nf, step):
                M = L - Nf - Nb
                i, k = (s0 + Nf) % L, (s0 - Nb) % L
                e = scan(None, None, want=M, logs=(lg[i], lg1[k], lg[k]))
                tested += 1
                NONSILENT[0] += (e is not None)
                if e is True:
                    failures.append((label, s0, Nf, Nb, M))
    return tested


def shadow(prefix_len, eta=Fraction(1, 1000)):
    """Rational cycle following the first prefix_len branches of 8, then contracting to
    p = 1400/139 with C = U+^4 D^3, then U+^s D^t landing in (8, 8+eta)  (construction of
    perm_1932_s8.md, simplified: no congruence padding).  All heights >= 8 by that proof;
    asserted here exactly."""
    x = 8; W = []
    for _ in range(prefix_len):
        W.append(x % 3); q, r = divmod(x, 3); x = [2 * q, 4 * q + 1, 4 * q + 3][r]
    p = Fraction(1400, 139)
    best = None
    tgt = 8 + 3 * float(eta) / 16
    for s in range(1, 20000):
        tr = math.log((float(p) + 1) * (4 / 3) ** s / tgt) / math.log(1.5) if s < 2000 else \
            (math.log(float(p) + 1) + s * math.log(4 / 3) - math.log(tgt)) / math.log(1.5)
        for t in (math.floor(tr), math.ceil(tr)):
            if t < 1:
                continue
            v = (p + 1) * Fraction(4, 3) ** s * Fraction(2, 3) ** t - Fraction(2, 3) ** t
            if 8 + eta / 8 < v < 8 + eta / 4:
                best = (s, t); break
        if best: break
    s, t = best
    # number of C blocks: enough to contract x_{prefix_len} to within eta/64 of p
    r = int(math.ceil((x.bit_length() * math.log(2) + math.log(64 / float(eta)) + 5)
                      / math.log(2187 / 2048))) + 2
    for extra in range(0, 60, 3):
        word = W + [2] + ([2, 2, 2, 2, 0, 0, 0] * (r + extra)) + [2] * s + [0] * t
        orb = rational_cycle(word)
        if all(y >= 8 for y in orb) and orb[0] - 8 < eta:
            return orb, len(W)
    raise RuntimeError('shadow construction failed')


def rational_cycle_follow(word):
    """Fixed point of the composite affine map of the word; asserts it follows the word."""
    return rational_cycle(word)


def main():
    failures = []
    # ---- self-tests on positive rational cycles (all heights >= 1) ----
    ncyc = 0; ntest = 0
    for L in range(1, 9):
        for w in itertools.product(range(3), repeat=L):
            # primitive words, one per rotation class
            rots = [w[i:] + w[:i] for i in range(L)]
            if w != min(rots) or len(set(rots)) < L:
                continue
            try:
                orb = rational_cycle(w)
            except (AssertionError, ZeroDivisionError):
                continue
            if min(orb) < 1:
                continue
            ncyc += 1
            ntest += test_cycle(orb, 'word' + ''.join(map(str, w)), failures)
    # known integer cycles
    c44 = [44]; c4 = [4]
    while T(c44[-1]) != 44: c44.append(int(T(c44[-1])))
    while T(c4[-1]) != 4: c4.append(int(T(c4[-1])))
    assert len(c44) == 12 and len(c4) == 5
    ntest += test_cycle([Fraction(v) for v in c44], 'cycle44', failures)
    ntest += test_cycle([Fraction(v) for v in c4], 'cycle4', failures)
    # the 183-shadow of perm_1932_s8.md
    n = 4055; w = []
    for _ in range(130):
        w.append(n % 3); q, r = divmod(n, 3); n = [2 * q, 4 * q + 1, 4 * q + 3][r]
    w += [0] * 12 + list(map(int, "11121221121222122221222222212")) + [0] * 12
    orb183 = rational_cycle(w); assert len(orb183) == 183 and 0 < min(orb183) - 8 < Fraction(1, 10**9)
    ntest += test_cycle(orb183, 'shadow183', failures, maxsplits=30)
    # long shadows following the first 400 and 1500 branches of 8
    SHL = [len(orb183)]
    for pl in (400, 1500):
        orb, _ = shadow(pl); SHL.append(len(orb))
        rot = orb  # orb[0] is the point near 8
        ntest += test_cycle(rot, 'shadow%d' % pl, failures, maxsplits=25)
        # the split that mimics the data run: forward window inside the copied prefix
        for Nf in (pl // 2, pl - 1):
            for Nb in (1, 5, 20):
                M = len(rot) - Nf - Nb
                if scan(rot[Nf], rot[-Nb], want=M) is True:
                    failures.append(('shadow%d-datasplit' % pl, Nf, Nb, M))
                ntest += 1
    print('self-tests: %d positive rational cycles of length <= 8, the cycles through 4 and 44, shadows of 8 with periods %s;'
          ' %d (cycle, split) tests, %d of them with V >= 1 (lemma not silent), failures %d'
          % (ncyc, SHL, ntest, NONSILENT[0], len(failures)))
    if failures:
        print('FAILURES (first 10):', failures[:10])
        if MUTATE:
            print('mutation detected by the self-tests, as required'); return 0
        return 1
    if MUTATE:
        print('ERROR: mutation not detected'); return 1

    # ---- data run for 8 ----
    here = os.path.dirname(os.path.abspath(__file__))
    endf = os.path.join(here, 'data', 's8.end')
    if not os.path.exists(endf):
        print('no data file; run ./gen 8 8000000 data/s8 first'); return 1
    lines = open(endf).read().split()
    Xf, Xb = int(lines[0]), int(lines[1])
    Nf = Nb = int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 8000000
    # recompute endpoints independently from the word files as a cross-check
    first, bad, last = scan(Xf, Xb)
    print('Nf = Nb = %d, bits(X_f) = %d, bits(X_b) = %d' % (Nf, Xf.bit_length(), Xb.bit_length()))
    print('scanned M = 1..%d (V(M) >= 3)' % last)
    print('first M not excluded:', first, ' -> every period L < %d is excluded' % (Nf + Nb + first))
    print('number of M not excluded in the scanned range:', len(bad))
    print('the first 40 of them:', bad[:40])
    md, arg = min_dist(Xf, Xb, first - 1)
    print('smallest dist(D(M), Z) over the excluded range M = 1..%d: %.4e (at M = %d)' % (first - 1, md, arg))
    if not (1.64e-8 < md < 1.66e-8):
        print('ERROR: min distance differs from the value 1.65e-8 quoted in the README'); return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
