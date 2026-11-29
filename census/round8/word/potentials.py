"""Numerical tests of candidate potentials along the orbit of 8 (EVIDENCE only).

P1(j) = log2 x_j - mu*j, mu = (1/3) log2(32/27) (Haar mean drift): a centred walk.
P2(j) = eps_j (phase defect, see phases.py): converges.
P3(j) = min_{j <= i <= N} log2 x_i (future minimum inside the horizon): nondecreasing by
        construction; its increase times are the 'cut points' (x_c < x_i for all c < i <= N).
P4    : distinct kernels K_L among rising inputs (lower bound via 64-bit keys) versus the
        necessary growth (2/3 - alpha) L of perm_1932_s8.md for an escaping orbit.
"""
import os, math, numpy as np
here = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(here, 'data')
dt = np.dtype([('bl', '<u4'), ('top', '<f8'), ('low', '<u8'), ('s', 'i1')])
for name, mf, wf in (('fwd', 's8.fmeta', 's8.fwd'), ('bwd', 's8.bmeta', 's8.bwd')):
    m = np.fromfile(os.path.join(D, mf), dtype=dt)
    w = np.fromfile(os.path.join(D, wf), dtype=np.uint8)
    N = len(w)
    lx = (m['bl'].astype(np.float64) - 1) + np.log2(m['top'])
    mu = math.log2(32 / 27) / 3 if name == 'fwd' else (0.5 * math.log2(1.5) + 0.5 * math.log2(0.75))
    j = np.arange(N + 1)
    P1 = lx - mu * j
    print('[%s] drift mu = %.6f; P1 = log2 x_j - mu j: min %.1f at j=%d, max %.1f at j=%d, final %.1f; '
          'final/sqrt(N) = %.3f' % (name, mu, P1.min(), P1.argmin(), P1.max(), P1.argmax(), P1[-1], P1[-1] / math.sqrt(N)))
    print('[%s] empirical growth (log2 x_N - 3)/N = %.6f bits/step' % (name, (lx[-1] - 3) / N))
    # cut points: suffix minima
    sufmin = np.minimum.accumulate(lx[::-1])[::-1]
    cut = np.nonzero(lx[:-1] < sufmin[1:])[0]
    gaps = np.diff(cut)
    print('[%s] cut points (x_c below every later value up to N): %d; first ten %s; largest gap %d; mean gap %.2f'
          % (name, len(cut), list(cut[:10]), gaps.max(), gaps.mean()))
    # largest descent below an earlier value: max over j of (max_{i<=j} lx_i - lx_j)
    runmax = np.maximum.accumulate(lx)
    dd = runmax - lx
    print('[%s] largest drawdown log2(max_{i<=j} x_i / x_j) = %.1f bits at j=%d' % (name, dd.max(), dd.argmax()))
    # kernels: rising inputs (letter != 0 forward); kernel = odd part.  key = (bitlen - v2, (low >> v2) mod 2^(64-v2))
    if name == 'fwd':
        rise = np.nonzero(w != 0)[0]
        low = m['low'][rise]; bl = m['bl'][rise].astype(np.int64)
        v2 = np.zeros(len(low), dtype=np.int64)
        tmp = low.copy()
        for _ in range(63):
            even = (tmp & np.uint64(1)) == 0
            if not even.any(): break
            v2 += even; tmp = np.where(even, tmp >> np.uint64(1), tmp)
        key = (bl - v2).astype(np.uint64) * np.uint64(1000003) ^ tmp
        Ls = [10**3, 10**4, 10**5, 10**6, len(rise)]
        alpha = 2 - math.log2(3)
        out = []
        for L in Ls:
            k = len(np.unique(key[:L]))
            # L counts rising inputs here; the theorem's L counts all inputs; report both
            out.append('%d rises: K >= %d' % (L, k))
        print('[fwd] distinct kernels (lower bound):', '; '.join(out),
              ' (necessary rate for escape: (2/3 - alpha) = %.4f per step)' % (2 / 3 - alpha))
