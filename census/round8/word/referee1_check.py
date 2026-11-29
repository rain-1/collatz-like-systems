"""Referee 1 check for census/round8/word (written from scratch; does not import the author's code).

Run:  ulimit -v 4000000; nice python3 referee1_check.py [ORBIT_PREFIX]
ORBIT_PREFIX (optional) = prefix of the referee's own independent GMP orbit files
(<p>.f.let, <p>.f.bl, <p>.f.t2, <p>.f.end and .b.*) written by the referee's reforb.c.
Without it the word/phase checks fall back to the author's data/s8.* (streamed by memmap).

Sections (each prints PASS/FAIL; exit code 1 if any FAIL):
 A  phase-closure lemma: exact-ish tests of every step of the proof on the cycles (1), (2 3),
    (4 5 7 9 6), the 12-cycle through 44, positive rational cycles of the sibling maps on
    (1/D)Z, and a self-built rational shadow of 8; plus a mutation that MUST be caught.
 B  R3 scan, re-done with rigorous interval fixed-point logs (own log2 by squaring).
 C  R12/R13 phases and the mechanical 11-word, R14 sample statistics.
 D  small algebraic claims (R5-R9, R11, continued fraction remark).
"""
import sys, os, math, random, itertools
from fractions import Fraction
import numpy as np

sys.set_int_max_str_digits(0)
HERE = os.path.dirname(os.path.abspath(__file__))
FAIL = []


def report(name, cond, info=''):
    print(('PASS ' if cond else 'FAIL ') + name + ((' :: ' + info) if info else ''))
    if not cond:
        FAIL.append(name)


# ---------------------------------------------------------------- rigorous log2
F = 200  # fractional bits


def log2_iv(n, F=F):
    """integers (lo, hi) with lo <= 2^F * log2(n) <= hi, for a positive integer n."""
    assert n > 0
    k = n.bit_length() - 1
    G = F + 48
    if k >= G:
        ylo = n >> (k - G); yhi = ylo + 1
    else:
        ylo = yhi = n << (G - k)
    one, two = 1 << G, 2 << G
    bits = 0
    for i in range(F):
        ylo = (ylo * ylo) >> G
        yhi = -((-yhi * yhi) >> G)
        bits <<= 1
        if ylo >= two:
            bits |= 1; ylo >>= 1; yhi = -((-yhi) >> 1)
        elif yhi < two:
            pass
        else:  # undecided bit: return the honest wide interval
            rem = F - i - 1
            return (k << F) + (bits << rem), (k << F) + ((bits + 1) << rem) + 1
    return (k << F) + bits, (k << F) + bits + 1


def log2_frac_iv(x):
    x = Fraction(x)
    a, b = log2_iv(x.numerator); c, d = log2_iv(x.denominator)
    return a - d, b - c


L3LO, L3HI = log2_iv(3)
ONE = 1 << F

# ---------------------------------------------------------------- the map
def T(x):
    """T on integers and on rationals with denominator prime to 3."""
    if isinstance(x, int):
        q, r = divmod(x, 3)
        return (2 * q, 4 * q + 1, 4 * q + 3)[r]
    x = Fraction(x)
    r = (x.numerator * pow(x.denominator, -1, 3)) % 3
    return (2 * x / 3, (4 * x - 1) / 3, (4 * x + 1) / 3)[r]


def res3(x):
    x = Fraction(x)
    return (x.numerator * pow(x.denominator, -1, 3)) % 3


# ================================================================ A. the lemma
def lemma_segment(seg, mutate=False):
    """seg = y_0..y_M (all >= 1).  Returns (applicable, ok, ratio) where ok means every step
    of the README proof holds on this segment: D(M) - E = sum eta, heights >= 2^V - 1,
    sum|eta| <= M 2^-V, dist(D, Z) <= sum|eta|."""
    M = len(seg) - 1
    c1, c2 = math.log2(1.5), math.log2(4 / 3)
    lf = math.log2(seg[0].numerator) - math.log2(seg[0].denominator)
    yM1 = seg[-1] + 1
    lb1 = math.log2(yM1.numerator) - math.log2(yM1.denominator)
    V = c2 * lf + c1 * lb1 - c1 * c2 * M
    if V < 1:
        return False, True, None
    s_eta = 0.0
    E = 0
    for q in range(M):
        y = seg[q]; r = res3(y)
        E += 1 if r == 0 else 2
        if r:
            s = -1 if r == 1 else 1
            s_eta += abs(math.log1p(s / (4 * float(y))) / math.log(2))
        # height bound used in the proof
        if not (float(y) + 1 >= 2.0 ** V * (1 - 1e-12)):
            return True, False, 'height'
    # D(M) - E = sum eta (signed); check |dist(D,Z)| <= sum|eta| using exact rational logs
    lo, hi = log2_frac_iv(seg[-1] / seg[0])
    Dlo = Fraction(lo + M * L3LO, ONE); Dhi = Fraction(hi + M * L3HI, ONE)
    dist_hi = max(abs(Dlo - E), abs(Dhi - E))
    bound = (1.0 if mutate else M) * 2.0 ** (-V)
    ok = float(dist_hi) <= s_eta * (1 + 1e-9) + 2.0 ** -180 and s_eta <= bound  # interval width ~2^-190
    if mutate:
        ok = s_eta <= bound
    return True, ok, (bound / s_eta if s_eta > 0 else float('inf'))


