"""Phase defect epsilon_j and the rotation coding of leading binary digits for the orbit of 8.

Definitions (README section 2):
  forward  log2 x_j  = 3 + E_j - j log2 3 + eps_j,     E_j = sum_{i<j} a(w_i), a(0)=1, a(1)=a(2)=2
  backward log2 x_-j = 3 - E'_j + j log2 3 + eps'_j,   E'_j = sum_{i=1..j} a(b_i)
  theta_j = frac(log2 x_j) = frac(eps_j + j*alpha),  alpha = 2 - log2 3 = log2(4/3)
Rigorous tail bound used: |eps_N - eps_j| <= sum_{i=j}^{N-1} 2^(1-bl_i)/(3 ln 2) over rises
(|log2(1 +- 1/(4x))| <= 1/((4x-1) ln 2) <= 1/(3 x ln 2), x >= 2^(bl-1)).
Exit 0 iff the asserted facts hold.
"""
import os, sys, math, numpy as np
from decimal import Decimal, getcontext
sys.set_int_max_str_digits(0)
getcontext().prec = 80
here = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(here, 'data')
dt = np.dtype([('bl', '<u4'), ('top', '<f8'), ('low', '<u8'), ('s', 'i1')])
ok = True
LN2 = Decimal(2).ln(); L3 = Decimal(3).ln() / LN2
ALPHA = 2 - L3
PREFIX = sys.argv[1] if len(sys.argv) > 1 else 's8'
SEED = int(sys.argv[2]) if len(sys.argv) > 2 else 8
LS = math.log2(SEED)


def log2_int(n):
    k = n.bit_length()
    if k > 400:
        return Decimal(n >> (k - 400)).ln() / LN2 + (k - 400)
    return Decimal(n).ln() / LN2


