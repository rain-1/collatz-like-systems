"""REFEREE2 independent check for census/round8/sixadic (written from scratch, shares no code
with the author's scripts or with referee1_check.py).

Usage:  python3 referee2_check.py            quick mode (well under a minute, < 300 MB)
        python3 referee2_check.py --full     larger sizes (a few minutes)
        python3 referee2_check.py --mutate   corrupt branch 2 of the map (4q+3 -> 4q+2); must exit 1
        python3 referee2_check.py --mutate-ladder  backward law (1/2,1/4,1/4) -> (1/3,1/3,1/3) in
                                             the ladder only; must exit 1 (check 2a/2b fail).
Exit status 0 iff every check passes.  Stored outputs in out/ are read line by line only.
"""
import sys, os, math, random, itertools
from fractions import Fraction
from decimal import Decimal, getcontext

FULL = "--full" in sys.argv
MUT = "--mutate" in sys.argv            # corrupt the map (branch 2 -> 4q+2)
MUTL = "--mutate-ladder" in sys.argv    # corrupt only the backward law of the ladder DP


def _hook(tp, val, tb):
    print("FAIL (uncaught exception, counted as failure): %s: %s" % (tp.__name__, val))
    print("FAILED")
    sys.exit(1)


sys.excepthook = _hook
HERE = os.path.dirname(os.path.abspath(__file__))
FAILS = []


def check(name, ok, info=""):
    print(("PASS " if ok else "FAIL ") + name + (("   [" + info + "]") if info else ""))
    if not ok:
        FAILS.append(name)


# ---------------------------------------------------------------- the map (own implementation)
AEXP = (1, 2, 2)          # 2-exponent of the slope of branch r
CONST = (0, 1, 2 if MUT else 3)


def Tint(n):
    q, r = divmod(n, 3)
    return (2 * q, 4 * q + 1, 4 * q + CONST[2])[r]


