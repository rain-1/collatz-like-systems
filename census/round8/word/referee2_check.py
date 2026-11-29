"""REFEREE 2 independent check for census/round8/word.  Written from scratch; imports nothing
from the author's scripts or from referee1_check.py.

Run with the numpy venv:
    ulimit -v 4000000; nice /home/riv/Code/collatz/census/round4/wpotential/.venv/bin/python referee2_check.py
Flags:
    --mutate   break the phase-closure lemma (drop the -c1 c2 M term of V); the lemma tests
               MUST then fail (exit 1 means the mutation went undetected)
    --nodata   skip everything that reads data/
Exit 0 iff every check passes.

Arithmetic: logarithms are my own fixed-point atanh series (P = 420 bits), not Decimal, not
mpmath.  Orbit samples are recomputed in Python from 8 (prefix) and from the endpoints in
data/s8.end walked back/forward (suffix).  Large files are streamed / memory-mapped.
"""
import sys, os, math, random, itertools
sys.set_int_max_str_digits(0)
HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, 'data')
MUTATE = '--mutate' in sys.argv
NODATA = '--nodata' in sys.argv
FAIL = []


def check(cond, msg):
    print(('  ok   ' if cond else '  FAIL ') + msg)
    if not cond:
        FAIL.append(msg)


# ------------------------------------------------------------------ the map
def T(x):                       # integers (any sign)
    q, r = divmod(x, 3)
    return 2 * q if r == 0 else (4 * q + 1 if r == 1 else 4 * q + 3)


def Ti(y):                      # inverse on integers
    if y % 2 == 0:
        return 3 * y // 2
    return (3 * y + 1) // 4 if y % 4 == 1 else (3 * y - 1) // 4


A_OF = (1, 2, 2)
S_OF = (0, -1, 1)

# ------------------------------------------------------------------ fixed-point logs
P = 420
ONE = 1 << P


def atanh_fp(num, den):
    """atanh(num/den) * 2^P, 0 <= num/den <= 1/3, error < 300 ulp."""
    z = (num << P) // den
    z2 = (z * z) >> P
    s, t, k = 0, z, 0
    while t:
        s += t // (2 * k + 1)
        t = (t * z2) >> P
        k += 1
    return s


LN2 = 2 * atanh_fp(1, 3)
LN3 = LN2 + 2 * atanh_fp(1, 5)           # ln 3 = ln 2 + ln(3/2)
L3 = (LN3 << P) // LN2                    # log2 3
ERR = 1 << 40                             # declared absolute error bound (ulps) of every log2 below


from functools import lru_cache


@lru_cache(maxsize=400000)
def log2_int(n):
    """log2 n * 2^P for a positive integer (top 440 bits are used; error << ERR ulp)."""
    k = n.bit_length()
    if k > 440:
        m = n >> (k - 440); e = k - 440
    else:
        m = n; e = 0
    b = m.bit_length() - 1                # m in [2^b, 2^(b+1))
    lo = 1 << b
    lnu = 2 * atanh_fp(m - lo, m + lo)    # ln(m/2^b), (m-lo)/(m+lo) <= 1/3
    return ((b + e) << P) + (lnu << P) // LN2


def log2_q(num, den):
    return log2_int(num) - log2_int(den)


def frac_dist(f):
    f %= ONE
    return min(f, ONE - f)


# self-consistency of the log routine against a different precision and against math.log2
def selftest_logs():
    print('[logs]')
    check(abs(L3 / ONE - math.log2(3)) < 1e-15, 'log2 3 = %.17f' % (L3 / ONE))
    for n in (3, 5, 7, 10 ** 30 + 7, 3 ** 500, 2 ** 1000 + 1):
        check(abs(log2_int(n) / ONE - math.log2(n)) < 1e-12 * max(1, math.log2(n)), 'log2(%s...) vs float' % str(n)[:12])
    # exact identity check: log2(3^k) = k log2 3 to within ERR*k
    k = 1000
    check(abs(log2_int(3 ** k) - k * L3) < k * ERR, 'log2(3^1000) = 1000 log2 3 within error budget')
    check(abs(log2_int(2 ** 77 * 3 ** 5) - (77 * ONE + 5 * L3)) < 10 * ERR, 'log2(2^77 3^5)')


SIB = []
C1 = L3 - ONE
C2 = 2 * ONE - L3
C1C2 = (C1 * C2) >> P


# ------------------------------------------------------------------ part A: map facts
def part_A():
    print('[A] map facts')
    check(all(Ti(T(n)) == n and T(Ti(n)) == n for n in range(-100000, 100001)), 'T^{-1} T = T T^{-1} = id on |n| <= 1e5')
    check(all(T(-n) == -T(n) for n in range(0, 100001)), 'T(-n) = -T(n) for 0 <= n <= 1e5 (R8)')
    cyc = {}
    for s in (1, 2, 4, 44):
        c = [s]
        while T(c[-1]) != s:
            c.append(T(c[-1]))
        cyc[s] = c
    check([len(cyc[s]) for s in (1, 2, 4, 44)] == [1, 2, 5, 12], 'cycles (1), (2 3), (4 5 7 9 6), 12-cycle through 44')
    check(sorted(cyc[1] + cyc[2] + cyc[4]) == list(range(1, 8)) + [9] and 8 not in cyc[44],
          '1..7 lie on the three small cycles, so every point of the orbit of 8 is >= 8')
    return cyc


