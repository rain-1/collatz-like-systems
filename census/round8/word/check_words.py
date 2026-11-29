"""Exact check of the combinatorial facts about the words of 8 quoted in README section 1.
Runs ./wordstats (suffix array) and re-derives the key numbers independently with numpy
(rolling base-3 codes for p(n), n <= 13; exhaustive distinctness of all factors of the
length just above the longest repeat).  Exit 0 iff everything matches.
"""
import os, sys, subprocess, numpy as np
here = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(here, 'data')
ok = True
EXPECT = {
    's8.fwd': dict(longest_repeat=(28, 5116188, 6588673), maxrun=(16, 3936481),
                   square=(15, 2458876), palindrome=(35, 5616797), prefix=(13, 568756),
                   p12=531440),
    's8.bwd': dict(longest_repeat=(31, 112502, 7717963), maxrun=(22, 1623023),
                   square=(16, 1657441), palindrome=(33, 5628052), prefix=(17, 6263548),
                   p12=506869),
    's8.two': dict(longest_repeat=(31, 2441831, 3159657), maxrun=(22, 6376955),
                   square=(16, 739587), palindrome=(35, 13616797), prefix=(14, 1220390),
                   p12=531441),
}


def parse(txt):
    d = {}
    for line in txt.splitlines():
        k, *v = line.split(); d[k] = v
    return d


def codes(w, n):
    c = np.zeros(len(w) - n + 1, dtype=np.int64)
    for t in range(n):
        c = c * 3 + w[t:len(w) - n + 1 + t]
    return c


def distinct_factors(w, n):
    """number of distinct factors of length n, for n up to 40 (two int64 halves)"""
    h = min(n, 20)
    a = codes(w, h)[: len(w) - n + 1]
    if n > 20:
        b = codes(w[h:], n - h)
        arr = np.stack([a, b[: len(a)]], axis=1)
        return len(np.unique(arr, axis=0))
    return len(np.unique(a))


for fn, ex in EXPECT.items():
    path = os.path.join(D, fn)
    out = subprocess.run([os.path.join(here, 'wordstats'), path], capture_output=True, text=True).stdout
    d = parse(out)
    w = np.fromfile(path, dtype=np.uint8).astype(np.int64)
    N = len(w)
    lr = (int(d['longest_repeat'][0]), int(d['longest_repeat'][2]), int(d['longest_repeat'][3]))
    comp = list(map(int, d['complexity']))
    got = dict(longest_repeat=lr, maxrun=(int(d['runs'][2]), int(d['runs'][4])),
               square=(int(d['longest_square_period'][0]), int(d['longest_square_period'][2])),
               palindrome=(int(d['longest_palindrome'][0]), int(d['longest_palindrome'][2])),
               prefix=(int(d['prefix_longest_recurrence'][0]), int(d['prefix_longest_recurrence'][2])),
               p12=comp[11])
    for k in ex:
        if got[k] != ex[k]:
            ok = False; print(fn, k, 'expected', ex[k], 'got', got[k])
    # independent: p(n) for n <= 13
    for n in range(1, 14):
        if distinct_factors(w, n) != comp[n - 1]:
            ok = False; print(fn, 'p(%d) mismatch' % n)
    # independent: the longest repeat really repeats, and no factor of length L+1 repeats
    L, a, b = lr
    if not (w[a:a + L] == w[b:b + L]).all(): ok = False; print(fn, 'repeat does not repeat')
    if distinct_factors(w, L + 1) != N - L: ok = False; print(fn, 'a longer repeat exists')
    print('%s: N=%d, p(n) n=1..14: %s ... max p = %d; longest repeat %d at %d,%d; ok so far: %s'
          % (fn, N, comp[:14], max(comp), L, a, b, ok))
    if fn == 's8.two':
        print('two-sided segment x_-N..x_{N-1}: max_n p(n) = %d, so a period L of 8 would satisfy L >= %d'
              % (max(comp), max(comp)))
# the single missing factor of length 12 in the forward word
w = np.fromfile(os.path.join(D, 's8.fwd'), dtype=np.uint8).astype(np.int64)
seen = np.zeros(3 ** 12, dtype=bool); seen[codes(w, 12)] = True
miss = np.nonzero(~seen)[0]
s = ''.join(str((int(miss[0]) // 3 ** (11 - t)) % 3) for t in range(12)) if len(miss) else None
print('forward word: missing factors of length 12:', len(miss), s)
ok &= (len(miss) == 1 and s == '022110200022')
print('ALL OK' if ok else 'FAILED')
sys.exit(0 if ok else 1)