def cycle_from(x0, maxlen=100000):
    orb = [x0]; x = T(x0)
    while x != x0:
        orb.append(x); x = T(x)
        if len(orb) > maxlen:
            return None
    return orb


def test_cycle_all_segments(orb, mult=2, mutate=False):
    L = len(orb); app = bad = 0; minratio = float('inf')
    ext = orb * (mult + 1)
    for i in range(L):
        for M in range(1, mult * L + 1):
            a, ok, ratio = lemma_segment(ext[i:i + M + 1], mutate)
            app += a
            if not ok:
                bad += 1
            elif a and ratio is not None:
                minratio = min(minratio, ratio)
    return app, bad, minratio


def sibling_cycles(D, nmax, steps=400):
    """positive cycles of T on (1/D)Z (numerators n, x = n/D) with all heights >= 1."""
    Dinv = pow(D, -1, 3)
    def Tn(n):
        r = (n * Dinv) % 3
        a, s = ((2, 0), (4, -1), (4, 1))[r]
        v = a * n + s * D; assert v % 3 == 0
        return v // 3
    found = {}
    for n0 in range(D, nmax + 1):
        n = n0; seen = set()
        for t in range(steps):
            if n in seen:
                cyc = [n]; m = Tn(n)
                while m != n:
                    cyc.append(m); m = Tn(m)
                if min(cyc) >= D:
                    found[min(cyc)] = [Fraction(v, D) for v in cyc]
                break
            seen.add(n); n = Tn(n)
            if n > 10 ** 15 * D or n <= 0:
                break
    for c in found.values():   # the rational cycle really is a T-cycle
        assert all(T(c[i]) == c[(i + 1) % len(c)] for i in range(len(c)))
    return list(found.values())


def build_shadow(K, eta=Fraction(1, 100)):
    """rational cycle following the first K branches of 8, then one rise, C^r (C = 2222000),
    then 2^s 0^t landing just above 8 (construction of perm_1932_s8.md, no congruences)."""
    x = 8; W = []
    for _ in range(K):
        W.append(x % 3); x = T(x)
    p = 1400 / 139
    for r in range(1, 5000):
        if x * (2048 / 2187) ** r < 1e-6:
            break
    r += 40
    best = None
    for s in range(1, 6000):
        t = round((math.log(p + 1) + s * math.log(4 / 3) - math.log(8.003)) / math.log(1.5))
        if t >= 1:
            v = (p + 1) * (4 / 3) ** s * (2 / 3) ** t - (2 / 3) ** t
            if 8.0005 < v < 8.006:
                best = (s, t); break
    s, t = best
    word = W + [2] + [2, 2, 2, 2, 0, 0, 0] * r + [2] * s + [0] * t
    P, S, Q = 1, 0, 1  # composite x -> (P x + S)/Q
    for l in word:
        a = 1 if l == 0 else 2; sg = (0, -1, 1)[l]
        P, S, Q = P * 2 ** a, S * 2 ** a + sg * Q, Q * 3
    y = Fraction(S, Q - P)
    orb = []
    for l in word:
        assert res3(y) == l
        orb.append(y); y = T(y)
    assert y == orb[0]
    return orb