# ------------------------------------------------------------------ part B: phase-closure lemma
def V_fp(ly0, lyM1, M):
    v = ((C2 * ly0 + C1 * lyM1) >> P)
    if not MUTATE:
        v -= M * C1C2
    return v


def lemma_segment(pts, den):
    """pts: integer numerators of a T-orbit segment y_q = pts[q]/den, all y_q >= 1.
    Checks every inequality of the proof of R2; returns (applicable, ok, slack)."""
    M = len(pts) - 1
    lg = [log2_q(n, den) for n in pts]
    D = lg[-1] - lg[0] + M * L3
    sum_eta = 0
    for q in range(M):
        r = (pts[q] * pow(den, -1, 3)) % 3
        eta = lg[q + 1] - lg[q] - A_OF[r] * ONE + L3
        sum_eta += abs(eta)
    V = V_fp(lg[0], log2_q(pts[-1] + den, den), M)
    Vf = V / ONE
    ok = True
    # (a) D - E = sum eta, so dist(D, Z) <= sum |eta|
    ok &= frac_dist(D) <= sum_eta + (M + 2) * 4 * ERR
    # (b) height bound y_q >= 2^V - 1 for every q
    # y_q >= 2^V - 1  <=>  log2(y_q + 1) >= V   (fixed point, error budget ERR per log)
    ok &= all(log2_q(n + den, den) >= V - 8 * ERR for n in pts)
    # (c) sum |eta| <= M 2^-V  (the conclusion's error budget)
    applicable = Vf >= 1
    if applicable:
        bound = M * 2.0 ** (-Vf)
        ok &= sum_eta / ONE <= bound * (1 + 1e-9) + 1e-60
        slack = bound / max(sum_eta / ONE, 1e-300)
    else:
        slack = None
    return applicable, ok, slack


