"""Exact checks for the itinerary transducer Psi (README section 3).  Exit 0 on success.

(a) the first k letters of the word of n depend only on n mod 3^k, and every word of
    length k occurs for exactly one class mod 3^k (k <= 7 exhaustively);
(b) transducer form: with r_j = n mod 3^j, A_j = T^j(r_j), E_j = sum of a over the first
    j letters, one has T^j(n) = A_j + 2^E_j * (n div 3^j); letter_j = (A_j + 2^E_j d_j) mod 3
    and A_{j+1} = T(A_j + 2^E_j d_j), where d_j is the j-th ternary digit of n;
(c) 3-adic expansion from the forward word:  8 = - sum_i s(w_i) 3^i 2^(-E_{i+1})  in Z_3,
    checked modulo 3^K, K = 20000, against the computed word;
(d) 2-adic expansion from the backward word: 8 = sum_{i>=1} s(b_i) 2^(A_{i-1}) 3^(-i) in Z_2,
    checked modulo 2^(A_K), K = 20000;
(e) T(-n) = -T(n) for |n| < 10^5 (negative integers are a mirror image);
(f) mutation: the same check with s(1), s(2) swapped must fail.
"""
import os, sys, random, itertools, numpy as np
here = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(here, 'data')
ok = True
S = {0: 0, 1: -1, 2: 1}; A = {0: 1, 1: 2, 2: 2}


def T(x):
    q, r = divmod(x, 3); return [2 * q, 4 * q + 1, 4 * q + 3][r]


def word(n, k):
    w = []
    for _ in range(k):
        w.append(n % 3); n = T(n)
    return tuple(w)


# (a)
for k in range(1, 8):
    seen = {}
    for r in range(3 ** k):
        w = word(r, k)
        for t in (1, 2, 5, 17):
            if word(r + t * 3 ** k, k) != w: ok = False; print('(a) fails', k, r)
        seen.setdefault(w, []).append(r)
    if len(seen) != 3 ** k: ok = False; print('(a) not bijective', k)
print('(a) cylinder property and bijectivity for k <= 7:', ok)

# (b)
random.seed(7)
for _ in range(300):
    n = random.randrange(1, 3 ** 40); jmax = random.randrange(1, 40)
    Aj, Ej = 0, 0                     # state after reading 0 digits: A_0 = T^0(0) = 0
    for j in range(jmax):
        d = (n // 3 ** j) % 3
        r = n % 3 ** j
        # check T^j(n) = A_j + 2^E_j (n div 3^j)
        y = n
        for _ in range(j): y = T(y)
        if y != Aj + 2 ** Ej * (n // 3 ** j): ok = False; print('(b) fails'); break
        let = (Aj + 2 ** Ej * d) % 3
        if let != y % 3: ok = False; print('(b) letter fails')
        Aj = T(Aj + 2 ** Ej * d); Ej += A[let]
print('(b) transducer recursion on 300 random inputs:', ok)

# (c), (d)
K = 20000
fw = np.fromfile(os.path.join(D, 's8.fwd'), dtype=np.uint8, count=K)
bw = np.fromfile(os.path.join(D, 's8.bwd'), dtype=np.uint8, count=K)


def check_c(Smap):
    mod = 3 ** K; tot = 0; inv2 = pow(2, -1, mod); p3 = 1; i2 = 1
    for i in range(K):
        a = A[int(fw[i])]
        i2 = i2 * (inv2 if a == 1 else inv2 * inv2) % mod      # 2^(-E_{i+1})
        tot += Smap[int(fw[i])] * p3 * i2
        p3 *= 3
    return (-tot - 8) % mod == 0


def check_d(Smap):
    Atot = sum(A[int(b)] for b in bw)
    mod = 2 ** Atot; inv3 = pow(3, -1, mod); tot = 0; p2 = 1; i3 = 1
    for i in range(1, K + 1):
        b = int(bw[i - 1])
        i3 = i3 * inv3 % mod
        tot += Smap[b] * p2 * i3
        p2 <<= A[b]
    return (tot - 8) % mod == 0


c = check_c(S); d = check_d(S)
print('(c) 3-adic expansion of 8 from the forward word, mod 3^%d:' % K, c)
print('(d) 2-adic expansion of 8 from the backward word, mod 2^A_K:', d)
ok &= c and d
# (e)
e = all(T(-n) == -T(n) for n in range(-100000, 100001))
print('(e) T(-n) = -T(n):', e); ok &= e
# (f) mutation
Sbad = {0: 0, 1: 1, 2: -1}
mut = check_c(Sbad) or check_d(Sbad)
print('(f) mutated expansions accepted (must be False):', mut); ok &= not mut
print('ALL OK' if ok else 'FAILED')
sys.exit(0 if ok else 1)
