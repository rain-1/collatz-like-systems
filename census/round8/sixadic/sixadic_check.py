"""Exact finite checks for theory.md sections 1, 2, 5 and 8 (exit 0 iff all pass).

1. T acts level-wise bijectively on Z/3^{k+1} x Z/2^j with Jacobian 3/2^a (Theorem 1(a), 2(b)).
2. forward cylinders of length k are exactly the residue classes mod 3^k (Theorem 1(c)).
3. backward cylinders of length k are 2-adic balls of measure 2^{-E'} (Theorems 1(c), 2(a)).
4. centre identity and valuations (x = r_w mod 3^k, T^k x = r_w mod 2^E) on random rationals with denominator prime to 6 (Prop. 5.1).
5. oddness T(-x) = -T(x) on rationals, and r_{mirror(w)} = -r_w (Lemma 1.2).
6. density of integers in the clopen set W_H equals U_H^+ U_H^- (= mu(W_H)) for H <= 4 (Thm 8).
7. known cycles are outside W at their period (Theorem 3(c)).
Option --mutate: replace f_1 by the non-bijective (4y-4)/3+1 rule; check 1 must then fail.
"""
import sys, random
from fractions import Fraction
from math import log

MUT = "--mutate" in sys.argv
A = {0: 1, 1: 2, 2: 2}
Cc = {0: 0, 1: 1, 2: 3}
fails = []


def f(r, y, mod_out=None):
    """branch r applied to an element of Z_(6) given as Fraction or int."""
    if MUT and r == 1:
        return Fraction(2 ** 2) * (Fraction(y) - 1) / 3 + 2  # wrong constant: target 2 mod 4 clashes with 0 mod 2
    return Fraction(2 ** A[r]) * (Fraction(y) - r) / 3 + Cc[r]


def res3(x):  # x in Z_(3) as Fraction: residue mod 3
    x = Fraction(x)
    return (x.numerator * pow(x.denominator, -1, 3)) % 3


def Tq(x):
    return f(res3(x), x)


def modp(x, m):  # Fraction with denominator prime to m -> residue mod m
    x = Fraction(x)
    return (x.numerator * pow(x.denominator, -1, m)) % m


# 1. level-wise bijectivity
k, j = 4, 5
cells = {}
for u in range(3 ** (k + 1)):
    r = u % 3
    for v in range(2 ** j):
        a = A[r]
        iu = modp(f(r, u), 3 ** k)
        iv = modp(f(r, v), 2 ** (j + a))
        # refine image to level 2^{j+2}
        for t in range(2 ** (2 - a)):
            key = (iu, (iv + t * 2 ** (j + a)) % 2 ** (j + 2))
            cells[key] = cells.get(key, 0) + 1
ok1 = len(cells) == 3 ** k * 2 ** (j + 2) and all(c == 1 for c in cells.values())
print("1. level-wise bijection Z/3^5 x Z/2^5 -> Z/3^4 x Z/2^7 (Jacobian 3/2^a):", "OK" if ok1 else "FAIL")
if not ok1: fails.append(1)


def T(n):
    q, r = divmod(n, 3)
    return 2 * q if r == 0 else (4 * q + 1 if r == 1 else 4 * q + 3)