def analyse(name, letters, meta, sign, X_end):
    global ok
    N = len(letters)
    a = np.where(letters == 0, 1, 2).astype(np.int64)
    E = np.concatenate([[0], np.cumsum(a)])            # E_j, j = 0..N
    # exact eps at the far end
    epsN = log2_int(X_end) - log2_int(SEED) - sign * (Decimal(int(E[N])) - N * L3)
    # double precision eps_j for all j (log2 x_j from bit length and top)
    lx = (meta['bl'].astype(np.float64) - 1) + np.log2(meta['top'])
    j = np.arange(N + 1, dtype=np.float64)
    L3f = float(L3)
    eps = lx - LS - sign * (E.astype(np.float64) - j * L3f)
    # rigorous tail bound: rises are letters 1,2 (forward: step from x_j uses letter w_j;
    # backward: step from x_-j to x_-(j-1) uses letter b_j and height x_-j)
    rise = letters != 0
    if sign == 1:
        hb = meta['bl'][:-1].astype(np.float64)     # height of step j is x_j
    else:
        hb = meta['bl'][1:].astype(np.float64)      # height of step j (1-based) is x_-j
    term = np.where(rise, np.exp2(1 - np.minimum(hb, 1100)) / (3 * math.log(2)), 0.0)
    tail = np.concatenate([np.cumsum(term[::-1])[::-1], [0.0]])   # tail[j] = sum_{i>=j}
    j12 = int(np.nonzero(tail < 1e-12)[0][0])
    j30 = int(np.nonzero(tail < 2.0 ** -100)[0][0])
    print('[%s] eps_N = %s' % (name, str(epsN)[:40]))
    print('[%s] double eps_N = %.12f, max |eps_j - eps_N| for j>=%d (double) = %.3e; rigorous tail(j) < 1e-12 from j = %d, < 2^-100 from j = %d'
          % (name, eps[N], j12, np.abs(eps[j12:] - float(epsN)).max(), j12, j30))
    print('[%s] eps range over all j: [%.6f, %.6f]; eps_j at j = 0,10,100,1000: %s' %
          (name, eps.min(), eps.max(), ', '.join('%.9f' % eps[k] for k in (0, 10, 100, 1000))))
    if abs(eps[N] - float(epsN)) > 1e-6:
        ok = False; print('double/exact mismatch')
    # leading-digit coding: theta_j vs ideal phi_j = frac(eps_N + sign*j*alpha)
    two64 = 2.0 ** 64
    af = int((ALPHA * (Decimal(2) ** 64)).to_integral_value())
    e0 = int((((epsN + log2_int(SEED)) % 1) * (Decimal(2) ** 64)).to_integral_value()) % 2**64
    jj = np.arange(N + 1, dtype=np.uint64)
    if sign == 1:
        ph = (np.uint64(e0) + jj * np.uint64(af))      # wraps mod 2^64
    else:
        ph = (np.uint64(e0) - jj * np.uint64(af))
    phi = ph.astype(np.float64) / two64
    theta = np.log2(meta['top'])
    bins_true = np.floor(8 * (meta['top'] - 1)).astype(int)
    bins_ideal = np.floor(8 * (np.exp2(phi) - 1)).astype(int)
    bins_ideal = np.clip(bins_ideal, 0, 7)
    mism = np.nonzero(bins_true != bins_ideal)[0]
    # distance of ideal phase to the 8 bin boundaries log2(1+k/8)
    bnd = np.log2(1 + np.arange(9) / 8.0)
    # chunked (revision after REFEREE1: avoid a 9 x N temporary)
    dmin = np.empty(len(phi))
    for c in range(0, len(phi), 1 << 20):
        dmin[c:c + (1 << 20)] = np.min(np.abs(phi[c:c + (1 << 20), None] - bnd[None, :]), axis=1)
    late = mism[mism >= j12]
    print('[%s] 4-bit prefix: positions where true bin != ideal rotation bin: %d; the last one at j = %s; list (<=30): %s'
          % (name, len(mism), mism.max() if len(mism) else None, list(mism[:30])))
    print('[%s] after j = %d (tail < 1e-12): %d mismatches; min distance of ideal phase to a bin boundary there = %.3e'
          % (name, j12, len(late), dmin[j12:].min()))
    if len(late) and dmin[late].min() > 1e-9:
        ok = False; print('unexplained late mismatch')
    # prefix 11 word (theta >= log2 1.5) vs the Sturmian word with intercept eps_N
    b_true = (meta['top'] >= 1.5)
    b_ideal = phi >= math.log2(1.5)
    m11 = np.nonzero(b_true != b_ideal)[0]
    print('[%s] 11-word vs Sturmian word of slope alpha, intercept frac(eps_N): %d mismatches, at %s'
          % (name, len(m11), list(m11[:40])))
    # Revision after REFEREE1: the README formula "binary length of x_j = floor(3 + gamma + E_j
    # - j log2 3)" was off by one; the correct statement is floor(log2 x_j) = bl_j - 1.
    # Check floor(log2 x_j) = floor(log2 SEED + eps_N + sign*(E_j - j log2 3)) for j >= j12
    # (phase phi_j from the uint64 rotation; the integer part from rint of the difference),
    # and exactly with Decimal for j < j12 is not claimed (early eps_j differ from eps_N).
    jf = np.arange(N + 1, dtype=np.float64)
    big = LS + float(epsN) + sign * (E.astype(np.float64) - jf * L3f)   # error ~1e-8
    ipart = np.rint(big - phi)                                          # an integer + O(1e-8)
    blm1 = meta['bl'].astype(np.float64) - 1
    mbl = np.nonzero(blm1[j12:] != ipart[j12:])[0] + j12
    mbl_old = np.nonzero(meta['bl'][j12:].astype(np.float64) != ipart[j12:])[0]
    print('[%s] bitlen(x_j) - 1 = floor(log2 seed + eps_N + sign*(E_j - j log2 3)) for j in [%d, %d]: %d mismatches;'
          ' the old README form "bitlen(x_j) = floor(...)": %d mismatches'
          % (name, j12, N, len(mbl), len(mbl_old)))
    if name == 'fwd' and PREFIX == 's8':
        ok &= (len(mbl) == 0 and len(mbl_old) == N + 1 - j12)
    if len(mbl) and dmin[mbl].min() > 1e-9:
        ok = False; print('unexplained bit-length mismatch')
    return epsN, eps, mism, m11


# memory-mapped (revision after REFEREE1: do not copy the 168 MB meta files into RAM)
fw = np.memmap(os.path.join(D, PREFIX + '.fwd'), dtype=np.uint8, mode='r')
bw = np.memmap(os.path.join(D, PREFIX + '.bwd'), dtype=np.uint8, mode='r')
fm = np.memmap(os.path.join(D, PREFIX + '.fmeta'), dtype=dt, mode='r')
bm = np.memmap(os.path.join(D, PREFIX + '.bmeta'), dtype=dt, mode='r')
Xf, Xb = map(int, open(os.path.join(D, PREFIX + '.end')).read().split())
ef, epsf, mf, m11f = analyse('fwd', fw, fm, 1, Xf)
eb, epsb, mb, m11b = analyse('bwd', bw, bm, -1, Xb)

# ---- total rounding along the orbit of 8: sum |eta| (exact heights for the first 4000 steps)
def Tz(x):
    q, r = divmod(x, 3); return [2 * q, 4 * q + 1, 4 * q + 3][r]
def Tiz(y):
    return 3 * y // 2 if y % 2 == 0 else ((3 * y + 1) // 4 if y % 4 == 1 else (3 * y - 1) // 4)