def section_A():
    print('--- A. phase-closure lemma (R2, R4) ---')
    known = {'(1)': [Fraction(1)], '(2 3)': [Fraction(2), Fraction(3)],
             '(4 5 7 9 6)': [Fraction(v) for v in cycle_from(4)],
             '44-cycle': [Fraction(v) for v in cycle_from(44)]}
    report('known cycles have the right lengths', [len(v) for v in known.values()] == [1, 2, 5, 12])
    tot_app = tot_bad = 0; mr = float('inf')
    for name, orb in known.items():
        a, b, m = test_cycle_all_segments(orb, mult=6)
        tot_app += a; tot_bad += b; mr = min(mr, m)
        print('   %s: %d segments with V >= 1, failures %d' % (name, a, b))
    sib = []
    for D in (5, 7, 11, 13, 17, 19, 23, 25, 29, 31, 35, 37, 41, 43, 47, 49):
        sib += [c for c in sibling_cycles(D, 30 * D) if len(c) <= 30]
    print('   sibling maps: %d positive rational cycles (length <= 60, heights >= 1)' % len(sib))
    for orb in sib:
        a, b, m = test_cycle_all_segments(orb, mult=2)
        tot_app += a; tot_bad += b; mr = min(mr, m)
    sh = build_shadow(300)
    print('   own shadow of 8: period %d, min %.6f, follows 300 branches of 8; start-8 = %.2e'
          % (len(sh), float(min(sh)), float(sh[0] - 8)))
    report('shadow is a nonintegral positive cycle above 1', min(sh) > 1 and sh[0].denominator > 1)
    # segments of the shadow: all starts on a grid, all lengths on a grid, plus the data-like split
    a_sh = b_sh = 0
    L = len(sh); ext = sh * 2
    for i in range(0, L, max(1, L // 12)):
        for M in list(range(1, L, max(1, L // 12))) + [L - 150, L - 250, L - 299]:
            a, ok, ratio = lemma_segment(ext[i:i + M + 1])
            a_sh += a; b_sh += (not ok)
            if a and ok and ratio is not None:
                mr = min(mr, ratio)
    # the data-like split: forward window = the copied prefix of 8, middle = rest of the cycle
    for Nf in (100, 200, 299):
        for Nb in (1, 10, 50):
            a, ok, ratio = lemma_segment(sh[Nf:L - Nb + 1]); a_sh += a; b_sh += (not ok)
    tot_app += a_sh; tot_bad += b_sh
    print('   shadow: %d applicable segments, failures %d' % (a_sh, b_sh))
    report('lemma: every proof step holds on all applicable segments', tot_bad == 0,
           '%d applicable segments; min (M 2^-V)/sum|eta| = %.4f (proof constant 1/0.962 = 1.040)' % (tot_app, mr))
    report('lemma constant: min ratio >= 1/0.962 - 1e-6', mr >= 1 / 0.9618 - 1e-6)
    # mutation: drop the factor M -> must fail somewhere
    mb = 0
    for orb in sib[:200] + [known['44-cycle'], known['(4 5 7 9 6)']]:
        mb += test_cycle_all_segments(orb, mult=2, mutate=True)[1]
    report('mutation (bound 2^-V without factor M) is caught', mb > 0, '%d failing segments' % mb)
    # the lemma is silent on the small cycles for their true period with windows inside
    # (it cannot "prove" that 4 or 44 escapes): full scan with tiny windows
    for c0, N in ((4, 1), (44, 2), (44, 5)):
        cyc = cycle_from(c0); Lc = len(cyc)
        Xf = cyc[N % Lc]; Xb = cyc[(-N) % Lc]
        excl = [M for M in range(1, 200) if scan_excluded(Xf, Xb, M) is True]
        report('scan for %d with N=%d does not exclude true M=%d' % (c0, N, Lc - 2 * N),
               (Lc - 2 * N) not in excl, 'excluded M in 1..199: %s' % excl[:10])


def two_sided_shadow(Kf, Kb):
    """rational cycle whose word is: the Kb backward letters of 8 (chronological), the Kf forward
    letters of 8, one rise, C^r, 2^s 0^t landing near x_{-Kb}.  Returns (orbit, index of the
    point shadowing 8)."""
    y = 8; back = []
    for _ in range(Kb):
        y = 3 * y // 2 if y % 2 == 0 else ((3 * y + 1) // 4 if y % 4 == 1 else (3 * y - 1) // 4)
        back.append(y % 3)
    start = y
    x = 8; W = []
    for _ in range(Kf):
        W.append(x % 3); x = T(x)
    p = 1400 / 139
    r = 1
    while x * (2048 / 2187) ** r > 1e-6:
        r += 1
    r += 40
    tgt = math.log(start * 1.0000001)
    best = None
    for s_ in range(1, 20000):
        t = round((math.log(p + 1) + s_ * math.log(4 / 3) - tgt) / math.log(1.5))
        if t >= 1:
            v = (p + 1) * (4 / 3) ** s_ * (2 / 3) ** t - (2 / 3) ** t
            if start < v < start * (1 + 1e-3):
                best = (s_, t); break
    s_, t = best
    word = back[::-1] + W + [2] + [2, 2, 2, 2, 0, 0, 0] * r + [2] * s_ + [0] * t
    P, S, Q = 1, 0, 1
    for l in word:
        a = 1 if l == 0 else 2; sg = (0, -1, 1)[l]
        P, S, Q = P * 2 ** a, S * 2 ** a + sg * Q, Q * 3
    yv = Fraction(S, Q - P); orb = []
    for l in word:
        assert res3(yv) == l
        orb.append(yv); yv = T(yv)
    assert yv == orb[0]
    return orb, Kb


def section_A2():
    print('--- A2. R3-style scan on two-sided rational shadows of 8 (must not exclude the true M) ---')
    for Kf, Kb in ((300, 300), (600, 400)):
        orb, i8 = two_sided_shadow(Kf, Kb)
        L = len(orb)
        assert min(orb) > 1
        print('   shadow with %d forward / %d backward branches of 8: period %d, min %.4f, |y-8| = %.2e'
              % (Kf, Kb, L, float(min(orb)), abs(float(orb[i8] - 8))))
        for Nf, Nb in ((Kf, Kb), (Kf // 2, Kb), (Kf, Kb // 3)):
            Xf = orb[i8 + Nf]; Xb = orb[i8 - Nb]
            M_true = L - Nf - Nb
            logs = (log2_frac_iv(Xf), log2_frac_iv(Xb))
            first = None; M = 0
            while True:
                M += 1
                e = scan_excluded(None, None, M, logs)
                if e is None and M > 50:
                    break
                if e is not True and first is None:
                    first = M
            ex_true = scan_excluded(None, None, M_true, logs)
            report('two-sided shadow (%d,%d) windows (%d,%d): true M = %d not excluded' % (Kf, Kb, Nf, Nb, M_true),
                   ex_true is not True and (first is None or first <= M_true),
                   'first non-excluded M = %s, lemma on true M: %s' % (first, ex_true))


# ================================================================ B. R3 scan
def scan_excluded(Xf, Xb, M, logs=None):
    """True if the lemma rigorously excludes a middle of M steps, None if silent, False otherwise."""
    if logs is None:
        logs = (log2_frac_iv(Xf), log2_frac_iv(Xb))
    (flo, fhi), (blo, bhi) = logs
    c1lo, c1hi = L3LO - ONE, L3HI - ONE
    c2lo, c2hi = 2 * ONE - L3HI, 2 * ONE - L3LO
    Vlo2 = c2lo * flo + c1lo * blo - c1hi * c2hi * M  # scale 2^(2F); uses log2 Xb <= log2(Xb+1)
    V = Vlo2 / (1 << (2 * F)) - 1e-7
    if V < 1:
        return None
    Dlo = blo - fhi + M * L3LO; Dhi = bhi - flo + M * L3HI
    if (Dlo >> F) != (Dhi >> F):
        return False
    a = Dlo - ((Dlo >> F) << F); b = ((Dhi >> F) + 1 << F) - Dhi
    dist = min(a, b)
    if dist <= 0:
        return False
    return math.log2(dist) - F > math.log2(M) - V + 1e-7


def section_B():
    print('--- B. R3: independent rigorous scan ---')
    with open(os.path.join(HERE, 'data', 's8.end')) as f:
        Xf = int(f.readline()); Xb = int(f.readline())
    report('endpoint bit lengths', (Xf.bit_length(), Xb.bit_length()) == (651931, 678566))
    logs = (log2_iv(Xf), log2_iv(Xb))
    lf = logs[0][0] / ONE; lb = logs[1][0] / ONE
    c1, c2 = math.log2(1.5), math.log2(4 / 3)
    print('   log2 X_f = %.9f, log2 X_b = %.9f, V(0) = %.4f' % (lf, lb, c2 * lf + c1 * lb))
    first = None; bad = 0; mind = 1.0; M = 0
    while True:
        M += 1
        V = c2 * lf + c1 * lb - c1 * c2 * M
        if V < 3:
            break
        e = scan_excluded(None, None, M, logs)
        if e is not True:
            bad += 1
            if first is None:
                first = M
        elif first is None:
            Dlo = logs[1][0] - logs[0][1] + M * L3LO
            fr = (Dlo % ONE) / ONE
            mind = min(mind, fr, 1 - fr)
    print('   scanned M = 1..%d; first M not excluded %s; not excluded in range: %d; min dist before: %.3e'
          % (M - 1, first, bad, mind))
    report('R3 threshold M* = 2749325 (L >= 18749325)', first == 2749325)
    report('R3: 86 non-excluded M up to V >= 3', bad == 86, str(bad))
    report('README min distance 1.66e-8 (to the float accuracy ~2e-10 of closure_indep)', abs(mind - 1.661e-8) < 2e-10, '%.4e' % mind)
    report('V(M*) value', True, 'V(2749325) = %.3f, bound M 2^-V = %.4f'
           % (c2 * lf + c1 * lb - c1 * c2 * 2749325, 2749325 * 2 ** -(c2 * lf + c1 * lb - c1 * c2 * 2749325)))
    # what one would need from the dip-to-height-1 cost (consistency with shadows)
    print('   dip-to-1 cost lf/c1 + lb/c2 = %.1f (V(M) = 0 there)' % (lf / c1 + lb / c2))


# ================================================================ C. phases and words
def section_C(prefix):
    print('--- C. phases, mechanical 11-word, sample word statistics ---')
    D = os.path.join(HERE, 'data')
    if prefix:
        let = {'f': np.memmap(prefix + '.f.let', dtype=np.uint8, mode='r'),
               'b': np.memmap(prefix + '.b.let', dtype=np.uint8, mode='r')}
        bl = {d: np.memmap(prefix + '.%s.bl' % d, dtype=np.uint32, mode='r') for d in 'fb'}
        t2 = {d: np.memmap(prefix + '.%s.t2' % d, dtype=np.uint8, mode='r') for d in 'fb'}
        with open(prefix + '.f.end') as f:
            Xf = int(f.read())
        with open(prefix + '.b.end') as f:
            Xb = int(f.read())
    else:
        dt = np.dtype([('bl', '<u4'), ('top', '<f8'), ('low', '<u8'), ('s', 'i1')])
        fm = np.memmap(os.path.join(D, 's8.fmeta'), dtype=dt, mode='r')
        bm = np.memmap(os.path.join(D, 's8.bmeta'), dtype=dt, mode='r')
        let = {'f': np.memmap(os.path.join(D, 's8.fwd'), dtype=np.uint8, mode='r'),
               'b': np.memmap(os.path.join(D, 's8.bwd'), dtype=np.uint8, mode='r')}
        bl = {'f': fm['bl'], 'b': bm['bl']}
        t2 = {'f': (fm['top'] >= 1.5).astype(np.uint8), 'b': (bm['top'] >= 1.5).astype(np.uint8)}
        with open(os.path.join(D, 's8.end')) as f:
            Xf = int(f.readline()); Xb = int(f.readline())
    N = len(let['f'])
    c1f = (L3LO - ONE) / ONE
    C64 = ((L3LO - ONE) << 64) >> F   # frac(log2 3) * 2^64 (floor)
    out = {}
    for d, X, sgn in (('f', Xf, 1), ('b', Xb, -1)):
        a = np.where(np.asarray(let[d]) == 0, 1, 2).astype(np.int64)
        E = np.concatenate([[0], np.cumsum(a)])
        EN = int(E[-1])
        lx = log2_iv(X)[0]
        # forward: eps_N = log2 x_N - 3 - E_N + N log2 3 ; backward: eps'_N = log2 x_-N - 3 + E'_N - N log2 3
        epsN = Fraction(lx - 3 * ONE - sgn * (EN * ONE - N * L3LO), ONE)
        g = float(epsN)
        out[d] = g
        # phase_j = frac(g - sgn*j*c1) in 2^-64 units (j c1 computed exactly mod 1 up to j 2^-64)
        G64 = int((epsN % 1) * (1 << 64)) % (1 << 64)
        mism_bl = []; mism_bl_readme = 0; mism11 = []; margin_bl = 1.0; margin11 = 1.0
        CH = 1 << 20
        c1_64 = np.uint64(int(round(c1f * 2 ** 64)) % (1 << 64))
        c1_64 = np.uint64(C64)
        thr = np.uint64(C64)
        for s0 in range(0, N + 1, CH):
            j = np.arange(s0, min(N + 1, s0 + CH), dtype=np.uint64)
            with np.errstate(over='ignore'):
                ph = (np.uint64(G64) - j * c1_64) if sgn == 1 else (np.uint64(G64) + j * c1_64)
            phf = ph.astype(np.float64) / 2.0 ** 64
            jf = j.astype(np.float64)
            ip = np.rint((g - sgn * jf * c1f) - phf).astype(np.int64)    # floor(g - sgn j c1)
            Ej = E[s0:s0 + len(j)]
            pred = 3 + sgn * (Ej - j.astype(np.int64)) + ip          # floor(log2 x)
            blj = np.asarray(bl[d][s0:s0 + len(j)]).astype(np.int64)
            mm = np.nonzero(blj - 1 != pred)[0] + s0
            mism_bl += list(mm[:50]); mism_bl_readme += int(np.count_nonzero(blj != pred))
            w = np.asarray(t2[d][s0:s0 + len(j)]).astype(bool)
            mech = (ph >= thr) if sgn == 1 else (ph >= thr)
            m2 = np.nonzero(w != mech)[0] + s0
            mism11 += list(m2[:50])
            sel = j >= 2000
            if sel.any():
                dist = np.minimum(phf[sel], 1 - phf[sel])
                margin_bl = min(margin_bl, float(dist.min()))
                margin11 = min(margin11, float(np.abs(phf[sel] - C64 / 2 ** 64).min()))
        # exact check of the first 2000 positions with exact heights and exact eps_j
        x = 8; exact_bad = []; exact11 = []
        Ec = 0
        for jj in range(2000):
            if jj > 0:
                if sgn == 1:
                    Ec += 1 if x % 3 == 0 else 2; x = T(x)
                else:
                    x = 3 * x // 2 if x % 2 == 0 else ((3 * x + 1) // 4 if x % 4 == 1 else (3 * x - 1) // 4)
                    Ec += 1 if x % 3 == 0 else 2
            val = epsN + 3 + sgn * (Ec - jj * Fraction(L3LO, ONE))
            if math.floor(val) != x.bit_length() - 1:
                exact_bad.append(jj)
            ph_ex = val % 1
            if (ph_ex >= Fraction(L3LO - ONE, ONE)) != (x.bit_length() >= 2 and (x >> (x.bit_length() - 2)) == 3):
                exact11.append(jj)
            if bl[d][jj] != x.bit_length():
                exact_bad.append(('bl', jj))
        name = 'forward' if sgn == 1 else 'backward'
        print('   %s: gamma = %.25f; floor(log2 x_j) vs floor(3+gamma%sE_j%sj log2 3): mismatches %s;'
              ' j>=2000 margin %.3e; exact j<2000 mismatches %s'
              % (name, g, '+' if sgn == 1 else '-', '-' if sgn == 1 else '+', mism_bl[:10], margin_bl, exact_bad[:10]))
        print('   %s: 11-word vs mechanical word: mismatches at %s (exact for j<2000: %s); margin j>=2000 %.3e'
              % (name, mism11[:10], exact11[:10], margin11))
        print('   %s: README literal "binary length = floor(...)" mismatches: %d of %d' % (name, mism_bl_readme, N + 1))
        if sgn == 1:
            report('R12 gamma_+ digits', abs(g - 0.03578871383401722107550605) < 1e-15)
            report('R13 forward: bit length mechanical on whole range (floor log2 form)', mism_bl == [] and exact_bad == [])
            report('R13 forward: 11-word mechanical at every j <= N', mism11 == [] and exact11 == [])
        else:
            report('R12 gamma_- digits', abs(g - (-0.0151173192036689437887)) < 1e-15)
            report('R13 backward: 11-word differs exactly at j = 0, 1', [int(v) for v in mism11] == [0, 1]
                   and exact11 == [0, 1], str(mism11[:5]))
        report('%s margins dominate fixed-point error (< 1e-12)' % name, margin_bl > 1e-10 and margin11 > 1e-10)
        # R12 rigorous tail: first j with tail < 2^-100
        rise = np.asarray(let[d]) != 0
        hb = np.asarray(bl[d][:-1] if sgn == 1 else bl[d][1:]).astype(np.float64)
        term = np.where(rise, np.exp2(1 - np.minimum(hb, 1100)) / (3 * math.log(2)), 0.0)
        tail = np.cumsum(term[::-1])[::-1]
        j100 = int(np.nonzero(tail < 2.0 ** -100)[0][0])
        report('R12 %s tail < 2^-100 from j = %d' % (name, j100), j100 == (1194 if sgn == 1 else 1269))
        del a, E, term, tail, rise, hb
    # R14 sample statistics on the forward/backward words
    w = np.asarray(let['f']).astype(np.int64)
    cnt = np.bincount(w, minlength=3).tolist()
    report('R14 forward letter counts', cnt == [2668373, 2664793, 2666834], str(cnt))
    cb = np.bincount(np.asarray(let['b']), minlength=3).tolist()
    report('R14 backward letter counts', cb == [3998863, 1999486, 2001651], str(cb))

    def codes(n):
        c = np.zeros(len(w) - n + 1, dtype=np.int64)
        for t in range(n):
            c = c * 3 + w[t:len(w) - n + 1 + t]
        return c
    p = [len(np.unique(codes(n))) for n in (11, 12, 13)]
    report('R14 forward p(11..13) = 177147, 531440, 1583830', p == [177147, 531440, 1583830], str(p))
    c12 = codes(12); seen = np.zeros(3 ** 12, bool); seen[c12] = True
    miss = np.nonzero(~seen)[0]
    ms = [''.join(str((int(m) // 3 ** (11 - t)) % 3) for t in range(12)) for m in miss]
    report('R14 forward misses only 022110200022', ms == ['022110200022'], str(ms))
    del c12, seen
    c28 = codes(28); u28 = len(np.unique(c28)); del c28
    c29 = codes(29); u29 = len(np.unique(c29)); del c29
    report('R14 forward longest repeated factor = 28', u28 < N - 27 and u29 == N - 28)
    report('R14 repeat positions 5116188, 6588673', bool((w[5116188:5116216] == w[6588673:6588701]).all()))
    # runs
    chg = np.nonzero(np.diff(w) != 0)[0]
    runs = np.diff(np.concatenate([[-1], chg, [len(w) - 1]]))
    h = np.bincount(runs)[1:5].tolist()
    report('R14 forward longest run 16, histogram head 3554608, 1185095, 395749, 131282',
           int(runs.max()) == 16 and h == [3554608, 1185095, 395749, 131282], '%d %s, runs %d' % (runs.max(), h, len(runs)))
    rho = []
    for k in (10, 11, 12, 13, 14):
        ck = codes(k); hits = np.nonzero(ck == ck[0])[0]
        rho.append(int(hits[1]) if len(hits) > 1 else None); del ck
    report('R9/§1 prefix returns rho(10..13) = 11648, 354598, 354598, 568756; none for k = 14',
           rho == [11648, 354598, 354598, 568756, None], str(rho))
    del w, runs, chg


# ================================================================ D. small algebra
def section_D():
    print('--- D. small algebraic claims ---')
    report('R8 T(-n) = -T(n), |n| <= 2e5', all(T(-n) == -T(n) for n in range(-200000, 200001)))
    # R5 cylinder property: first k letters <-> class mod 3^k, k <= 6
    okc = True
    for k in range(1, 7):
        ws = {}
        for r in range(3 ** k):
            for n in (r, r + 3 ** k, r + 7 * 3 ** k):
                x = n; w = []
                for _ in range(k):
                    w.append(x % 3); x = T(x)
                ws.setdefault(r, set()).add(tuple(w))
        okc &= all(len(v) == 1 for v in ws.values()) and len({next(iter(v)) for v in ws.values()}) == 3 ** k
    report('cylinder property k <= 6', okc)
    # R6 transducer identity on random inputs, own implementation
    random.seed(11); okt = True
    for _ in range(200):
        n = random.randrange(1, 3 ** 30); j = random.randrange(0, 30)
        x = n; E = 0
        for _ in range(j):
            E += 1 if x % 3 == 0 else 2; x = T(x)
        r = n % 3 ** j; A = r
        for _ in range(j):
            A = T(A)
        okt &= (x == A + 2 ** E * (n // 3 ** j))
    report('R6 T^j(n) = T^j(n mod 3^j) + 2^E_j (n div 3^j)', okt)
    report('R6 zero input state after two digits of 8 is (15, 4)', T(T(8)) == 15)
    # R7 expansions mod 3^400 and 2^A_400 from the exact orbit
    K = 400; x = 8; tot = Fraction(0); E = 0; xs = []
    mod3 = 3 ** K; acc = 0; E = 0
    for i in range(K):
        r = x % 3; a = 1 if r == 0 else 2; s = (0, -1, 1)[r]; E += a
        acc = (acc - s * 3 ** i * pow(2, -E, mod3)) % mod3; x = T(x)
    report('R7 3-adic expansion of 8 mod 3^400', acc == 8)
    y = 8; Atot = 0; terms = []
    for i in range(1, K + 1):
        y = 3 * y // 2 if y % 2 == 0 else ((3 * y + 1) // 4 if y % 4 == 1 else (3 * y - 1) // 4)
        r = y % 3; terms.append((r, Atot)); Atot += 1 if r == 0 else 2
    mod2 = 2 ** Atot
    acc = sum((0, -1, 1)[r] * 2 ** A * pow(3, -i, mod2) for i, (r, A) in enumerate(terms, 1)) % mod2
    report('R7 2-adic expansion of 8 mod 2^A_400', acc == 8)
    # R9 drift on the two cycles
    l3 = (L3LO + L3HI) / 2 / ONE
    for c0, val in ((4, -0.0751875), (44, 0.0195500)):
        cyc = cycle_from(c0); E = sum(1 if v % 3 == 0 else 2 for v in cyc)
        dr = len(cyc) * l3 - E
        report('R9 drift on cycle through %d = %.7f' % (c0, dr), abs(dr - val) < 6e-8)
    # R9 run bound arithmetic: k <= 1.96 + 0.1532 L from x+1 <= 2^(3.11 + c1 c2 L) and x >= 3^k - 1
    c1, c2 = math.log2(1.5), math.log2(4 / 3)
    p_cross = (3 + c1 * 100 - math.log2(9))
    okb = all((3.0995 + c1 * c2 * L) / math.log2(3) + 1e-6 <= 1.96 + 0.1532 * L for L in range(1, 10 ** 6, 997))
    okb311 = all((3.11 + c1 * c2 * L) / math.log2(3) <= 1.96 + 0.1532 * L for L in range(92, 200))
    print('   note: with the README constant 3.11 the bound 1.96 + 0.1532 L holds for all L >= 92: %s (needs 1.963)' % okb311)
    exact_const = (math.log2(9) - c2 * math.log2(9 / 8)) if False else None
    report('R9 run-bound arithmetic for L >= 92', okb,
           'crossing value 3.0993: (log2 9 + c2(c1 L - log2 9 + 3)) - c1c2 L = %.4f'
           % (math.log2(9) + c2 * (3 - math.log2(9))))
    # known cycles: max run length within the bound
    for c0 in (4, 44):
        cyc = cycle_from(c0); w = [v % 3 for v in cyc] * 3
        mx = max(len(list(g)) for _, g in itertools.groupby(w))
        report('R9 run bound holds on cycle through %d (max run %d <= %.2f)' % (c0, min(mx, len(cyc)), 1.96 + 0.1532 * len(cyc)),
               min(mx, len(cyc)) <= 1.96 + 0.1532 * len(cyc))
    # R11 potential no-go: x = 0 mod 3m gives T(x) = 0 mod m and T(x) = 2x/3
    okp = all(T(3 * m * t) % m == 0 and T(3 * m * t) * 3 == 2 * (3 * m * t)
              for m in (1, 2, 4, 6, 9, 10, 12, 35, 72) for t in range(1, 500))
    report('R11 potential no-go identity', okp)
    # continued fraction of alpha = 2 - log2 3, exact interval
    lo = Fraction(2 * ONE - L3HI, ONE); hi = Fraction(2 * ONE - L3LO, ONE)
    cf = []; a, b = lo, hi
    for _ in range(14):
        if math.floor(a) != math.floor(b):
            break
        k = math.floor(a); cf.append(k)
        a, b = 1 / (b - k), 1 / (a - k)
    q0, q1 = 0, 1; dens = []
    for k in cf[1:]:
        q0, q1 = q1, k * q1 + q0; dens.append(q1)
    report('CF of alpha starts [0;2,2,2,3,1,5,2,23,2,2,1,1,55]', cf[:14] == [0, 2, 2, 2, 3, 1, 5, 2, 23, 2, 2, 1, 1, 55], str(cf))
    report('convergent denominators 1(trivial),2,5,12,41,53,306,665,15601', dens[:8] == [2, 5, 12, 41, 53, 306, 665, 15601], str(dens[:9]))


if __name__ == '__main__':
    prefix = sys.argv[1] if len(sys.argv) > 1 else None
    section_D()
    section_A()
    section_A2()
    section_B()
    section_C(prefix)
    print('REFEREE CHECK: %s' % ('ALL PASS' if not FAIL else 'FAILURES: ' + '; '.join(FAIL)))
    sys.exit(1 if FAIL else 0)
