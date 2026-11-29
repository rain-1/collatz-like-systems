"""Statistics of the admissible length lambda(D) (lam.c) and the prime / new-cycle theorems.

Reads out/lam_D1e6_L5000.txt (./lam 1000000 5000).  Prints (stored in out/lam_stats.txt):
  * exact identity check: {D <= X : lambda(D) <= L1} = (divisors of the numbers 3^L - 2^E,
    L <= L1, L <= E <= 2L) cap [1, X], for L1 <= 24 and X = 10^6 (Theorem 5(a));
  * consistency with the cycle census: every cycle of T_D (D <= 1000, length <= 200) with reduced
    denominator d has d | 3^L - 2^{L+R} and L >= lambda(d)   (Theorem 5(a));
  * primes p <= 10^6: how often lambda(p) <= p^(1/3)/ln p, against the proved bound of Theorem 6;
  * all D <= 10^6: how often lambda(D) <= 0.67 ln D ln ln D (Theorem 7) and <= log_3 D;
  * the distribution of lambda(D)/sqrt(D) (EVIDENCE: lambda is typically of order sqrt(D)).
"""
import sys
from math import log, sqrt, isqrt
from common import *

lam = {}
for line in open("out/lam_D1e6_L5000.txt"):
    t = line.split()
    lam[int(t[1])] = int(t[2])
X = 10 ** 6
assert len(lam) == phi6(X), "lam run incomplete"
fail = 0

# (a) identity with divisor sets
for L1 in (6, 12, 18, 24):
    divset = set()
    for L in range(1, L1 + 1):
        for E in range(L, 2 * L + 1):
            f = factor(3 ** L - 2 ** E)
            divs = [1]
            for p, k in f.items():
                divs = [x * p ** j for x in divs for j in range(k + 1)]
            divset |= {d for d in divs if d <= X}
    fromlam = {D for D, l in lam.items() if 0 < l <= L1}
    ok = divset == fromlam
    fail += not ok
    print(f"L1={L1:3d}: #{{D<=1e6: lambda(D)<=L1}} = {len(fromlam)}, #divisors of the N_E (<=1e6) = {len(divset)}  {'OK' if ok else 'MISMATCH'}")

# (b) cycle census consistency
cyc, done = read_cycles()
bad = 0
for (D, n, L, R, g, w) in cyc:
    d = D // g
    if (3 ** L - 2 ** (L + R)) % d != 0 or L < lam[d]:
        bad += 1
print(f"cycle census: {len(cyc)} cycle lines, every reduced denominator d divides 3^L-2^(L+R) and L >= lambda(d): {'OK' if bad == 0 else str(bad) + ' FAILURES'}")
fail += bad > 0
# shortest new cycle of T_p versus lambda(p), primes p <= 1000
def isprime(n):
    return n > 1 and all(n % q for q in range(2, isqrt(n) + 1))
newmin = {}
for (D, n, L, R, g, w) in cyc:
    if g == 1 and D > 1:
        newmin[D] = min(newmin.get(D, 10 ** 9), L)
pr = [p for p in range(5, 1001) if isprime(p)]
eq = sum(1 for p in pr if p in newmin and newmin[p] == lam[p])
has = sum(1 for p in pr if p in newmin)
print(f"primes 5<=p<=1000: {len(pr)}; with a new cycle of length <= 200: {has}; of these the shortest new cycle has length exactly lambda(p): {eq}")
print("   examples (p, lambda(p), shortest new cycle):", [(p, lam[p], newmin.get(p)) for p in pr[:12]])

# (c) primes
sieve = bytearray([1]) * (X + 1); sieve[0] = sieve[1] = 0
for i in range(2, isqrt(X) + 1):
    if sieve[i]: sieve[i * i::i] = bytearray(len(sieve[i * i::i]))
primes = [p for p in range(5, X + 1) if sieve[p]]
for Xp in (10 ** 4, 10 ** 5, 10 ** 6):
    ps = [p for p in primes if p <= Xp]
    g = lambda p: p ** (1 / 3) / log(p)
    exc = sum(1 for p in ps if 0 < lam[p] <= g(p))
    L1 = int(g(Xp))
    Y = isqrt(Xp)
    piY = sum(1 for p in primes if p <= Y) + 2
    bound = piY + log(4) / log(Y) * L1 * (L1 + 1) * (L1 + 2) / 3
    small = sum(1 for p in ps if 0 < lam[p] <= log(p, 3))
    print(f"primes <= {Xp:>7}: {len(ps):6d};  lambda(p) <= p^(1/3)/ln p: {exc:5d} (proved bound {bound:8.1f});  lambda(p) <= log_3 p: {small}")
# (d) all D
for Xd in (10 ** 4, 10 ** 5, 10 ** 6):
    Dl = [D for D in lam if 1 < D <= Xd]
    c1 = sum(1 for D in Dl if 0 < lam[D] <= 0.67 * log(D) * log(log(D)))
    c2 = sum(1 for D in Dl if 0 < lam[D] <= log(D, 3))
    c3 = sum(1 for D in Dl if 0 < lam[D] <= log(D, 4) + 1e-9)
    fail += c3 > 0
    print(f"D <= {Xd:>7} (prime to 6, >1): {len(Dl):6d};  lambda(D) <= 0.67 lnD lnlnD: {c1:5d};  <= log_3 D: {c2:4d};  <= log_4 D: {c3}")
# (e) distribution of lambda(D)/sqrt(D)
for lo_, hi_ in ((10 ** 5, 10 ** 6),):
    vals = sorted(lam[D] / sqrt(D) for D in lam if lo_ < D <= hi_ and lam[D] > 0)
    none = sum(1 for D in lam if lo_ < D <= hi_ and lam[D] == 0)
    q = lambda f: vals[int(f * (len(vals) - 1))]
    print(f"lambda(D)/sqrt(D) for {lo_} < D <= {hi_}: quartiles {q(.25):.3f} {q(.5):.3f} {q(.75):.3f}, min {vals[0]:.4f}; lambda > 5000 for {none} D")
    vp = sorted(lam[p] / sqrt(p) for p in primes if lo_ < p <= hi_ and lam[p] > 0)
    qp = lambda f: vp[int(f * (len(vp) - 1))]
    print(f"   primes only: quartiles {qp(.25):.3f} {qp(.5):.3f} {qp(.75):.3f}")
sys.exit(1 if fail else 0)
