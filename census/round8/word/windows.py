"""Exact window facts for the orbit of 8 from the generator output (data/s8.*).

1. The 2N+1 integers x_-N..x_N are pairwise distinct (compared by (sign, bit length,
   value mod 2^64): distinct keys imply distinct integers; equal keys would be re-examined).
   Hence 8 has no period L <= 2N  (README, Prop. 3.2).
2. Endpoints in data/s8.end agree with the last meta records (bit length, low 64 bits).
3. Writes data/s8.two = letters of x_-N..x_{N-1} (two-sided segment) for wordstats.
4. Cross-checks the first 2000 letters in each direction against an independent
   Python implementation of T and T^{-1}.
Exit 0 on success.
"""
import sys, os, numpy as np
sys.set_int_max_str_digits(0)
here = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(here, 'data')
dt = np.dtype([('bl', '<u4'), ('top', '<f8'), ('low', '<u8'), ('s', 'i1')])
# memory-mapped (revision after REFEREE1: no full in-RAM copy of the 168 MB meta files)
fm = np.memmap(os.path.join(D, 's8.fmeta'), dtype=dt, mode='r')
bm = np.memmap(os.path.join(D, 's8.bmeta'), dtype=dt, mode='r')
fw = np.fromfile(os.path.join(D, 's8.fwd'), dtype=np.uint8)
bw = np.fromfile(os.path.join(D, 's8.bwd'), dtype=np.uint8)
N = len(fw); assert len(bw) == N and len(fm) == N + 1 and len(bm) == N + 1
ok = True

# 4. independent cross-check of the beginning
x = 8
for j in range(2000):
    if fw[j] != x % 3: ok = False; print('fwd letter mismatch', j)
    q, r = divmod(x, 3); x = [2 * q, 4 * q + 1, 4 * q + 3][r]
    if fm[j + 1]['low'] != x % 2**64 or fm[j + 1]['bl'] != x.bit_length(): ok = False; print('fmeta mismatch', j)
y = 8
for j in range(1, 2001):
    if y % 2 == 0: y = 3 * y // 2
    elif y % 4 == 1: y = (3 * y + 1) // 4
    else: y = (3 * y - 1) // 4
    if bw[j - 1] != y % 3: ok = False; print('bwd letter mismatch', j)
    if bm[j]['low'] != y % 2**64 or bm[j]['bl'] != y.bit_length(): ok = False; print('bmeta mismatch', j)

# 2. endpoints
Xf, Xb = map(int, open(os.path.join(D, 's8.end')).read().split())
for X, rec in ((Xf, fm[N]), (Xb, bm[N])):
    if X % 2**64 != int(rec['low']) or X.bit_length() != int(rec['bl']):
        ok = False; print('endpoint mismatch')
assert (fm['s'] == 1).all() and (bm['s'] == 1).all(), 'nonpositive value'

# 1. distinctness of x_-N..x_N
low = np.concatenate([fm['low'], bm['low'][1:]])
bl = np.concatenate([fm['bl'], bm['bl'][1:]])
order = np.lexsort((bl, low))
ls, bs = low[order], bl[order]
eq = (ls[1:] == ls[:-1]) & (bs[1:] == bs[:-1])
ncoll = int(eq.sum())
print('N =', N, ' bits(x_N) =', Xf.bit_length(), ' bits(x_-N) =', Xb.bit_length())
print('key collisions among the %d values x_-N..x_N: %d' % (len(low), ncoll))
if ncoll:
    ok = False
    print('collision positions need an exact comparison:', order[1:][eq][:10])
else:
    print('=> the values are pairwise distinct, so 8 has no period L <= %d' % (2 * N))

# the smallest value after time 0 in each direction, and where the orbit is small
print('min bits forward after j>=1000:', int(fm['bl'][1000:].min()), ' backward:', int(bm['bl'][1000:].min()))
print('last forward j with x_j < 2^64:', int(np.nonzero(fm['bl'] <= 64)[0].max()),
      ' last backward j with x_-j < 2^64:', int(np.nonzero(bm['bl'] <= 64)[0].max()))

# 3. two-sided segment
two = np.concatenate([bw[::-1], fw])
two.tofile(os.path.join(D, 's8.two'))
print('wrote two-sided word of length', len(two))
sys.exit(0 if ok else 1)