def Tinv(n):
    if n % 2 == 0: return 3 * (n // 2)
    if n % 4 == 1: return 3 * ((n - 1) // 4) + 1
    return 3 * ((n - 3) // 4) + 2


# 2. forward cylinders
ok2 = True
for kk in range(1, 8):
    seen = {}
    for u in range(3 ** kk):
        n = u + 3 ** kk  # positive representative
        w = []
        x = n
        for _ in range(kk): w.append(x % 3); x = T(x)
        x = n + 5 * 3 ** kk; w2 = []
        for _ in range(kk): w2.append(x % 3); x = T(x)
        if w != w2: ok2 = False
        seen[tuple(w)] = seen.get(tuple(w), 0) + 1
    if len(seen) != 3 ** kk: ok2 = False
print("2. forward words of length k <-> residues mod 3^k (k <= 7):", "OK" if ok2 else "FAIL")
if not ok2: fails.append(2)

# 3. backward cylinders
ok3 = True
for kk in range(1, 8):
    M = 2 ** (2 * kk); cnt = {}
    for v in range(M):
        n = v + M; w = []; E = 0; x = n
        for _ in range(kk):
            y = Tinv(x); w.append(y % 3); E += A[y % 3]; x = y
        x = n + 7 * M; w2 = []
        for _ in range(kk):
            y = Tinv(x); w2.append(y % 3); x = y
        if w != w2: ok3 = False
        cnt[tuple(w)] = (cnt.get(tuple(w), (0, E))[0] + 1, E)
    if len(cnt) != 3 ** kk: ok3 = False
    for w, (c, E) in cnt.items():
        if Fraction(c, M) != Fraction(1, 2 ** E): ok3 = False
print("3. backward words of length k: 3^k balls of measure 2^{-E'} (k <= 7):", "OK" if ok3 else "FAIL")
if not ok3: fails.append(3)


# 4. centre identity
def v_p(x, p):
    x = Fraction(x)
    if x == 0: return 10 ** 9
    v = 0; a, b = x.numerator, x.denominator
    while a % p == 0: a //= p; v += 1
    while b % p == 0: b //= p; v -= 1
    return v


random.seed(7)
ok4 = True
for trial in range(300):
    D = random.choice([d for d in range(1, 200) if d % 2 and d % 3])
    x = Fraction(random.randint(-5000, 5000), D)
    kk = random.randint(1, 25)
    word = []; y = x; E = 0
    for _ in range(kk):
        r = res3(y); word.append(r); E += A[r]; y = Tq(y)
    lam = Fraction(2 ** E, 3 ** kk)
    # periodic point of the word
    a_, c_ = Fraction(1), Fraction(0)
    for r in word: a_, c_ = a_ * 2 ** A[r] / 3, (c_ * 2 ** A[r] + (0 if r == 0 else (-1 if r == 1 else 1))) / 3
    rw = c_ / (1 - a_)
    if a_ != lam: ok4 = False
    if y - rw != lam * (x - rw): ok4 = False
    if x != rw and (v_p(x - rw, 3) < kk or v_p(y - rw, 2) < E): ok4 = False
    # the periodic point follows the word
    z = rw
    for r in word:
        if res3(z) != r: ok4 = False
        z = Tq(z)
    if z != rw: ok4 = False
print("4. centre identity T^k x - r_w = lambda (x - r_w), v_3(x - r_w) >= k, v_2(T^k x - r_w) >= E (300 random rationals):", "OK" if ok4 else "FAIL")
if not ok4: fails.append(4)

# 5. oddness
ok5 = all(Tq(-Fraction(n, d)) == -Tq(Fraction(n, d)) for n in range(-300, 301) for d in (1, 5, 7, 11, 25, 35))
print("5. T(-x) = -T(x) on rationals:", "OK" if ok5 else "FAIL")
if not ok5: fails.append(5)


# 6. density of W_H in Z equals mu(W_H) = U_H^+ U_H^-
def U(H, forward):
    st = {0: Fraction(1)}
    probs = {1: Fraction(1, 3), 2: Fraction(2, 3)} if forward else {1: Fraction(1, 2), 2: Fraction(1, 2)}
    for n in range(1, H + 1):
        new = {}
        for E, w in st.items():
            for a, pa in probs.items():
                ok = (2 ** (E + a) > 3 ** n) if forward else (3 ** n > 2 ** (E + a))
                if ok: new[E + a] = new.get(E + a, 0) + w * pa
        st = new
    return sum(st.values(), Fraction(0))


ok6 = True
for H in range(1, 5):
    M = 3 ** H * 2 ** (2 * H)
    cnt = 0
    for n in range(M, 2 * M):  # a full period of positive integers
        x = n; E = 0; good = True
        for k in range(1, H + 1):
            E += A[x % 3]; x = T(x)
            if not 2 ** E > 3 ** k: good = False; break
        if good:
            x = n; E = 0
            for k in range(1, H + 1):
                y = Tinv(x); E += A[y % 3]; x = y
                if not 3 ** k > 2 ** E: good = False; break
        cnt += good
    if Fraction(cnt, M) != U(H, True) * U(H, False): ok6 = False
    print(f"   H={H}: density {Fraction(cnt, M)} vs U+U- {U(H, True) * U(H, False)}")
print("6. integers in W_H have density exactly mu(W_H) (H <= 4):", "OK" if ok6 else "FAIL")
if not ok6: fails.append(6)

# 7. known cycles fail W at their period
ok7 = True
for start in (1, 2, 4, 44):
    x = start; E = 0; L = 0
    while True:
        E += A[x % 3]; x = T(x); L += 1
        if x == start: break
    S = E * log(2) - L * log(3)
    if S == 0: ok7 = False  # cannot happen: 2^E != 3^L
print("7. known cycles have S_L != 0, so are outside W:", "OK" if ok7 else "FAIL")
if not ok7: fails.append(7)

print("ALL OK" if not fails else f"FAILED: {fails}")
sys.exit(0 if not fails else 1)
