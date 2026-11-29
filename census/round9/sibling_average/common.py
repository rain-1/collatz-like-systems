"""Shared helpers for round9/sibling_average.  Pure Python, exact arithmetic where it matters.

Notation (THEORY.md): a word w in {0,1,2}^L, E(w) = L + #(nonzero digits), N_E = 3^L - 2^E,
C_w from C' = 2^a C + s 3^j (digit 0: a=1,s=0; 1: a=2,s=-1; 2: a=2,s=+1), r_w = C_w / N_E the
unique periodic point following w, d_w its reduced denominator (prime to 6).
"""
from fractions import Fraction
from math import comb, gcd
import subprocess

ROUND8 = "/home/riv/Code/collatz/census/round8/sixadic/out"
WORDS = ROUND8 + "/words_L22_D1000.txt"
CYCLES = ROUND8 + "/cyclesD_L200_D1000.txt"


def mobius(n):
    res, p, m = 1, 2, n
    while p * p <= m:
        if m % p == 0:
            m //= p
            if m % p == 0:
                return 0
            res = -res
        p += 1
    return -res if m > 1 else res


def divisors_of(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def phi6(Y):
    """#{1 <= m <= Y : gcd(m, 6) = 1} for real Y >= 0 (m = 1 or 5 mod 6)."""
    Y = int(Y // 1) if not isinstance(Y, int) else Y
    if Y <= 0:
        return 0
    return (Y + 5) // 6 + (Y + 1) // 6


def nwords(L, E):
    """number of words of length L with E(w) = E (F = 2L - E zeros)."""
    F = 2 * L - E
    if F < 0 or F > L:
        return 0
    return comb(L, F) * 2 ** (L - F)


def nwords_prim(L, E):
    """number of PRIMITIVE words (not a proper power) of length L with E(w) = E (Moebius)."""
    s = 0
    for m in range(1, L + 1):
        if L % m:
            continue
        k = L // m
        if E % k:
            continue
        s += mobius(k) * nwords(m, E // k)
    return s


def word_data(w):
    """(E, N, C) for a word given as a tuple of digits."""
    L = len(w)
    C = 0
    E = 0
    for j, r in enumerate(w):
        a = 1 if r == 0 else 2
        s = 0 if r == 0 else (-1 if r == 1 else 1)
        C = (2 ** a) * C + s * 3 ** j
        E += a
    return E, 3 ** L - 2 ** E, C


def T(x):
    """the 1932 map on rationals with denominator prime to 6 (Fraction in, Fraction out)."""
    num, den = x.numerator, x.denominator
    r = (num * pow(den, -1, 3)) % 3
    a, c = ((1, 0), (2, 1), (2, 3))[r]
    return Fraction(2 ** a) * (x - r) / 3 + c


def factor(n):
    """prime factorisation of |n| via coreutils `factor` (local program)."""
    n = abs(n)
    if n < 2:
        return {}
    out = subprocess.run(["factor", str(n)], capture_output=True, text=True, check=True).stdout
    f = {}
    for t in out.split(":")[1].split():
        p = int(t)
        f[p] = f.get(p, 0) + 1
    return f


def tau_from(f):
    t = 1
    for k in f.values():
        t *= k + 1
    return t


def sigma_gcd(f):
    """E[gcd(C, N)] for C uniform mod N, = sum_{e|N} phi(e)/e... times nothing: returns
    sum_{e | N} phi(e) / e = prod_p (1 + k (1 - 1/p)) as a Fraction."""
    s = Fraction(1)
    for p, k in f.items():
        s *= 1 + k * (1 - Fraction(1, p))
    return s


def density_of_multiples(A, cut=10 ** 7, max_elems=60):
    """Rigorous interval [lo, hi] (Fractions) for the relative density, among integers prime to 6,
    of the set of multiples of the finite set A (elements prime to 6).
    The minimal elements are sorted; the first max_elems of them are treated by exact
    inclusion-exclusion f(i, l) = f(i+1, l) - f(i+1, lcm(l, a_i)), where f(i, l) is the density of
    {m : l | m, no a_j (j >= i) divides m}; a node with l > cut is replaced by the interval [0, 1/l].
    The remaining minimal elements a add at most 1/a each to the upper end (union bound)."""
    A = sorted(set(A))
    mins = []
    for a in A:
        if not any(a % b == 0 for b in mins):
            mins.append(a)
    if 1 in mins:
        return Fraction(1), Fraction(1)
    head, rest = mins[:max_elems], mins[max_elems:]
    n = len(head)

    def f(i, l):
        if l > cut:
            return (Fraction(0), Fraction(1, l))
        if i == n:
            return (Fraction(1, l), Fraction(1, l))
        a = head[i]
        l2 = l * a // gcd(l, a)
        if l2 == l:
            return (Fraction(0), Fraction(0))
        x = f(i + 1, l)
        y = f(i + 1, l2)
        lo, hi = x[0] - y[1], x[1] - y[0]
        return (max(lo, Fraction(0)), min(hi, Fraction(1, l)))

    lo, hi = f(0, 1)
    dlo, dhi = 1 - hi, 1 - lo
    dhi = min(Fraction(1), dhi + sum(Fraction(1, a) for a in rest))
    return dlo, dhi


def read_words():
    sumg, hist, ints = {}, {}, []
    for line in open(WORDS):
        t = line.split()
        if t[0] == "SUMG":
            sumg[(int(t[1]), int(t[2]))] = (int(t[3]), int(t[4]))
        elif t[0] == "HIST":
            hist[(int(t[1]), int(t[2]))] = int(t[3]) + int(t[4])
        elif t[0] == "INT":
            ints.append((int(t[1]), int(t[2])))
    return sumg, hist, ints


def read_cycles():
    """list of (D, n, L, R, g, weight): CYC lines have weight 2 (the cycle and its mirror),
    MIX lines weight 1.  Reduced denominator of the cycle = D // g."""
    res, done = [], set()
    for line in open(CYCLES):
        t = line.split()
        if t[0] in ("CYC", "MIX"):
            D, n, L, R, g = map(int, t[1:])
            res.append((D, n, L, R, g, 2 if t[0] == "CYC" else 1))
        elif t[0] == "DONE":
            done.add(int(t[1]))
        elif t[0].startswith("WARNING"):
            raise RuntimeError("truncated cycle census")
    return res, done