if PREFIX == 's8':
    x = 8; tot = 0.0; sgn = 0
    for _ in range(4000):
        r = x % 3
        if r:
            e = math.log2(1 + (-1 if r == 1 else 1) / (4 * x)); tot += abs(e); sgn += (e > 0)
        x = Tz(x)
    y = 8; totb = 0.0
    for _ in range(4000):
        z = Tiz(y); r = z % 3
        if r:
            totb += abs(math.log2(1 + (-1 if r == 1 else 1) / (4 * z)))
        y = z
    print('total rounding sum|eta|: forward %.9f (rises with eta>0: %d), backward %.9f; tails beyond 4000 steps < 1e-30'
          % (tot, sgn, totb))

# ---- the same quantity on the known cycles: linear drift by L log2 3 - E per period ----
def T(x):
    q, r = divmod(x, 3); return [2 * q, 4 * q + 1, 4 * q + 3][r]
for c0 in (4, 44):
    cyc = [c0]
    while T(cyc[-1]) != c0: cyc.append(T(cyc[-1]))
    L = len(cyc); Ecyc = sum(1 if v % 3 == 0 else 2 for v in cyc)
    Lam = L * L3 - Ecyc
    x = c0; Ej = 0; vals = []
    for k in range(10 * L + 1):
        if k % L == 0:
            vals.append(log2_int(x) - log2_int(c0) - Ej + k * L3)
        Ej += 1 if x % 3 == 0 else 2; x = T(x)
    drift = [vals[i + 1] - vals[i] for i in range(10)]
    good = all(abs(d - Lam) < Decimal(10) ** -60 for d in drift)
    print('cycle through %d: L=%d E=%d, eps drift per period = L log2 3 - E = %s (matches: %s)'
          % (c0, L, Ecyc, str(Lam)[:14], good))
    ok &= good

# ---- corrected bit-length formula for small j, exactly (revision after REFEREE1) ----
if PREFIX == 's8':
    x = 8; Ej = 0; badf = []
    for jx in range(2000):
        if x.bit_length() - 1 != math.floor(3 + ef + Ej - jx * L3): badf.append(jx)
        Ej += 1 if x % 3 == 0 else 2; x = Tz(x)
    y = 8; Ej = 0; badb = []
    for jx in range(2000):
        if y.bit_length() - 1 != math.floor(3 + eb - Ej + jx * L3): badb.append(jx)
        y = Tiz(y); Ej += 1 if y % 3 == 0 else 2
    print('exact, j < 2000: floor(log2 x_j) = floor(3 + gamma_+ + E_j - j log2 3) fails at %s;'
          ' backward floor(log2 x_-j) = floor(3 + gamma_- - E\'_j + j log2 3) fails at %s' % (badf, badb))
    ok &= (badf == [] and badb == [0])

# ---- R9 run bound, constant corrected after REFEREE1 ----
# x_p + 1 <= 9 (4/3)^p and x_p <= 8 (3/2)^(L-p) on a cycle through 8 of period L, so
# x_p <= max_p min(9 (4/3)^p, 8 (3/2)^(L-p)) = 2^(K + c1 c2 L), K = c1 log2 9 + 3 c2 (crossing).
# A run of length k at x needs 3^k <= x + 1, so k <= log3(2^(K + c1 c2 L) + 1).
L3f = float(L3)
c1f, c2f = L3f - 1, 2 - L3f
K = c1f * math.log2(9) + 3 * c2f
print('R9: crossing constant K = c1 log2 9 + 3 c2 = %.6f (README before revision said 3.11)' % K)
ok &= abs(K - 3.0994) < 1e-4
worst = None
for Lc in range(1, 100001):
    kmax = math.log(2 ** min(K + c1f * c2f * Lc, 1000) + 1, 3) if K + c1f * c2f * Lc < 1000 else \
        (K + c1f * c2f * Lc) / L3f
    # integer k must satisfy k <= kmax; compare floor(kmax) with the stated 1.96 + 0.1532 L
    if math.floor(kmax + 1e-12) > 1.96 + 0.1532 * Lc:
        worst = Lc; break
print('R9: integer run length k <= floor(log3(2^(K + c1c2 L) + 1)) <= 1.96 + 0.1532 L for all L <= 10^5: %s'
      % (worst is None))
ok &= worst is None
# for L > 10^5 the "+1" contributes < 1e-9 and 1.9555 + 0.153178 L < 1.96 + 0.1532 L
ok &= (K / L3f < 1.956) and (c1f * c2f / L3f < 0.15318)
# with the old displayed constant 3.11 one only gets k <= 1.963 + 0.1532 L (referee's remark)
print('R9: with 3.11 the intercept would be %.4f; with K it is %.4f' % (3.11 / L3f, K / L3f))
# smallest L allowed by the observed maximal run 16 (forward word of 8):
Lmin = next(Lc for Lc in range(1, 1000) if math.log(2 ** (K + c1f * c2f * Lc) + 1, 3) >= 16)
print('R9: a run of length 16 needs L >= %d' % Lmin)
ok &= Lmin == 92

print('ALL OK' if ok else 'FAILED')
sys.exit(0 if ok else 1)