def rational_cycle(word):
    """fixed point (numerator list over a common denominator) of the composite branch map."""
    L = len(word)
    E = sum(A_OF[r] for r in word)
    # composite x -> (2^E x + S)/3^L
    num_a, S, p3 = 1, 0, 1              # x -> (num_a x + S)/3^k, p3 = 3^k
    for r in word:
        num_a, S = num_a << A_OF[r], (S << A_OF[r]) + S_OF[r] * p3
        p3 *= 3
    den = p3 - (1 << E)
    n0 = S
    if den < 0:
        den, n0 = -den, -n0
    g = math.gcd(n0, den)
    n0 //= g; den //= g
    pts = [n0]
    for r in word:
        n = pts[-1]
        if (n * pow(den, -1, 3)) % 3 != r:
            return None, None
        pts.append({0: 2 * n // 3, 1: (4 * n - den) // 3, 2: (4 * n + den) // 3}[r])
        assert pts[-1] * 3 == {0: 2 * n, 1: 4 * n - den, 2: 4 * n + den}[r]
    if pts[-1] != pts[0]:
        return None, None
    return pts[:-1], den


def excluded_by_lemma(lf, lb1, lxb, M):
    """R3-style test with endpoint logs: True if the lemma excludes a middle of M steps."""
    V = V_fp(lf, lb1, M) / ONE
    if V < 1:
        return False
    d = frac_dist(lxb - lf + M * L3) - 4 * (M + 2) * ERR
    if d <= 0:
        return False
    return math.log2(d) - P > math.log2(M) - V + 1e-7


def part_B(cyc):
    print('[B] phase-closure lemma R2: every proof step on cycles, sibling maps, integer segments, a shadow of 8')
    n_app = n_seg = 0; bad = []; min_slack = float('inf')

    def run_cycle(pts, den, label, maxlen=None, step=1):
        nonlocal n_app, n_seg, min_slack
        L = len(pts)
        ext = pts * 4
        for s0 in range(0, L, step):
            for M in range(1, (maxlen or 3 * L) + 1, step):
                seg = ext[s0:s0 + M + 1]
                if len(seg) < M + 1:
                    break
                app, ok, sl = lemma_segment(seg, den)
                n_seg += 1; n_app += app
                if not ok:
                    bad.append((label, s0, M))
                if sl is not None:
                    min_slack = min(min_slack, sl)

    for s in (1, 2, 4, 44):
        run_cycle(cyc[s], 1, 'cycle%d' % s)
    # sibling maps: positive rational cycles, words of length <= 7
    nsib = 0; sib = []
    for L in range(1, 8):
        for w in itertools.product(range(3), repeat=L):
            rots = [w[i:] + w[:i] for i in range(L)]
            if w != min(rots) or len(set(rots)) < L:
                continue
            pts, den = rational_cycle(list(w))
            if pts is None or min(pts) < den:          # need all heights >= 1
                continue
            nsib += 1; sib.append((pts, den, ''.join(map(str, w))))
            run_cycle(pts, den, 'sib' + ''.join(map(str, w)), maxlen=2 * L)
    # random integer segments (not cycles)
    random.seed(20261129)
    for _ in range(300):
        x = random.randrange(8, 10 ** random.randrange(2, 40))
        seg = [x]
        for _ in range(random.randrange(1, 120)):
            seg.append(T(seg[-1]))
        app, ok, sl = lemma_segment(seg, 1)
        n_seg += 1; n_app += app
        if not ok:
            bad.append(('int', x, len(seg)))
        if sl is not None:
            min_slack = min(min_slack, sl)
    SIB.extend(sib)
    print('  %d sibling-map positive rational cycles (length <= 7); %d segments, %d with V >= 1; min slack %.3f'
          % (nsib, n_seg, n_app, min_slack))
    if MUTATE:
        check(len(bad) > 0, 'MUTATION (V without -c1c2 M) is detected: %d failing segments' % len(bad))
    else:
        check(not bad, 'all proof steps hold on every segment (failures: %s)' % bad[:5])
        check(min_slack >= 1.0, 'conclusion never tight beyond the constant (min slack %.3f)' % min_slack)
    return sib


# ------------------------------------------------------------------ own shadow of 8
def own_shadow(prefix_len, eta=0.02):
    """A positive rational cycle whose first prefix_len branches are those of 8 and which stays
    >= 8: greedy real walk back down to (8, 8 + eta*(small)), then exact fixed point."""
    W = []; x = 8
    for _ in range(prefix_len):
        W.append(x % 3); x = T(x)
    rng = random.Random(prefix_len)
    for shrink in (2, 4, 8, 16, 32, 64) * 3:
        v = float(x); tail = []
        lo, hi = 8 + eta / (2 * shrink), 8 + eta / shrink
        steps = 0
        while not (lo < v < hi):
            can_fall = 2 * v / 3 >= 8
            if can_fall and (v > 64 or rng.random() < 0.5):
                tail.append(0); v = 2 * v / 3
            else:
                tail.append(2); v = (4 * v + 1) / 3
            steps += 1
            if steps > 400000:
                break
        if steps > 400000:
            continue
        pts, den = rational_cycle(W + tail)
        if pts is None:
            continue
        if all(n >= 8 * den for n in pts) and pts[0] > 8 * den and (pts[0] - 8 * den) * 100 < den:
            return pts, den, len(W)
    raise RuntimeError('own shadow failed')


def part_C(cyc):
    print('[C] R3-style scans on cycles and shadows: the true middle length must never be excluded')
    worst = []
    tested = nonsilent = 0

    def splits(pts, den, label, step=1, also_full=False):
        nonlocal tested, nonsilent
        L = len(pts)
        lg = [log2_q(n, den) for n in pts]
        lg1 = [log2_q(n + den, den) for n in pts]
        for s0 in range(0, L, step):
            for Nf in range(0, L, step):
                for Nb in range(0, L - Nf, step):
                    M = L - Nf - Nb
                    if M < 1:
                        continue
                    i, k = (s0 + Nf) % L, (s0 - Nb) % L
                    tested += 1
                    nonsilent += V_fp(lg[i], lg1[k], M) >= ONE
                    if excluded_by_lemma(lg[i], lg1[k], lg[k], M):
                        worst.append((label, s0, Nf, Nb, M))

    for s in (1, 2, 4, 44):
        splits(cyc[s], 1, 'cycle%d' % s)
    for pts, den, w in SIB[::3]:
        splits(pts, den, 'sib' + w)
    # full R3-type scan on 4 and 44 with symmetric windows: report what is excluded
    for s in (4, 44):
        c = cyc[s]; L = len(c)
        for N in range(0, (L - 1) // 2 + 1):
            Xf, Xb = c[N % L], c[(-N) % L]
            exc = [M for M in range(1, 60) if excluded_by_lemma(log2_int(Xf), log2_int(Xb + 1), log2_int(Xb), M)]
            true_M = L - 2 * N
            check(true_M not in exc, 'cycle through %d, windows N=%d: true middle M=%d not excluded (excluded M<60: %d values)'
                  % (s, N, true_M, len(exc)))
    sh = []
    for pl in (300, 900):
        pts, den, wl = own_shadow(pl)
        sh.append(len(pts))
        # follows 8 on the prefix, from above
        x = 8; okf = True
        for j in range(wl):
            okf &= (0 < pts[j] - x * den) and (pts[j] - x * den) * 800 < x * den and (pts[j] * pow(den, -1, 3)) % 3 == x % 3
            x = T(x)
        check(okf, 'own shadow (prefix %d, period %d, den %d bits): min in (8, 8.01), all heights >= 8, same letters as 8 on the prefix, 0 < (T^j y - T^j 8)/T^j 8 < 1/800'
              % (pl, len(pts), den.bit_length()))
        splits(pts, den, 'shadow%d' % pl, step=max(1, len(pts) // 23))
        # data-like split: both windows inside the copied part of 8
        lg = lambda n: log2_q(n, den)
        for Nf in (pl // 3, pl - 1):
            for Nb in (1, 3, 10):
                M = len(pts) - Nf - Nb
                tested += 1
                if excluded_by_lemma(lg(pts[Nf]), lg(pts[-Nb] + den), lg(pts[-Nb]), M):
                    worst.append(('shadow-data', pl, Nf, Nb, M))
    print('  shadows of periods %s; %d (cycle, split) tests, %d not silent' % (sh, tested, nonsilent))
    if MUTATE:
        print('  (mutated V: excluded true periods: %d)' % len(worst))
    else:
        check(not worst, 'no true period excluded on cycles 1, 2, 4, 44, a third of the sibling cycles, and own shadows (%s)' % worst[:4])
    return worst


# ------------------------------------------------------------------ part D: R5-R7, R9, R11 small checks
def part_D(cyc):
    print('[D] R5-R7, R9, R11')
    # cylinder property, k <= 8 exhaustive
    okc = True
    for k in range(1, 9):
        seen = set()
        for r in range(3 ** k):
            x = r + 3 ** k * 7; w = []
            y = r; w2 = []
            for _ in range(k):
                w.append(x % 3); x = T(x); w2.append(y % 3); y = T(y)
            okc &= (w == w2); seen.add(tuple(w))
        okc &= len(seen) == 3 ** k
    check(okc, 'forward words of length k <-> classes mod 3^k (k <= 8)')
    # backward 2-adic cylinder: backward words of weight E classify classes mod 2^E (sample)
    okb = True
    for E in range(1, 13):
        seen = {}
        for r in range(1, 2 ** E + 1):
            y = r; w = []; F = 0
            while F < E:
                y = Ti(y); w.append(y % 3); F += A_OF[w[-1]]
            if F == E:
                seen.setdefault(tuple(w), set()).add(r % 2 ** E)
        okb &= all(len(v) == 1 for v in seen.values())
    check(okb, 'backward words of weight exactly E determine the class mod 2^E (E <= 12)')
    # transducer form R6
    random.seed(5); okt = True
    for _ in range(200):
        n = random.randrange(1, 3 ** 30)
        y = n; E = 0
        for j in range(30):
            Aj = n % 3 ** j
            for _ in range(j):
                Aj = T(Aj)
            okt &= (y == Aj + (1 << E) * (n // 3 ** j))
            E += A_OF[y % 3]; y = T(y)
    check(okt, 'T^j(n) = T^j(n mod 3^j) + 2^E_j (n div 3^j) (200 random n, j < 30)')
    # zero input = T: for n = 8 = 22_3, states (A_j, E_j) for j >= 2 follow A -> T(A)
    A2 = T(T(8 % 9))
    check(A2 == 15 and T(T(8)) == 15, 'state after two digits of 8 is A_2 = 15 = T^2(8)')
    # R7 expansions mod 3^K and 2^F_K, own implementation, K = 3000
    K = 3000
    x = 8; E = 0; s3 = 0; mod3 = 3 ** K
    for i in range(K):
        r = x % 3; E += A_OF[r]
        s3 = (s3 - S_OF[r] * pow(3, i, mod3) * pow(2, -E, mod3)) % mod3
        x = T(x)
    check(s3 == 8 % mod3, '8 = -sum s(w_i) 3^i 2^-E_{i+1} mod 3^3000')
    y = 8; F = 0; terms = []
    for i in range(1, K + 1):
        y = Ti(y); b = y % 3
        terms.append((S_OF[b], F, i)); F += A_OF[b]
    mod2 = 1 << F
    s2 = sum(s * (1 << Fi) * pow(3, -i, mod2) for s, Fi, i in terms) % mod2
    check(s2 == 8 % mod2, '8 = sum s(b_i) 2^F_{i-1} 3^-i mod 2^F_3000')
    # R9: run bound constant and the two-curve crossing, by brute force over p for several L
    c1, c2 = C1 / ONE, C2 / ONE
    K9 = c1 * math.log2(9) + 3 * c2
    check(abs(K9 - 3.0994) < 1e-4, 'K = c1 log2 9 + 3 c2 = %.6f' % K9)
    okx = True
    for L in (1, 5, 12, 92, 1000, 77777):
        best = max(min(math.log2(9) + c2 * p, 3 + c1 * (L - p)) for p in range(L + 1))
        okx &= best <= K9 + c1 * c2 * L + 1e-9
    check(okx, 'max_p min(log2 9 + c2 p, 3 + c1 (L-p)) <= K + c1c2 L (brute force)')
    # integer k bound for every L <= 2e5: largest integer k with 3^k <= 2^(K + c1c2 L) + 1
    okk = True
    for L in range(1, 200001):
        e = K9 + c1 * c2 * L
        kmax = math.floor(math.log(2 ** e + 1, 3) + 1e-12) if e < 1000 else math.floor(e / math.log2(3) + 1e-12)
        if kmax > 1.96 + 0.1532 * L:
            okk = False; print('   R9 fails at L =', L); break
    check(okk, 'k <= 1.96 + 0.1532 L for all L <= 2e5 (and the slope/intercept margins %.6f < 1.96, %.7f < 0.1532 cover larger L)'
          % (K9 / math.log2(3), c1 * c2 / math.log2(3)))
    Lmin = next(L for L in range(1, 500) if math.log(2 ** (K9 + c1 * c2 * L) + 1, 3) >= 16)
    check(Lmin == 92, 'a run of 16 forces L >= %d' % Lmin)
    # run length k at x forces x >= 3^k - 1 : exhaustive for x < 3^9
    okr = True
    for x in range(2, 3 ** 9):
        c = {0: 0, 1: 1, 2: -1}[x % 3]; k = 0; y = x
        while y % 3 == x % 3 and k < 30:
            y = T(y); k += 1
        okr &= x >= 3 ** k - 1
    check(okr, 'maximal run of k equal letters starting at x needs x >= 3^k - 1 (x < 3^9)')
    # drift on the cycles: eps_{j+L} - eps_j = L log2 3 - E_L
    for s, want in ((4, -0.0751875), (44, 0.0195500)):
        c = cyc[s]; L = len(c); E = sum(A_OF[v % 3] for v in c)
        check(abs((L * L3 - E * ONE) / ONE - want) < 5e-7 and L * L3 != E * ONE, 'drift on cycle %d = %.7f' % (s, (L * L3 - E * ONE) / ONE))
    # R11: x = 0 mod 3m  =>  T(x) = 2x/3 = 0 mod m
    check(all(T(3 * m * t) == 2 * m * t and T(3 * m * t) % m == 0 for m in range(1, 60) for t in range(1, 60)), 'R11 one-liner')
    # continued fraction of alpha and convergent denominators
    a = (2 * ONE - L3); cf = []; num, den = a, ONE
    for _ in range(14):
        q, r = divmod(den, num); cf.append(q); den, num = num, r
    check(cf[:13] == [2, 2, 2, 3, 1, 5, 2, 23, 2, 2, 1, 1, 55], 'alpha = [0; %s]' % cf[:13])


# ------------------------------------------------------------------ data parts
def meta_reader(path):
    import numpy as np
    dt = np.dtype([('bl', '<u4'), ('top', '<f8'), ('low', '<u8'), ('s', 'i1')])
    return np.memmap(path, dtype=dt, mode='r')


def part_E():
    """orbit samples recomputed in Python; R1 on the sampled windows; endpoint consistency."""
    import numpy as np
    print('[E] orbit data: independent recomputation of prefix (from 8) and suffix (from the endpoints)')
    fw = np.memmap(os.path.join(DATA, 's8.fwd'), dtype=np.uint8, mode='r')
    bw = np.memmap(os.path.join(DATA, 's8.bwd'), dtype=np.uint8, mode='r')
    fm = meta_reader(os.path.join(DATA, 's8.fmeta')); bm = meta_reader(os.path.join(DATA, 's8.bmeta'))
    N = len(fw)
    check(N == 8000000 and len(bw) == N and len(fm) == N + 1 and len(bm) == N + 1, 'file sizes, N = %d' % N)
    with open(os.path.join(DATA, 's8.end')) as f:
        Xf = int(f.readline()); Xb = int(f.readline())
    MASK = (1 << 64) - 1
    PFX = 150000
    # forward prefix
    x = 8; okp = True; keys = set(); collide = 0
    fl = np.asarray(fw[:PFX]); fbl = np.asarray(fm['bl'][:PFX + 1]); flo = np.asarray(fm['low'][:PFX + 1])
    for j in range(PFX):
        okp &= (fl[j] == x % 3) and (fbl[j] == x.bit_length()) and (int(flo[j]) == x & MASK)
        kk = (x.bit_length(), x % ((1 << 89) - 1))
        collide += kk in keys; keys.add(kk)
        x = T(x)
    y = 8; bl_ = np.asarray(bw[:PFX]); bbl = np.asarray(bm['bl'][:PFX + 1]); blo = np.asarray(bm['low'][:PFX + 1])
    for j in range(1, PFX + 1):
        y = Ti(y)
        okp &= (bl_[j - 1] == y % 3) and (bbl[j] == y.bit_length()) and (int(blo[j]) == y & MASK)
        kk = (y.bit_length(), y % ((1 << 89) - 1))
        collide += kk in keys; keys.add(kk)
    check(okp, 'letters, bit lengths, low 64 bits agree with data for j <= %d both ways' % PFX)
    check(collide == 0, 'x_-%d..x_%d pairwise distinct (key: bit length, x mod 2^89-1): %d collisions' % (PFX, PFX - 1, collide))
    # suffix: walk back from X_f, forward from X_b
    SFX = 25000
    y = Xf; oks = (fm['bl'][N] == Xf.bit_length()) and int(fm['low'][N]) == Xf & MASK
    seg = np.asarray(fw[N - SFX:]); sbl = np.asarray(fm['bl'][N - SFX:N]); slo = np.asarray(fm['low'][N - SFX:N])
    for i in range(SFX):
        y = Ti(y); j = N - 1 - i
        oks &= (seg[j - (N - SFX)] == y % 3) and sbl[j - (N - SFX)] == y.bit_length() and int(slo[j - (N - SFX)]) == y & MASK
    z = Xb; oks &= (bm['bl'][N] == Xb.bit_length()) and int(bm['low'][N]) == Xb & MASK
    segb = np.asarray(bw[N - SFX:]); sbbl = np.asarray(bm['bl'][N - SFX:N])
    for i in range(SFX):
        letter = z % 3            # letter of x_-(N-i) is b_{N-i}
        oks &= (segb[N - 1 - i - (N - SFX)] == letter)
        z = T(z)
        oks &= sbbl[N - 1 - i - (N - SFX)] == z.bit_length()
    check(oks, 'endpoints in s8.end consistent with the last %d letters and meta records each way' % SFX)
    check(all(fm['s'][::99991] == 1) and all(bm['s'][::99991] == 1), 'sampled signs positive')
    return fw, bw, fm, bm, Xf, Xb, N


def part_F(Xf, Xb):
    print('[F] R3: my own rigorous scan (fixed-point atanh logs, log2 X_b used for log2(X_b + 1), safe side)')
    lf, lxb = log2_int(Xf), log2_int(Xb)
    lb1 = lxb                                  # <= log2(Xb+1): V only gets smaller (safe)
    V0 = ((C2 * lf + C1 * lb1) >> P) / ONE
    print('  log2 X_f = %.6f, log2 X_b = %.6f, V(0) = %.3f' % (lf / ONE, lxb / ONE, V0))
    D0 = lxb - lf
    f = D0 % ONE
    first = None; notexc = []; border = 0; mind = (ONE, 0)
    Vbase = (C2 * lf + C1 * lb1) >> P
    M = 0
    while True:
        M += 1
        f = (f + L3) % ONE
        V = (Vbase - M * C1C2) / ONE - 1e-7
        if V < 3:
            break
        d = min(f, ONE - f) - 4 * (M + 2) * ERR
        if first is None and d < mind[0]:
            mind = (d, M)
        exc = False
        if d > 0 and V >= 1:
            gap = (math.log2(d) - P) - (math.log2(M) - V)
            if abs(gap) < 1e-6:
                border += 1
            exc = gap > 1e-6
        if not exc:
            notexc.append(M)
            if first is None:
                first = M
    print('  scanned M = 1..%d; first not excluded M* = %s; not excluded while V >= 3: %d; borderline: %d'
          % (M - 1, first, len(notexc), border))
    check(first == 2749325, 'M* = 2,749,325, so L >= 18,749,325 (given R1)')
    check(len(notexc) == 86, 'exactly 86 non-excluded M with V >= 3')
    check(border == 0, 'no comparison within 1e-6 of the threshold (float log comparison is safe)')
    check(1.6515e-8 < mind[0] / ONE < 1.6525e-8 and mind[1] == 336290, 'min dist(D(M),Z) over M < M*: %.5e at M = %d' % (mind[0] / ONE, mind[1]))
    M0 = (lf / ONE) / (C1 / ONE) + (lxb / ONE) / (C2 / ONE)
    print('  V(M) = 0 at M0 = %.1f (cost of a dip to height 1); a shadow copying +-N of 8 and dipping to ~8 needs M >= %.1f > M*'
          % (M0, M0 - 3 / (C1 / ONE) - 3 / (C2 / ONE)))
    return lf, lxb


def part_G(fw, bw, fm, bm, Xf, Xb, N, lf, lxb):
    import numpy as np
    print('[G] R12/R13: gamma_+-, tail bounds, 11-word, floor(log2 x_j), 4-bit coding (all j, exact phases)')
    a = np.where(np.asarray(fw) == 0, 1, 2).astype(np.int64)
    EN = int(a.sum())
    ab = np.where(np.asarray(bw) == 0, 1, 2).astype(np.int64)
    FN = int(ab.sum())
    gp = lf - 3 * ONE - EN * ONE + N * L3
    gm = lxb - 3 * ONE + FN * ONE - N * L3
    sgp = '%.22f' % (gp / ONE);
    dgp = str((gp * 10 ** 26) >> P); dgm = str(((-gm) * 10 ** 26) >> P)
    check(dgp.startswith('357887138340172210755060'), 'gamma_+ = 0.0%s...' % dgp[:24])
    check(dgm.startswith('151173192036689437887'), 'gamma_- = -0.0%s...' % dgm[:22])
    # tail bounds sum_{i>=j, rise} 2^(1-bl_i)/(3 ln 2), exact prefix via own orbit
    for name, letters, meta, start, want in (('fwd', fw, fm, 0, 1194), ('bwd', bw, bm, 1, 1269)):
        bl = np.asarray(meta['bl'][:200001]).astype(np.int64)
        minbl_rest = int(np.min(meta['bl'][200000:]))
        let = np.asarray(letters[:200000])
        terms = []
        for i in range(200000):
            rise = let[i] != 0
            h = bl[i] if name == 'fwd' else bl[i + 1]      # backward: step from x_-(i+1)
            terms.append(2.0 ** (1 - min(int(h), 1100)) / (3 * math.log(2)) if rise else 0.0)
        rest = N * 2.0 ** (1 - min(minbl_rest, 1100))
        tail = [0.0] * 200001; tail[200000] = rest
        for i in range(199999, -1, -1):
            tail[i] = tail[i + 1] + terms[i]
        jt = next(j for j in range(200001) if tail[j] < 2.0 ** -100)
        check(jt <= want, '%s: rigorous tail < 2^-100 from j = %d (claimed %d)' % (name, jt, want))
    # exact top bits: compare meta top double against exact recomputation on the prefix
    PF = 3000
    x = 8; okt = True
    top = np.asarray(fm['top'][:PF])
    for j in range(PF):
        bl = x.bit_length()
        t60 = x >> (bl - 60) if bl > 60 else x << (60 - bl)
        okt &= abs(top[j] - t60 / 2 ** 59) <= 2 ** -52
        x = T(x)
    check(okt, 'meta "top" equals the 60-bit top / 2^59 (to 1 ulp) for j < %d' % PF)
    # boundary ambiguity of the double 'top': a misclassification needs top == boundary exactly
    bnds = [1 + k / 8 for k in range(1, 9)]
    amb = 0
    for c in range(0, N + 1, 1 << 21):
        for mm in (fm, bm):
            t = np.asarray(mm['top'][c:c + (1 << 21)]); bl = np.asarray(mm['bl'][c:c + (1 << 21)])
            amb += int((np.isin(t, bnds) & (bl > 53)).sum())     # bl <= 53: the double is exact
    check(amb == 0, 'no meta top of an x_j with > 53 bits equals a bin boundary 1 + k/8 (so double rounding cannot flip a 4-bit prefix)')
    # ideal phases at 2^-64 resolution in numpy uint64 (wraps mod 2^64), with exact high-precision
    # intercept; the error over N steps is < N * 2^-64 < 5e-13.
    S64 = 64
    af = (2 * ONE - L3) >> (P - S64)
    thr = [(log2_q(8 + k, 8) >> (P - S64)) for k in range(0, 8)]   # log2(1 + k/8) at 2^-64
    one_m_alpha = (C1 >> (P - S64))
    res = {}
    for name, letters, meta, g, sign, EN_ in (('fwd', fw, fm, gp, 1, EN), ('bwd', bw, bm, gm, -1, FN)):
        g64 = (g % ONE) >> (P - S64)
        mism11 = []; mism4 = []; mismfl = []; mind11 = 1.0; mind4 = 1.0
        Ecum = 0
        for c in range(0, N + 1, 1 << 20):
            j = np.arange(c, min(c + (1 << 20), N + 1), dtype=np.uint64)
            if sign == 1:
                ph = np.uint64(g64) + j * np.uint64(af)
            else:
                ph = np.uint64(g64) - j * np.uint64(af)
            t = np.asarray(meta['top'][c:c + len(j)])
            blm = np.asarray(meta['bl'][c:c + len(j)]).astype(np.int64)
            # 11-word
            b_true = t >= 1.5
            b_ideal = ph >= np.uint64(one_m_alpha)
            mm = np.nonzero(b_true != b_ideal)[0]
            mism11 += list((mm + c).tolist())
            d = np.minimum(np.abs(ph.astype(np.float64) / 2 ** 64 - one_m_alpha / 2 ** 64),
                           np.minimum(ph.astype(np.float64), (2 ** 64 - ph.astype(np.float64))) / 2 ** 64)
            sel = j >= 1300
            if sel.any():
                mind11 = min(mind11, float(d[sel].min()))
            # 4-bit
            tb = np.floor((t - 1) * 8).astype(np.int64)
            ib = np.zeros(len(j), dtype=np.int64)
            for k in range(1, 8):
                ib += (ph >= np.uint64(thr[k])).astype(np.int64)
            mm4 = np.nonzero(tb != ib)[0]
            mism4 += list((mm4 + c).tolist())
            dd = np.min(np.abs(ph.astype(np.float64)[:, None] / 2 ** 64 - np.array([x / 2 ** 64 for x in thr[1:]] + [0.0, 1.0])[None, :]), axis=1)
            if sel.any():
                mind4 = min(mind4, float(dd[sel].min()))
            # floor(log2 x_j) = floor(3 + gamma + sign*(E_j - j log2 3)): integer part
            # = 3 + sign*(E_j - 2j) + floor(frac-part arithmetic): log2 x = 3 + g + sign*(E_j - 2j) + sign*j*alpha
            # so floor = 3 + sign*(E_j - 2j) + floor(g + sign*j*alpha) ; floor(g + s j a) = integer carry.
            lets = np.asarray(letters[c:c + len(j)]) if c < N else np.zeros(0, dtype=np.uint8)
            aa = np.where(lets == 0, 1, 2).astype(np.int64)
            Ej = Ecum + np.concatenate([[0], np.cumsum(aa)])[:len(j)]
            Ecum = int(Ej[-1] + (aa[len(j) - 1] if len(aa) >= len(j) else 0))
            # carry = floor(g + s*j*alpha) computed exactly as integer from 64-bit fixed point:
            # g + s j a = (g64 + s j af) / 2^64 ; floor via Python big ints is too slow, use
            # float of the true value with the exact fractional part ph.
            jf = j.astype(np.float64)
            approx = (g / ONE) + sign * jf * (af / 2 ** 64)
            carry = np.rint(approx - ph.astype(np.float64) / 2 ** 64).astype(np.int64)
            flo = 3 + sign * (Ej - 2 * j.astype(np.int64)) + carry
            mmf = np.nonzero(flo != blm - 1)[0]
            mismfl += list((mmf + c).tolist())
        res[name] = (mism11, mism4, mismfl, mind11, mind4)
        print('  %s: 11-word mismatches %s; 4-bit mismatches %s; floor(log2) mismatches %s (count %d); margins j>=1300: 11-word %.2e, 4-bit %.2e'
              % (name, mism11[:10], mism4[:10], mismfl[:5], len(mismfl), mind11, mind4))
    f11, f4, ffl, m11, m4 = res['fwd']; b11, b4, bfl, n11, n4 = res['bwd']
    check(f11 == [] and b11 == [0, 1], 'R13: forward 11-word = mechanical word on 0..N; backward differs only at j = 0, 1')
    check(f4 == [1, 2, 3, 4] and b4 == [0, 1, 2, 88], 'R13: 4-bit coding mismatches fwd [1,2,3,4], bwd [0,1,2,88]')
    check(ffl == [] and bfl == [0], 'R13: floor(log2 x_j) formula holds for 0 <= j <= N fwd, 1 <= j <= N bwd (fails at j = 0 bwd)')
    check(min(m11, m4, n11, n4) > 1e-9, 'all margins after j = 1300 exceed 1e-9 (phase errors < 1e-12)')
    # exact check of the same codings for j < 1300 using exact x_j and exact phases at 2^-P
    x = 8; E = 0; bad = []
    for j in range(1300):
        ph = (gp + j * (2 * ONE - L3)) % ONE
        is11 = (x >> (x.bit_length() - 2)) == 3
        if is11 != (ph >= C1):
            bad.append(j)
        fl = (3 * ONE + gp + E * ONE - j * L3) >> P
        if fl != x.bit_length() - 1:
            bad.append(('fl', j))
        E += A_OF[x % 3]; x = T(x)
    check(bad == [], 'exact (P-bit) recheck of 11-word and floor formula for j < 1300 forward: %s' % bad[:5])


def part_H(fw, bw):
    import numpy as np
    print('[H] R9 data and R14 sample: counts, complexity, missing factor, repeats, runs, returns')
    f = np.asarray(fw); b = np.asarray(bw); N = len(f)
    check(np.bincount(f, minlength=3).tolist() == [2668373, 2664793, 2666834], 'forward letter counts')
    check(np.bincount(b, minlength=3).tolist() == [3998863, 1999486, 2001651], 'backward letter counts')

    def codes(w, n):
        c = np.zeros(len(w) - n + 1, dtype=np.int64)
        for i in range(n):
            c = c * 3 + w[i:len(w) - n + 1 + i].astype(np.int64)
        return c

    p = []
    for n in (11, 12, 13):
        p.append(len(np.unique(codes(f, n))))
    check(p == [177147, 531440, 1583830], 'forward p(11), p(12), p(13) = %s' % p)
    u12 = np.unique(codes(f, 12))
    allc = np.arange(3 ** 12); miss = np.setdiff1d(allc, u12)
    s = ''
    if len(miss) == 1:
        v = int(miss[0])
        for _ in range(12):
            s = str(v % 3) + s; v //= 3
    check(s == '022110200022', 'the unique missing 12-factor is %s' % s)
    c29 = np.sort(codes(f, 29))
    check(not (c29[1:] == c29[:-1]).any(), 'no repeated factor of length 29 in the forward word')
    i, j = 5116188, 6588673
    check(bytes(f[i:i + 28]) == bytes(f[j:j + 28]) and f[i + 28] != f[j + 28],
          'repeat of length exactly 28 at 5116188 and 6588673')
    i, j = 112502, 7717963
    check(bytes(b[i:i + 31]) == bytes(b[j:j + 31]), 'backward repeat of length 31 at 112502 / 7717963')
    # runs
    chg = np.nonzero(np.diff(f.astype(np.int8)))[0]
    starts = np.concatenate([[0], chg + 1]); lens = np.diff(np.concatenate([starts, [N]]))
    k = int(np.argmax(lens))
    check(lens.max() == 16 and f[starts[k]] == 2 and starts[k] == 3936481, 'longest forward run 16 of letter 2 at %d' % starts[k])
    h = np.bincount(lens)[1:5].tolist()
    check(h == [3554608, 1185095, 395749, 131282], 'run histogram head %s' % h)
    # prefix returns rho(k): first t >= 1 with the length-k factor at t equal to the prefix
    fb = bytes(f)
    rho = [fb.find(fb[:k], 1) for k in (10, 11, 12, 13, 14)]
    check(rho[:4] == [11648, 354598, 354598, 568756] and rho[4] == -1, 'rho(10..13) = %s, no return of the 14-prefix' % rho[:4])


def main():
    selftest_logs()
    cyc = part_A()
    part_B(cyc)
    part_C(cyc)
    if MUTATE:
        n = len(FAIL)
        print('MUTATION RUN: %s' % ('detected (expected)' if n == 0 else 'NOT detected'))
        return 0 if n == 0 else 1
    part_D(cyc)
    if not NODATA:
        fw, bw, fm, bm, Xf, Xb, N = part_E()
        lf, lxb = part_F(Xf, Xb)
        part_G(fw, bw, fm, bm, Xf, Xb, N, lf, lxb)
        part_H(fw, bw)
    print('REFEREE2 CHECK: %s' % ('ALL PASS' if not FAIL else 'FAILURES: %d' % len(FAIL)))
    for m in FAIL:
        print('   failed:', m)
    return 0 if not FAIL else 1


if __name__ == '__main__':
    sys.exit(main())