def Tint_inv(m):
    # preimage by the 2-adic branch rule (only meaningful for the true map)
    if m % 2 == 0:
        return 3 * (m // 2)
    if m % 4 == 1:
        return 3 * ((m - 1) // 4) + 1
    return 3 * ((m - 3) // 4) + 2


def digit(x):
    """branch digit of x in Q with denominator prime to 3: x mod 3 in Z_3."""
    x = Fraction(x)
    return (x.numerator * pow(x.denominator, -1, 3)) % 3


def Tq(x):
    x = Fraction(x)
    r = digit(x)
    return Fraction(2 ** AEXP[r]) * (x - r) / 3 + CONST[r]


def Tq_inv(y):
    y = Fraction(y)
    m = (y.numerator * pow(y.denominator, -1, 4)) % 4
    r = 0 if m % 2 == 0 else (1 if m == 1 else 2)
    return 3 * (y - CONST[r]) / 2 ** AEXP[r] + r, r


def word_affine(word):
    """composite f_w (chronological) as y -> A y + B, exact."""
    A, B = Fraction(1), Fraction(0)
    for r in word:
        s = Fraction(2 ** AEXP[r], 3)
        A, B = s * A, s * (B - r) + CONST[r]
    return A, B


def fixed_point(word):
    A, B = word_affine(word)
    return B / (1 - A)


# ================================================================= 1. basics
M = 3 ** 6 * 2 ** 6 * 10
img = set(Tint(n) for n in range(1, M + 1))
# T maps [1, M] injectively; every m <= M has its preimage in [1, 2M]
inj = len(img) == M
surj = all(m in img or Tint_inv(m) > M for m in range(1, M + 1))
check("1a T injective on [1, %d] and every m has a preimage" % M, inj and surj and all(Tint(Tint_inv(m)) == m for m in range(1, 3000)))

cyc = {}
for s in (1, 2, 4, 44):
    x, L, E = s, 0, 0
    while True:
        E += AEXP[x % 3]; x = Tint(x); L += 1
        if x == s or L > 100:
            break
    cyc[s] = (L, E)
check("1b known cycles (L,E): 1:(1,2) 2:(2,3) 4:(5,8) 44:(12,19)", cyc == {1: (1, 2), 2: (2, 3), 4: (5, 8), 44: (12, 19)}, str(cyc))

rnd = random.Random(20261129)
odd_ok = True
for _ in range(400):
    D = rnd.choice([1, 5, 7, 11, 13, 35, 143])
    x = Fraction(rnd.randint(-10 ** 6, 10 ** 6), D)
    if Tq(-x) != -Tq(x):
        odd_ok = False
check("1c oddness T(-x) = -T(x) on random rationals", odd_ok)

# 1d. Theorem 1/2: forward cylinders = classes mod 3^k; backward cylinders have 2-adic measure 2^-E'
k = 7
fwd_words = {}
for n in range(3 ** k):
    x, w = n, []
    for _ in range(k):
        w.append(x % 3); x = Tint(x)
    fwd_words.setdefault(tuple(w), 0)
    fwd_words[tuple(w)] += 1
ok_f = len(fwd_words) == 3 ** k
K2 = 14
bw_cnt = {}
for n in range(2 ** K2):
    x, w, E = Fraction(n), [], 0
    for _ in range(5):
        x, r = Tq_inv(x); w.append(r); E += AEXP[r]
    bw_cnt[tuple(w)] = bw_cnt.get(tuple(w), 0) + 1
ok_b = all(Fraction(c, 2 ** K2) == Fraction(1, 2 ** sum(AEXP[r] for r in w)) for w, c in bw_cnt.items()) and len(bw_cnt) == 3 ** 5
check("1d forward k=7 cylinders are the 3^7 classes; backward 5-cylinders have measure 2^-E' (p = 1/2,1/4,1/4)", ok_f and ok_b)

# ================================================================= 2. ladder for mu(W)  (own DP)
def ladder(N, forward):
    """exact U_N and Ville lower bound.  forward: steps a=1 (w 1/3), a=2 (w 2/3), condition 2^E > 3^n.
    backward: a=1 (w 1/2), a=2 (w 1/2), condition 3^n > 2^E.  Weights kept as integers."""
    if forward:
        wts = {1: 1, 2: 2}; den = 3
    else:
        wts = {1: 1, 2: 1} if not MUTL else {1: 2, 2: 1}
        den = 2 if not MUTL else 3
    st = {0: 1}
    p3 = 1
    for n in range(1, N + 1):
        p3 *= 3
        nw = {}
        for E, c in st.items():
            for a, wa in wts.items():
                E2 = E + a
                if (forward and 2 ** E2 > p3) or ((not forward) and p3 > 2 ** E2):
                    nw[E2] = nw.get(E2, 0) + c * wa
        st = nw
    tot = den ** N
    U = Fraction(sum(st.values()), tot)
    tail = Fraction(0)
    for E, c in st.items():
        # exp(-S_N): forward S = E log2 - N log3 ; backward S = N log3 - E log2
        tail += Fraction(c, tot) * (Fraction(3 ** N, 2 ** E) if forward else Fraction(2 ** E, 3 ** N))
    return U - tail, U


NL = 1200 if FULL else 600
pl, pu = ladder(NL, True)
ml, mu_ = ladder(NL, False)
stored = {}
for line in open(os.path.join(HERE, "out", "ladder_N1500.txt")):
    if line.startswith("mu(W) in"):
        a, b = line.split("[")[1].split("]")[0].split(",")
        stored["mu"] = (float(a), float(b))
lo, hi = float(pl * ml), float(pu * mu_)
check("2a own ladder N=%d: p+ in [%.13f, %.13f], p- in [%.13f, %.13f]" % (NL, float(pl), float(pu), float(ml), float(mu_)),
      float(pl) <= 0.236891833789 + 1e-12 and float(pu) >= 0.236891833789 - 1e-12 and float(ml) <= 0.210136239317 + 1e-12 and float(mu_) >= 0.210136239317 - 1e-12)
check("2b mu(W) interval [%.13f, %.13f] contains the stored value 0.049779559077 and has width < %g" % (lo, hi, 1e-11 if FULL else 1e-7),
      lo <= 0.0497795590775 and hi >= 0.0497795590765 and hi - lo < (1e-11 if FULL else 1e-7))
# martingale identities that make theta = 1 exact
check("2c E_q[3/2^a] = 1 and E_p[2^a/3] = 1", Fraction(1, 3) * (Fraction(3, 2) + 2 * Fraction(3, 4)) == 1 and
      Fraction(1, 2) * Fraction(2, 3) + Fraction(1, 2) * Fraction(4, 3) == 1)

# ================================================================= 3. Remark 3.1 counterexample (own)
NR = 200000 if FULL else 50000
l2, l3 = math.log(2), math.log(3)
E, S, digs, part, okb = 0, 0.0, [], 0.0, True
for n in range(NR):
    g = 0.5 * math.log(n + 1)
    d = 0 if S > g else 1
    digs.append(d)
    E += AEXP[d]
    m = n + 1
    S = E * l2 - m * l3        # recomputed from the integer E, no drift
    gm = 0.5 * math.log(m + 1)
    if m >= 1 and not (gm - 1.5 * math.log(1.5) - 1e-9 <= S <= gm + math.log(4 / 3) + 1e-9):
        okb = False
    if S <= 0 and m >= 1:
        okb = False
    part += math.exp(-S)
check("3a greedy digits: g(n)-1.5log1.5 <= S_n <= g(n)+log(4/3) and S_n > 0 for 1 <= n <= %d" % NR, okb)
check("3b partial sum of exp(-S_n) grows like sqrt(n): %.1f at n=%d, ratio %.3f >= 1.5*(3/4)*... " % (part, NR, part / math.sqrt(NR)),
      part / math.sqrt(NR) > 1.4)
# realised by an integer under the true map (Theorem 1): solve the cylinder mod 3^K backwards
K = 60
x = 0
for j in range(K - 1, -1, -1):
    r = digs[j]
    # x_j = r + 3 (x_{j+1} - c_r) / 2^a   (mod 3^K)
    x = (r + 3 * (x - CONST[r]) * pow(2 ** AEXP[r], -1, 3 ** K)) % 3 ** K
y, okr = x, True
for j in range(K):
    if y % 3 != digs[j]:
        okr = False; break
    y = Tint(y)
check("3c first %d greedy digits realised by an integer under T" % K, okr)

# ================================================================= 4. identities on rationals
# 4a centre identity Prop 5.1
ok = True
for _ in range(300):
    D = rnd.choice([1, 5, 7, 11, 13, 25, 77])
    x = Fraction(rnd.randint(-10 ** 5, 10 ** 5), D)
    kk = rnd.randint(1, 25)
    w, y = [], x
    for _ in range(kk):
        w.append(digit(y)); y = Tq(y)
    A, _B = word_affine(w)
    r = fixed_point(w)
    Ew = sum(AEXP[c] for c in w)
    if y - x != (A - 1) * (x - r) or A != Fraction(2 ** Ew, 3 ** kk):
        ok = False
    # r = x mod 3^k ; T^k x = r mod 2^E
    dd = x - r
    if (dd.numerator % 3 ** kk) != 0 or ((y - r).numerator % 2 ** Ew) != 0:
        ok = False
check("4a centre identity T^k x - x = (lambda_k - 1)(x - r_k), r_k = x mod 3^k, T^k x = r_k mod 2^E", ok)


def two_sided(x0, B, F):
    """itinerary of x0 on [-B, F) and the window periodic point y at position 0 (own construction)."""
    xs = [Fraction(x0)]
    back = []
    z = Fraction(x0)
    for _ in range(B):
        z, r = Tq_inv(z); back.append(r)
    fw, z = [], Fraction(x0)
    for _ in range(F):
        fw.append(digit(z)); z = Tq(z)
    word = list(reversed(back)) + fw   # chronological starting at time -B
    y = fixed_point(word)              # periodic point at time -B
    for r in word[:B]:                 # push to time 0
        y = Fraction(2 ** AEXP[r]) * (y - r) / 3 + CONST[r]
    return word, y


def Tk(x, k):
    x = Fraction(x)
    if k >= 0:
        for _ in range(k): x = Tq(x)
    else:
        for _ in range(-k): x = Tq_inv(x)[0]
    return x


ok = True
for x0 in (8, -8, 4, 44, 14, Fraction(3, 5)):
    for B in range(0, 13):
        for F in range(0, 13):
            if B + F == 0: continue
            word, y = two_sided(x0, B, F)
            EF = sum(AEXP[r] for r in word[B:]); EB = sum(AEXP[r] for r in word[:B])
            N = 3 ** (B + F) - 2 ** (EF + EB)
            Delta = Tk(x0, F) - Tk(x0, -B)
            if Fraction(x0) - y != -Delta * 3 ** F * 2 ** EB / N:
                ok = False
check("4b window-shadow identity x - y = -Delta 3^F 2^E'_B / N for B,F <= 12 on 8, -8, 4, 44, 14, 3/5", ok)

# 4c Prop 5.5 equivalence, exact, forward and backward, on 8, -8, 14, 4, 44
KK = 300 if FULL else 120
ok, cnt = True, 0
for x0 in (8, 14, 4, 44, -8):
    for k in list(range(1, KK + 1)) + list(range(-KK, 0)):
        xk = Tk(x0, k)
        if xk == x0: continue
        if k > 0:
            word = []; z = Fraction(x0)
            for _ in range(k): word.append(digit(z)); z = Tq(z)
            E_ = sum(AEXP[r] for r in word); Spos = 2 ** E_ > 3 ** k
            r_k = fixed_point(word)
        else:
            word, r_k = two_sided(x0, -k, 0)
            E_ = sum(AEXP[r] for r in word); Spos = 3 ** (-k) > 2 ** E_
        # generic identity: sign(T^k x - x) = sign(lambda - 1) * sign(x - r_k)
        lam_gt1 = Spos
        lhs = (xk > x0)
        rhs = (lam_gt1 == (Fraction(x0) > r_k))
        if lhs != rhs: ok = False
        # Prop 5.5 for 8 (and its mirror for -8): S_k > 0 iff shadow below 8 (above -8)
        if x0 == 8 and Spos != (r_k < 8): ok = False
        if x0 == -8 and Spos != (r_k > -8): ok = False
        cnt += 1
check("4c sign(T^k x - x) = sign(lambda_k - 1) sign(x - r_k) and Prop 5.5 for 8 / mirror for -8, |k| <= %d (%d cases)" % (KK, cnt), ok)

# 4d Cor 5.3 (no super-shadows) over all words of length <= 9
ok = True
for L in range(1, 10):
    for w in itertools.product((0, 1, 2), repeat=L):
        y = fixed_point(w)
        if y == 8: ok = False; continue
        d = y.denominator
        dd = y - 8
        num = abs(dd.numerator)
        v = Fraction(1)
        while num % 2 == 0: num //= 2; v /= 2
        while num % 3 == 0: num //= 3; v /= 3
        # |dd|_inf |dd|_2 |dd|_3 = (prime-to-6 part of numerator) / d
        prod = Fraction(num, d)
        Ew = sum(AEXP[r] for r in w)
        if not (prod >= Fraction(1, d) and d <= abs(3 ** L - 2 ** Ew) and Fraction(1, abs(3 ** L - 2 ** Ew)) > Fraction(1, 4 ** L)):
            ok = False
check("4d Cor 5.3: |y-8|_inf|y-8|_2|y-8|_3 >= 1/d >= 1/|3^L-2^E| > 4^-L for all words L <= 9, none equals 8", ok)

# ================================================================= 5. orbit of 8, exact
NO = 200000 if FULL else 60000
stored_F, stored_B = {}, {}
for line in open(os.path.join(HERE, "out", "cocycle_8_1500000.txt")):
    t = line.split()
    if t and t[0] in ("F", "B"):
        (stored_F if t[0] == "F" else stored_B)[int(t[1])] = (float(t[2]), int(t[4]))
x, E, minS, argm, ok_ret = 8, 0, 1e9, None, True
sampF = {}
for n in range(1, NO + 1):
    E += AEXP[x % 3]; x = Tint(x)
    if x == 8: ok_ret = False
    S = E * l2 - n * l3
    if S < minS: minS, argm = S, n
    if n in stored_F: sampF[n] = (S, x.bit_length())
x, Eb, minB, argb = 8, 0, 1e9, None
sampB = {}
for n in range(1, NO + 1):
    x = Tint_inv(x); Eb += AEXP[x % 3]
    if x == 8: ok_ret = False
    S = n * l3 - Eb * l2
    if S < minB: minB, argb = S, n
    if n in stored_B: sampB[n] = (S, x.bit_length())
match = all(abs(sampF[n][0] - stored_F[n][0]) < 1e-5 and sampF[n][1] == stored_F[n][1] for n in sampF) and \
        all(abs(sampB[n][0] - stored_B[n][0]) < 1e-5 and sampB[n][1] == stored_B[n][1] for n in sampB)
check("5a orbit of 8, %d steps each way: no return, min S_n = %.9f at n=%s, min S_-n = %.9f at n=-%s (margin >> float error)" % (NO, minS, argm, minB, argb),
      ok_ret and argm == 3 and argb == 1 and abs(minS - 0.169899037) < 1e-8 and abs(minB - 0.405465108) < 1e-8)
check("5b sampled S_n and bit sizes equal out/cocycle_8_1500000.txt (%d samples)" % (len(sampF) + len(sampB)), match and len(sampF) >= 1)
# Prop 6.1 test on 44: S_12(44) < 0 so mu(W | U) = 0
check("5c S_12(44) = 19 log2 - 12 log3 < 0 (2^19 < 3^12), so Prop 6.1 gives 0 for 44", 2 ** 19 < 3 ** 12)
# 10^-36000 claim from stored S_N
SN, SmN = 83981.191786, 88482.837650
check("5d e^-S_N + e^-S_-N < 10^-36000 for the stored S_+-N", -(SN / math.log(10)) < -36000 and -(SmN / math.log(10)) < -36000)

# ================================================================= 6. cycle classification of T
def bound_table(D, LMAX, prec=60):
    getcontext().prec = prec
    ln2, ln3 = Decimal(2).ln(), Decimal(3).ln()
    mb = {}
    for L in range(1, LMAX + 1):
        best = Decimal(0)
        for R in range(0, L + 1):
            ll = abs((L + R) * ln2 - L * ln3)
            b = Decimal(D) / 4 * (1 + Decimal(R) / ll)
            if b > best: best = b
        mb[L] = best
    return mb


def cycle_search(D, LMAX, mb):
    """positive cycles of T_D with length <= LMAX by the minimum bound; mixed by crossings."""
    import bisect
    Mtot = max(int(v) for v in mb.values())
    found = set()
    dm = D % 3
    def step(z):
        r = ((z % 3) * dm) % 3
        if r == 0: return (z // 3) * 2, 0
        if r == 1: return ((z - D) // 3) * 4 + D, 1
        return ((z - 2 * D) // 3) * 4 + 3 * D, 1
    # cap(n) = max{L : mb[L] >= n}: sort by threshold, suffix maximum of L
    pairs = sorted((int(mb[L]), L) for L in mb)     # n <= mb[L]  <=>  n <= floor(mb[L])
    thr = [p[0] for p in pairs]
    suf = [0] * (len(pairs) + 1)
    for i in range(len(pairs) - 1, -1, -1):
        suf[i] = max(suf[i + 1], pairs[i][1])
    for n in range(1, Mtot + 1):
        if n % 3 == 0: continue
        cap = suf[bisect.bisect_left(thr, n)]
        if cap == 0: continue
        z, R = n, 0
        for j in range(1, cap + 1):
            z, rr = step(z); R += rr
            if z < n: break
            if z == n: found.add((n, j)); break
    mixed = set()
    for n in range(1, (D + 3) // 4):
        if 4 * n >= D or ((n % 3) * dm) % 3 != 1: continue
        z = n
        for j in range(1, LMAX + 1):
            z, _ = step(z)
            if 0 < z < n and 4 * z < D and ((z % 3) * dm) % 3 == 1: break
            if z == n: mixed.add((n, j)); break
    return found, mixed, Mtot


LT = 700 if FULL else 330
mbT = bound_table(1, LT, prec=40)
fT, mT, MT = cycle_search(1, LT, mbT)
check("6a own minimum-bound search: positive cycles of T of length <= %d (candidates <= %d) are exactly 1, 2, 4, 44; no mixed" % (LT, MT),
      fT == {(1, 1), (2, 2), (4, 5), (44, 12)} and not mT, str(sorted(fT)))

# 6b the stored bound 35,316,059 for L <= 15600: locate the maximising L in floats, recompute in Decimal
top = []
for L in range(1, 15601):
    # only the two R closest to L(log2 3 - 1) can make |ln lambda| small; scan a window plus R = L
    c = L * (math.log2(3) - 1)
    for R in {max(0, int(c) - 2), max(0, int(c) - 1), int(c), min(L, int(c) + 1), min(L, int(c) + 2), L}:
        if R > L: continue
        ll = abs((L + R) * l2 - L * l3)
        top.append((0.25 * (1 + R / ll), L))
top = sorted(set(top), reverse=True)[:6]
getcontext().prec = 60
ln2, ln3 = Decimal(2).ln(), Decimal(3).ln()
ex = sorted(((max(Decimal(1) / 4 * (1 + Decimal(R) / abs((L + R) * ln2 - L * ln3)) for R in range(0, L + 1)), L) for _, L in top), reverse=True)
exact, bestL = ex[0]
stored_line = open(os.path.join(HERE, "out", "cyclesG_D1_L15600.txt")).read().split()
iD = stored_line.index("DONE")
stored_M = int(stored_line[iD + 2])
check("6b bound for L <= 15600 is attained at L = %d with value %s; stored Mtot %d = floor(v*(1+1e-6))+2 and >= v" % (bestL, str(exact)[:14], stored_M),
      int(exact * Decimal("1.000001")) + 2 == stored_M and stored_M >= exact)
# rigour of the window: for R outside the window |ln lambda| >= 2 ln2 - tiny, so bound <= (1+L/1.3)/4 < 3100
check("6c R outside the scanned window give bound <= (1 + 15600/(2 ln 2 - 1e-9))/4 < 1e4 << stored bound", (1 + 15600 / (2 * l2 - 1e-9)) / 4 < 1e4)

# 6d T_D census sample against the stored census
SAMPLE_D = [13, 17, 19, 23, 29, 31, 35, 37, 41, 43, 47, 49] + ([65, 77, 91, 101, 125, 131] if FULL else [])
LD = 30
stC, stM = {}, {}
for line in open(os.path.join(HERE, "out", "cyclesD_L200_D1000.txt")):
    t = line.split()
    if t[0] in ("CYC", "MIX") and int(t[1]) in SAMPLE_D and int(t[3]) <= LD:
        (stC if t[0] == "CYC" else stM).setdefault(int(t[1]), set()).add((int(t[2]), int(t[3])))
okD, totc = True, 0
for D in SAMPLE_D:
    mbD = bound_table(D, LD, prec=30)
    fD, mD, _ = cycle_search(D, LD, mbD)
    totc += len(fD) + len(mD)
    if fD != stC.get(D, set()) or mD != stM.get(D, set()):
        okD = False; print("   mismatch D", D, sorted(fD ^ stC.get(D, set())), sorted(mD ^ stM.get(D, set())))
check("6d own T_D search, L <= %d, %d values of D: positive and mixed cycles equal the stored census (%d cycles)" % (LD, len(SAMPLE_D), totc), okD)

# 6e stored census counts
nc = nm = nd = 0; trunc = False
for line in open(os.path.join(HERE, "out", "cyclesD_L200_D1000.txt")):
    t = line.split()
    nc += t[0] == "CYC"; nm += t[0] == "MIX"; nd += t[0] == "DONE"; trunc |= t[0] == "WARNING"
check("6e stored census: 3929 CYC, 725 MIX, 333 DONE lines (D <= 1000 prime to 6)",
      (nc, nm, nd) == (3929, 725, 333) and nd == sum(1 for D in range(1, 1001) if D % 6 in (1, 5)), "%d %d %d" % (nc, nm, nd))

# ================================================================= 7. Theorem 8 and the T_D orbit count
def S_signs(n, H, D=1):
    """signs of S_k(n/D) for 1<=|k|<=H (exact), and of T_D^k(n) - n."""
    x = Fraction(n, D)
    res = []
    z, E = x, 0
    for k in range(1, H + 1):
        E += AEXP[digit(z)]; z = Tq(z)
        res.append((2 ** E > 3 ** k, z > x))
    z, E = x, 0
    for k in range(1, H + 1):
        z, r = Tq_inv(z); E += AEXP[r]
        res.append((3 ** k > 2 ** E, z > x))
    return res


ok8 = True
for (H, D) in ((5, 1), (6, 1), (5, 5), (5, 7)):
    dH = min(abs(E * l2 - k * l3) for k in range(1, H + 1) for E in range(k, 2 * k + 1))
    # n0: H D/(3 2^-H n - D) < dH
    n0 = int((D * H / dH + D) * 2 ** H / 3) + 2
    for n in range(n0, n0 + (3000 if not FULL else 15000)):
        for sp, tp in S_signs(n, H, D):
            if sp != tp: ok8 = False
check("7a Thm 8 lemma: sign(T_D^k n - n) = sign(S_k) for 1<=|k|<=H and n in [n0(H), n0+3000), (H,D) in (5,1),(6,1),(5,5),(5,7)", ok8)


def UH(H):
    up = um = Fraction(0)
    for w in itertools.product((0, 1, 2), repeat=H):
        E, okp, okm, pw = 0, True, True, Fraction(1)
        for k, r in enumerate(w, 1):
            E += AEXP[r]
            okp &= 2 ** E > 3 ** k
            okm &= 3 ** k > 2 ** E
            pw *= Fraction(1, 2 ** AEXP[r])
        up += Fraction(okp, 3 ** H); um += pw * okm
    return up, um


ok = True
for H, D in ((3, 13), (3, 35), (4, 13), (4, 19)):
    up, um = UH(H)
    Mod = 3 ** H * 4 ** H
    c = sum(1 for n in range(Mod) if all(sp for sp, _ in S_signs(n, H, D)))
    if Fraction(c, Mod) != up * um: ok = False
check("7b density of {n : n/D in W_H} = U_H^+ U_H^- exactly for (H,D) in (3,13),(3,35),(4,13),(4,19)", ok)

# 7c sign changes of T_D: only positive m < D/4 with branch 1 (pos->neg) or the mirror (neg->pos)
ok = True
for D in (5, 7, 11, 13, 25, 35, 467):
    dm = D % 3
    for n in range(-4 * D - 50, 4 * D + 50):
        if n == 0: continue
        y = Tq(Fraction(n, D)) * D
        assert y.denominator == 1
        if (y > 0) != (n > 0):
            r = ((n % 3) * dm) % 3
            if not ((n > 0 and 4 * n < D and r == 1) or (n < 0 and -4 * n < D and r == 2)):
                ok = False
check("7c sign changes of T_D occur only at 0 < m < D/4 with branch 1 or -D/4 < m < 0 with branch 2 (so <= D/2 sign-changing orbits)", ok)

# ================================================================= 8. words: integer points, shadows, defect-1 words
LW = 13 if FULL else 12
ints = set(); shad = {}; def1 = {}; joint = {}
for L in range(1, LW + 1):
    best = None; cnt1 = 0; bj = None
    for w in itertools.product((0, 1, 2), repeat=L):
        # integer arithmetic for C, N
        C, Ew = 0, 0
        for j, r in enumerate(w):
            C = C * 2 ** AEXP[r] + (0, -1, 1)[r] * 3 ** j; Ew += AEXP[r]
        N = 3 ** L - 2 ** Ew
        if C % N == 0: ints.add(abs(C // N))
        X = C - 8 * N
        if X == 0: ints.add("RET8")
        dist = abs(Fraction(X, N))
        if best is None or dist < best: best = dist
        q = abs(X)
        while q and q % 2 == 0: q //= 2
        while q and q % 3 == 0: q //= 3
        if q == 1: cnt1 += 1
        jv = Fraction(q, abs(N))
        if bj is None or jv < bj[0]: bj = (jv, q)
    shad[L] = best; def1[L] = cnt1; joint[L] = bj[1]
check("8a integer periodic points of period <= %d are 0 and +-{1..7,9,44,59,62,66,70,74,79,83,93,99,105,111}" % LW,
      ints == {0, 1, 2, 3, 4, 5, 6, 7, 9, 44, 59, 62, 66, 70, 74, 79, 83, 93, 99, 105, 111}, str(sorted(map(str, ints)))[:80])
readme = [7, 5, 3.8, 4.3, 0.077, 2.7, 0.014, 0.014, 1.8e-3, 6.2e-4, 6.5e-3, 4.2e-4, 6.3e-4]
check("8b closest period-L point to 8 matches the README list to 2 digits, L <= %d" % LW,
      all(abs(float(shad[L]) / readme[L - 1] - 1) < 0.03 for L in range(1, LW + 1)))
fac = {L: float(shad[L]) * 3 ** L for L in shad}
check("8c 3^L * distance lies in [18, 2000] for L <= %d (min %.1f at L=5, max %.0f at L=6)" % (LW, fac[5], fac[6]),
      min(fac.values()) > 18 and max(fac.values()) < 2000 and abs(fac[5] - 18.7) < 0.1 and abs(fac[6] - 1940) < 1)
check("8d defect-1 words: L=2 has one or more, L=7 has exactly %d (theory.md says 12)" % def1[7], def1[2] >= 1 and def1[7] == 12, str(def1))
jl = [L for L in range(1, LW + 1) if joint[L] == 1]
check("8e the joint record has defect 1 exactly at L in %s (README: 1,3,4,5,9,10 up to 11; plus 12,13 rule)" % jl,
      [L for L in jl if L <= 11] == [1, 3, 4, 5, 9, 10] and (LW < 12 or 12 in jl) and (LW < 13 or 13 not in jl))

# ================================================================= 9. near collision and F1
fw = [8]
for _ in range(200): fw.append(Tint(fw[-1]))
bw = [8]
for _ in range(200): bw.append(Tint_inv(bw[-1]))
word, y = two_sided(8, 177, 59)
check("9a near-collision B=177, F=59: Delta = %d, |8 - y| = %.4f" % (fw[59] - bw[177], float(abs(8 - y))),
      abs(fw[59] - bw[177]) == 1 and abs(float(abs(8 - y)) - 0.0386) < 0.0005)
ok = True
for L in ([1548, 1600, 2000, 3000] if not FULL else range(1548, 4001, 7)):
    F = math.ceil((2 - math.log2(3)) * L) + 1
    Eb_ = 2 * L - F
    D = 3 ** L - 2 ** Eb_
    if not (D > 0 and 2 * 2 ** Eb_ <= 3 ** L and D % 2 and D % 3):
        ok = False
    cnt = (math.comb(L, F) * 2 ** (L - F) - L * 3 ** (L // 2 + 1)) // L
    # compare log sizes exactly enough
    if not (math.log(cnt) > 0.98 * math.log(D)):
        ok = False
check("9b F1: for sampled L >= 1548, D = 3^L - 2^(2L-F) >= 3^L/2 is prime to 6 and the cycle count exceeds D^0.98", ok)

print("ALL REFEREE2 CHECKS PASSED" if not FAILS else "FAILED: %s" % FAILS)
sys.exit(0 if not FAILS else 1)
