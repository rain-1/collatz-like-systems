"""Referee 1 (second pass): independent checks of census/round8/sixadic, written from scratch.

Shares no code with the author's scripts; reads only the stored files out/cyclesD_L200_D1000.txt and
out/words_L22_D1000.txt / out/cocycle_8_1500000.txt / out/ladder_N1500.txt (streamed, line by line)
to compare against.  Exit 0 iff every check passes; every failed check prints FAIL and the exit
code is 1.

Usage: python3 referee1_check.py [--full] [--mutate]
  default : quick mode (about one to two minutes, < 1 GB)
  --full  : ladder at N = 1500, exact orbit of 8 to 1.5e6 steps in both directions, words to L = 13
  --mutate: replaces branch 2 by T(3q+2) = 4q+2 (not a bijection); several checks must then FAIL.
"""
import sys, random, math
from fractions import Fraction
from collections import defaultdict
from decimal import Decimal, getcontext

FULL = "--full" in sys.argv
MUT = "--mutate" in sys.argv
getcontext().prec = 60
L2 = math.log(2.0); L3 = math.log(3.0)
FAILS = []


def _hook(t, v, tb):
    import traceback; traceback.print_exception(t, v, tb)
    print("FAIL (uncaught exception) -- exit 1"); sys.exit(1)


sys.excepthook = _hook


def check(name, ok, info=""):
    print(("PASS " if ok else "FAIL ") + name + (("  [" + info + "]") if info else ""))
    if not ok:
        FAILS.append(name)


# ---------------------------------------------------------------- the map, on integers and on Z_(6)
AEXP = (1, 2, 2)           # slope 2^a / 3 on branch r
CST = (0, 1, 3 if not MUT else 2)


def T(n):
    q, r = divmod(n, 3)
    return (2 * q, 4 * q + 1, 4 * q + CST[2])[r]


def Tinv(n):  # inverse of the true map (independent formula: solve T(m) = n)
    if n % 2 == 0:
        return 3 * (n // 2)
    if n % 4 == 1:
        return 3 * ((n - 1) // 4) + 1
    return 3 * ((n - 3) // 4) + 2


def digit(x):  # 3-adic residue of a rational with denominator prime to 3
    x = Fraction(x)
    return (x.numerator * pow(x.denominator, -1, 3)) % 3


def Tq(x):  # T on rationals with denominator prime to 6, as the affine branch f_r
    r = digit(x)
    return Fraction(2 ** AEXP[r]) * (Fraction(x) - r) / 3 + CST[r]


def Tq_inv(y):  # branch is decided 2-adically: 0 mod 2 -> r=0, 1 mod 4 -> r=1, 3 mod 4 -> r=2
    y = Fraction(y)
    m4 = (y.numerator * pow(y.denominator, -1, 4)) % 4
    r = 0 if m4 % 2 == 0 else (1 if m4 == 1 else 2)
    return 3 * (y - CST[r]) / 2 ** AEXP[r] + r, r


# ---------------------------------------------------------------- 1. bijectivity and known cycles
M = 30000
img = [T(n) for n in range(1, M + 1)]
ok = len(set(img)) == M and all(Tinv(T(n)) == n for n in range(1, M + 1)) and all(T(Tinv(n)) == n for n in range(1, M + 1))
check("1a T is a bijection of Z_{>0} on [1,30000] (T o Tinv = Tinv o T = id)", ok)


def cycle_of(n, cap=100):
    x, E, L = n, 0, 0
    while True:
        E += AEXP[x % 3]; x = T(x); L += 1
        if x == n:
            return L, E
        if L > cap:
            return None


cyc = {s: cycle_of(s) for s in (1, 2, 4, 44)}
check("1b known cycles (1),(2 3),(4 5 7 9 6),12-cycle of 44 with E = 2,3,8,19",
      cyc == {1: (1, 2), 2: (2, 3), 4: (5, 8), 44: (12, 19)}, str(cyc))
orbit44 = set(); x = 44
for _ in range(12):
    orbit44.add(x); x = T(x)
check("1c 44 is the minimum of its cycle and S_12(44) = 19 log2 - 12 log3 < 0", min(orbit44) == 44 and 2 ** 19 < 3 ** 12)
ok = all(Tq(-Fraction(n, d)) == -Tq(Fraction(n, d)) for n in range(-200, 201) for d in (1, 5, 7, 13, 35))
check("1d oddness T(-x) = -T(x) on rationals (Lemma 1.2)", ok)
ok = True
for n in range(-300, 301):
    for d in (1, 5, 7, 11):
        x = Fraction(n, d); y = Tq(x); xb, _ = Tq_inv(y)
        if xb != x: ok = False
check("1e T on Q_(6) inverted by the 2-adic branch rule (Thm 1(a) on rationals)", ok)

# level-wise: each class (x3 mod 3^{k+1}, x2 mod 2^j) is mapped onto one class (mod 3^k, mod 2^{j+a});
# refine to the common level 2^{j+2}: the images must tile Z/3^k x Z/2^{j+2} exactly once (Jacobian 3/2^a)
k, j = 4, 5
cnt = defaultdict(int)
for u in range(3 ** (k + 1)):
    r = u % 3; a = AEXP[r]
    i3 = (2 ** a * ((u - r) // 3) + CST[r]) % 3 ** k
    for v in range(2 ** j):
        i2 = (2 ** a * (((v - r) * pow(3, -1, 2 ** j)) % 2 ** j) + CST[r]) % 2 ** (j + a)
        for t in range(2 ** (2 - a)):
            cnt[(i3, i2 + t * 2 ** (j + a))] += 1
check("1f images of level classes tile Z/3^4 x Z/2^7 exactly once (bijectivity, Jacobian 3/2^a)",
      len(cnt) == 3 ** k * 2 ** (j + 2) and set(cnt.values()) == {1}, f"{len(cnt)} cells, multiplicities {sorted(set(cnt.values()))}")

# ---------------------------------------------------------------- 2. martingale identities and mu(W)
check("2a E_q[3/2^a] = 1 and E_p[2^a/3] = 1 (theta = 1 exact Lundberg exponent)",
      Fraction(1, 3) * (Fraction(3, 2) + Fraction(3, 4) * 2) == 1 and Fraction(1, 2) * Fraction(2, 3) + Fraction(1, 4) * Fraction(4, 3) * 2 == 1)


def ladder(N):
    """exact rational upper/lower bounds for p_+ and p_- with integer state counts."""
    # forward: each word of length n has probability 3^{-n}; state = E; keep counts of words
    st = {0: 1}; p3 = 1
    for n in range(1, N + 1):
        p3 *= 3; new = defaultdict(int)
        for E, c in st.items():
            new[E + 1] += c; new[E + 2] += 2 * c   # digit 0 (a=1) once, digits 1,2 (a=2) twice
        st = {E: c for E, c in new.items() if (1 << E) > p3}
    Up = Fraction(sum(st.values()), p3)
    Emax = max(st); tail = Fraction(sum(c << (Emax - E) for E, c in st.items()), 1 << Emax)  # sum c 3^-N 3^N/2^E
    Lp = Up - tail
    # backward: digit 0 prob 1/2 (a=1), digits 1,2 prob 1/4 each (a=2): a word with E' has prob 2^{-E'}
    st = {0: 1}; p3 = 1
    for n in range(1, N + 1):
        p3 *= 3; new = defaultdict(int)
        for E, c in st.items():
            new[E + 1] += c; new[E + 2] += 2 * c
        st = {E: c for E, c in new.items() if p3 > (1 << E)}
    Emax = max(st)
    Um = Fraction(sum(c << (Emax - E) for E, c in st.items()), 1 << Emax)
    tail = Fraction(sum(st.values()), p3)   # sum c 2^{-E'} * 2^{E'}/3^N
    Lm = Um - tail
    return Lp, Up, Lm, Um


NL = 1500 if FULL else 500
Lp, Up, Lm, Um = ladder(NL)
lo, hi = Lp * Lm, Up * Um
print(f"     N={NL}: p+ in [{float(Lp):.13f},{float(Up):.13f}] p- in [{float(Lm):.13f},{float(Um):.13f}] mu(W) in [{float(lo):.13f},{float(hi):.13f}]")
ok = Lp <= Up and Lm <= Um and abs(float(hi) - 0.049779559077) < 5e-12 and abs(float(Up) - 0.236891833789) < 5e-12 and abs(float(Um) - 0.210136239317) < 5e-12
if NL < 1500:  # at N=500 the interval need only contain the stated values
    ok = float(lo) <= 0.049779559077 + 1e-12 and 0.049779559077 - 1e-12 <= float(hi) and float(Lp) <= 0.2368918337891 and float(Up) >= 0.236891833788
check("2b mu(W) = p+ p- = 0.236891833789 x 0.210136239317 = 0.049779559077 (exact ladder)", ok)
if FULL:
    check("2c at N=1500 lower and upper bounds agree to 12 digits", float(hi - lo) < 1e-12, f"width {float(hi - lo):.2e}")

# density of integers in W_H = U_H^+ U_H^-  (Thm 8), my own enumeration over a full period
def U(H, fwd):
    st = {0: Fraction(1)}
    for n in range(1, H + 1):
        new = defaultdict(Fraction)
        for E, w in st.items():
            for a, pa in ((1, Fraction(1, 3) if fwd else Fraction(1, 2)), (2, Fraction(2, 3) if fwd else Fraction(1, 2))):
                if (2 ** (E + a) > 3 ** n) if fwd else (3 ** n > 2 ** (E + a)):
                    new[E + a] += w * pa
        st = new
    return sum(st.values(), Fraction(0))


def in_WH(n, H):
    x, E = n, 0
    for kk in range(1, H + 1):
        E += AEXP[x % 3]; x = T(x)
        if not (1 << E) > 3 ** kk: return False
    x, E = n, 0
    for kk in range(1, H + 1):
        x = Tinv(x); E += AEXP[x % 3]
        if not 3 ** kk > (1 << E): return False
    return True


ok = True; info = []
for H in range(1, 6 if FULL else 5):
    Mod = 3 ** H * 4 ** H
    c = sum(in_WH(n, H) for n in range(7 * Mod, 8 * Mod))
    ok &= Fraction(c, Mod) == U(H, True) * U(H, False); info.append(f"H{H}:{c}/{Mod}")
check("2d density of W_H in Z equals U_H^+ U_H^- (Thm 8, H <= 4 or 5)", ok, " ".join(info))

# ---------------------------------------------------------------- 3. Theorem 8 lemma, exact, above n_0(H)
H = 8
dH = min(abs(E * L2 - kk * L3) for kk in range(1, H + 1) for E in range(kk, 2 * kk + 1))
n0 = math.ceil((H / dH + 1) * 2 ** H / 3) + 1
bad = 0; nmin = 0
for n in range(n0, n0 + 20000):
    seg = [n]; x = n
    for _ in range(H): x = T(x); seg.append(x)
    x = n
    for _ in range(H): x = Tinv(x); seg.append(x)
    ismin = all(v > n for v in seg[1:])
    if ismin:
        nmin += 1
        if not in_WH(n, H): bad += 1
check(f"3a every horizon-{H} segment minimum n in [n0, n0+2e4), n0={n0}, lies in W_H", bad == 0, f"{nmin} minima, {bad} outside W_H")
# evidence: real minima vs cocycle minima for small n (not covered by the proof)
Hs = 300; X = 20000 if not FULL else 100000
same = 0; rm_count = 0
for n in range(1, X + 1):
    rm = True; cm = True
    x, E = n, 0
    for kk in range(1, Hs + 1):
        E += AEXP[x % 3]; x = T(x)
        if x <= n: rm = False
        if E * L2 - kk * L3 <= 0: cm = False
        if not rm and not cm: break
    if rm or cm:
        x, E = n, 0
        for kk in range(1, Hs + 1):
            x = Tinv(x); E += AEXP[x % 3]
            if x <= n: rm = False
            if kk * L3 - E * L2 <= 0: cm = False
            if not rm and not cm: break
    same += (rm == cm); rm_count += rm
check(f"3b (evidence) real segment minima == W_H membership for n <= {X}, H = {Hs}", same == X, f"density {rm_count / X:.5f}")

# ---------------------------------------------------------------- 4. words: periodic points, integers, D-census
LW = 13 if FULL else 12
ints = set(); best = {}; joint1 = set(); bestq = {}
pts = defaultdict(lambda: defaultdict(int))   # pts[L][d] = number of words of length L with reduced denominator d (d <= 1000)
stack = [(0, 0, 0)]   # (length, E, C) with f_w(y) = (2^E y + C)/3^len
P3 = [3 ** i for i in range(LW + 1)]
while stack:
    l, E, C = stack.pop()
    if l >= 1:
        N = P3[l] - (1 << E)
        g = math.gcd(C, N); d = abs(N) // g
        if d == 1: ints.add(C // N)
        if d <= 1000: pts[l][d] += 1
        num = C - 8 * N
        if num == 0: print("RETURN OF 8 at length", l)
        dist = abs(Fraction(num, N))
        if l not in best or dist < best[l]: best[l] = dist
        q = abs(num)
        while q % 2 == 0: q //= 2
        while q % 3 == 0: q //= 3
        if q == 1: joint1.add(l)
        if l not in bestq or Fraction(q, abs(N)) < bestq[l][0]: bestq[l] = (Fraction(q, abs(N)), q)
    if l < LW:
        stack.append((l + 1, E + 1, 2 * C))
        stack.append((l + 1, E + 2, 4 * C - P3[l]))
        stack.append((l + 1, E + 2, 4 * C + P3[l]))
known = {0, 1, 2, 3, 4, 5, 6, 7, 9, 44, 59, 62, 66, 70, 74, 79, 83, 93, 99, 105, 111}
check(f"4a integer periodic points of period <= {LW} are 0, the 4 known cycles and mirrors", {abs(v) for v in ints} == known and all(-v in ints for v in ints), str(sorted(ints)))
stated = [7, 5, 3.8, 4.3, 0.077, 2.7, 0.014, 0.014, 1.8e-3, 6.2e-4, 6.5e-3, 4.2e-4, 6.3e-4]
ok = all(abs(float(best[l]) / stated[l - 1] - 1) < 0.06 for l in range(1, LW + 1))
check("4b closest period-L point to 8 (README spectrum, L <= LW)", ok, " ".join(f"{float(best[l]):.2g}" for l in range(1, LW + 1)))
optL = sorted(l for l in bestq if l <= 12 and bestq[l][1] == 1)
check("4c the best joint approximation (min |C-8N|_6'/|N|) has defect 1 exactly at L in {1,3,4,5,9,10,12} (L<=12)",
      optL == [1, 3, 4, 5, 9, 10, 12], f"best-word defect-1 L = {optL}; ANY defect-1 word exists at L = {sorted(l for l in joint1 if l <= 12)} (README wording)")


def mobius(n):
    res, p = 1, 2
    while p * p <= n:
        if n % p == 0:
            n //= p
            if n % p == 0: return 0
            res = -res
        p += 1
    return -res if n > 1 else res


Ds = [D for D in range(1, 1001) if D % 6 in (1, 5)]
mine = {}
for D in Ds:
    per = {l: sum(c for d, c in pts[l].items() if D % d == 0) for l in range(1, 13)}
    for l in range(1, 13):
        ex = sum(mobius(l // e) * per[e] for e in range(1, l + 1) if l % e == 0)
        assert ex % l == 0
        mine[(D, l)] = ex // l
stored = defaultdict(int)
with open("out/cyclesD_L200_D1000.txt") as fh:
    for line in fh:
        t = line.split()
        if t[0] in ("CYC", "MIX") and int(t[3]) <= 12:
            stored[(int(t[1]), int(t[3]))] += 2 if t[0] == "CYC" else 1
for D in Ds: stored[(D, 1)] += 1   # the fixed point 0
diff = [(k, mine[k], stored[k]) for k in mine if mine[k] != stored[k]]
check("4d my word enumeration (Moebius) == stored cyclesD census, all D <= 1000, L <= 12", not diff, str(diff[:5]))

# ---------------------------------------------------------------- 5. my own minimum-bound cycle search
def bound_table(D, LMAX):
    mb = {}
    th = math.log(3) / math.log(2) - 1
    for L in range(1, LMAX + 1):
        b = 0
        Rs = {max(0, min(L, int(math.floor(L * th)) + e)) for e in (-1, 0, 1, 2)}
        for R in Rs:
            ll = abs(Decimal(L + R) * Decimal(2).ln() - Decimal(L) * Decimal(3).ln())
            b = max(b, (Decimal(D) / 4) * (1 + Decimal(R) / ll))
        mb[L] = int(b) + 1
    return mb


def cycles_D(D, LMAX):
    """positive cycles (minimum m <= (D/4)(1 + R/|ln lambda|)) and mixed cycles of T_D, in numerators."""
    mb = bound_table(D, LMAX); Mt = max(mb.values())
    capL = {}
    caps = sorted(mb.items())
    def step(x):
        r = (x % 3) * (D % 3) % 3
        if r == 0: return (x // 3) * 2, 0
        if r == 1: return ((x - D) // 3) * 4 + D, 1
        return ((x - 2 * D) // 3) * 4 + 3 * D, 1
    found = set()
    suf = {LMAX + 1: 0}
    for L in range(LMAX, 0, -1): suf[L] = max(mb[L], suf[L + 1])
    cap = LMAX
    for n in range(1, Mt + 1):
        while cap >= 1 and suf[cap] < n: cap -= 1
        if cap == 0: break
        if (n % 3) * (D % 3) % 3 == 0: continue
        x = n; R = 0
        for jj in range(1, cap + 1):
            x, rr = step(x); R += rr
            if x < n: break
            if x == n: found.add(("CYC", n, jj, R)); break
    for n in range(1, (D + 3) // 4):
        if 4 * n >= D or (n % 3) * (D % 3) % 3 != 1: continue
        x = n; R = 0; orb = []
        for jj in range(1, LMAX + 1):
            x, rr = step(x); R += rr; orb.append(x)
            if x == n:
                c = min(v for v in orb if v > 0 and 4 * v < D and (v % 3) * (D % 3) % 3 == 1)
                found.add(("MIX", c, jj, R)); break
    return found, Mt


Lc = 664 if not FULL else 1000
cy, Mt = cycles_D(1, Lc)
check(f"5a my search: positive cycles of T with L <= {Lc} are exactly 1, 2, 4, 44 (bound {Mt})",
      {(c[1], c[2]) for c in cy} == {(1, 1), (2, 2), (4, 5), (44, 12)}, str(sorted(cy)))
# bound table of the long run, recomputed (two candidate R per L)
th = math.log(3) / math.log(2) - 1
def maxbound(LMAX):
    bb = 0
    for L in range(1, LMAX + 1):
        for R in (int(L * th), int(L * th) + 1):
            ll = abs((L + R) * L2 - L * L3)
            bb = max(bb, (1 + R / ll) / 4)
    return bb
b3000, b15600 = maxbound(3000), maxbound(15600)
check("5b minimum bounds: 2227744 (L<=3000), 35316059 (L<=15600) = floor(b*(1+1e-6))+2", int(b3000 * 1.000001) + 2 == 2227744 and int(b15600 * 1.000001) + 2 == 35316059,
      f"{b3000:.1f} {b15600:.1f}")
stored = defaultdict(set)
SAMPLE = (5, 7, 11, 13, 25, 467) if FULL else (5, 7, 11, 13, 25)
with open("out/cyclesD_L200_D1000.txt") as fh:
    for line in fh:
        t = line.split()
        if t[0] in ("CYC", "MIX") and int(t[1]) in SAMPLE and int(t[3]) <= 30:
            stored[int(t[1])].add((t[0], int(t[2]), int(t[3]), int(t[4])))
ok = True; info = []
for D in SAMPLE:
    cy, _ = cycles_D(D, 30)
    ok &= cy == stored[D]; info.append(f"D{D}:{len(cy)}")
check("5c my search for T_D, L <= 30, equals the stored census (positive and mixed)", ok, " ".join(info))

# ---------------------------------------------------------------- 6. centre identity, Prop 5.5 equivalence, window shadows
def fw_word_point(word):
    E = 0; C = 0
    for l, r in enumerate(word):
        a = AEXP[r]; s = (0, -1, 1)[r]
        C = (C << a) + s * 3 ** l; E += a
    return Fraction(C, 3 ** len(word) - 2 ** E), E


def itinerary(x, F, B):
    fw = [x]; dg = []
    for _ in range(F): dg.append(digit(fw[-1])); fw.append(Tq(fw[-1]))
    bw = [x]; bd = []
    for _ in range(B):
        y, r = Tq_inv(bw[-1]); bd.append(r); bw.append(y)
    return fw, dg, bw, bd


ok = True
random.seed(11)
for _ in range(200):
    D = random.choice([1, 5, 7, 11, 13, 35]); x = Fraction(random.randint(-3000, 3000), D); kk = random.randint(1, 30)
    fw, dg, _, _ = itinerary(x, kk, 0)
    rk, E = fw_word_point(dg)
    lam = Fraction(2 ** E, 3 ** kk)
    if fw[kk] - rk != lam * (x - rk) or fw[kk] - x != (lam - 1) * (x - rk): ok = False
    z = rk
    for r in dg:
        if digit(z) != r: ok = False
        z = Tq(z)
    if z != rk: ok = False
check("6a centre identity T^k x - x = (lambda_k - 1)(x - r_k) and r_k follows the word (200 rationals)", ok)
# Prop 5.5 equivalence on 8, -8, 4, 44 for k <= 150 (exact rationals)
res = {}
for x0 in (8, -8, 4, 44, 14):
    fw, dg, bw, bd = itinerary(Fraction(x0), 150, 150)
    agree = True; inW = True
    for kk in range(1, 151):
        rk, E = fw_word_point(dg[:kk]); S = (1 << E) > 3 ** kk
        inW &= S
        if fw[kk] != x0:
            pred = (rk < x0) if x0 > 0 else (rk > x0)  # for -8 mirror: shadow above -8
            if pred != S: agree = False
        else:
            if rk != x0: agree = False
        # backward one-sided shadow: periodise the window [-k, 0)
        wb = list(reversed(bd[:kk]))            # chronological order starting at T^{-k} x
        z, Eb = fw_word_point(wb)
        for r in wb: z = Tq(z)                 # move from position -k to position 0
        Sb = 3 ** kk > (1 << Eb)
        inW &= Sb
        if bw[kk] != x0:
            pred = (z < x0) if x0 > 0 else (z > x0)
            if pred != Sb: agree = False
        elif z != x0:
            agree = False
    res[x0] = (agree, inW)
check("6b Prop 5.5 equivalence (S_k>0 <=> shadow below x) holds for 8, 4, 44, 14 and mirrored for -8 (|k|<=150)",
      all(v[0] for v in res.values()), str(res))
check("6c 8, -8 in W_150; 4 and 44 NOT in W_150 (no proof that a cycle escapes)", res[8][1] and res[-8][1] and not res[4][1] and not res[44][1])
# window shadow identity computed from the periodic word, not from the identity
ok = True
for x0 in (8, 44, -8, 4):
    fw, dg, bw, bd = itinerary(Fraction(x0), 40, 40)
    for B in range(0, 21):
        for F in range(0, 21):
            if B + F == 0: continue
            word = list(reversed(bd[:B])) + dg[:F]
            z, Etot = fw_word_point(word)
            for r in word[:B]: z = Tq(z)
            Eb = sum(AEXP[r] for r in bd[:B]); N = 3 ** (B + F) - 2 ** Etot
            Delta = fw[F] - bw[B]
            if x0 - z != Fraction(-Delta * 3 ** F * 2 ** Eb, N): ok = False
            if x0 in (44,) and (B + F) % 12 == 0 and z != 44: ok = False
            if x0 in (4,) and (B + F) % 5 == 0 and z != 4: ok = False
check("6d window-shadow identity x - y = -Delta 3^F 2^E'_B / N, y built from the periodic word (B,F <= 20; 8, -8, 4, 44)", ok)
# the near-collision at L = 236 and L = 901
xx = 8; f = [8]
for _ in range(500): f.append(T(f[-1]))
b = [8]
for _ in range(500): b.append(Tinv(b[-1]))
d236 = f[59] - b[177]
def shadow_dist(B, F):
    fw_, dg, bw_, bd = itinerary(Fraction(8), F, B)
    word = list(reversed(bd)) + dg
    z, _ = fw_word_point(word)
    for r in word[:B]: z = Tq(z)
    return abs(8 - z)
s236 = shadow_dist(177, 59); s901 = shadow_dist(496, 405)
check("6e window shadow (B,F)=(177,59): Delta = +-1, distance 0.039; (496,405): distance about 0.048",
      abs(d236) == 1 and abs(float(s236) - 0.0386) < 0.001 and abs(math.log10(float(s901)) + 1.316) < 0.01, f"{float(s236):.4f} {float(s901):.4f}")
itin = [];
x = 8
for _ in range(13): itin.append(x % 3); x = T(x)
check("6f forward itinerary of 8 starts 2 2 0 1 1 2 2 1 2 1 1 1 0", itin == [2, 2, 0, 1, 1, 2, 2, 1, 2, 1, 1, 1, 0], str(itin))

# ---------------------------------------------------------------- 7. exact orbit of 8 (no return, S_n > 0, stored values)
NO = 1500000 if FULL else 100000
def run_orbit(N, forward):
    x = 8; E = 0; mn = 1e300; arg = 0; ret = -1; marks = {}
    for n in range(1, N + 1):
        if forward:
            q, r = divmod(x, 3); x = (2 * q, 4 * q + 1, 4 * q + CST[2])[r]; E += AEXP[r]
            S = E * L2 - n * L3
        else:
            x = Tinv(x); E += AEXP[x % 3]; S = n * L3 - E * L2
        if abs(S) < 1e-6:   # decide exactly
            S = 1.0 if ((1 << E) > 3 ** n) == forward else -1.0
        if S < mn: mn, arg = S, n
        if x == 8 and ret < 0: ret = n
        if n % 100000 == 0: marks[n] = (S, x.bit_length())
    return mn, arg, ret, marks
mf = run_orbit(NO, True); mbk = run_orbit(NO, False)
storedF = {}; storedB = {}
with open("out/cocycle_8_1500000.txt") as fh:
    for line in fh:
        t = line.split()
        if t and t[0] in ("F", "B") and int(t[1]) % 100000 == 0:
            (storedF if t[0] == "F" else storedB)[int(t[1])] = (float(t[2]), int(t[4]))
ok = mf[2] < 0 and mbk[2] < 0 and abs(mf[0] - 0.169899037) < 1e-8 and mf[1] == 3 and abs(mbk[0] - 0.405465108) < 1e-8 and mbk[1] == 1
for n, (S, bits) in mf[3].items():
    ok &= abs(S - storedF[n][0]) < 2e-6 and bits == storedF[n][1]
for n, (S, bits) in mbk[3].items():
    ok &= abs(S - storedB[n][0]) < 2e-6 and bits == storedB[n][1]
check(f"7a orbit of 8 to +-{NO}: no return, min S at n=3 and n=-1, S_n and bit sizes equal the stored run", ok,
      f"S_N={mf[3][NO][0]:.6f}, S_-N={mbk[3][NO][0]:.6f}")
if FULL:
    SN, SmN = mf[3][NO][0], mbk[3][NO][0]
    check("7b Prop 6.1: e^{-S_N} + e^{-S_-N} < 10^{-36000}", (-SN / math.log(10)) < -36000 and (-SmN / math.log(10)) < -36000, f"log10 = {-SN / math.log(10):.0f}, {-SmN / math.log(10):.0f}")

# ---------------------------------------------------------------- 8. family F1 exponent (asymptotic)
ok_from = None
for Lf in range(10, 6001):
    Ff = math.ceil((2 - math.log2(3)) * Lf) + 1
    lgD = math.log(3 ** Lf - 2 ** (2 * Lf - Ff))
    lgW = math.lgamma(Lf + 1) - math.lgamma(Ff + 1) - math.lgamma(Lf - Ff + 1) + (Lf - Ff) * L2
    sub = math.log(Lf) + Lf / 2 * L3
    good = lgW - sub > 1 and lgW + math.log1p(-math.exp(sub - lgW)) - math.log(Lf) > 0.98 * lgD
    if good and ok_from is None: ok_from = Lf
    if not good: ok_from = None
first = ok_from
check("8a F1: (binom(L,F)2^{L-F} - L 3^{L/2})/L > D^0.98 for all L in [L_0, 6000]", first is not None and first > 0, f"L_0 = {first}")

# ---------------------------------------------------------------- 9. gap in Theorem 3(d): Z can be infinite on Omega
# forward digits chosen so that S_n tracks 0.5 log n: S_n -> +inf (so with typical backward digits x is in
# Omega) but sum_n exp(-S_n) diverges like sqrt(n).  Every digit sequence is realised by a unique x_3 (Thm 1).
S = 0.0; Zp = 0.0; lowok = True
for n in range(1, 200001):
    S += (L2 - L3) if S > 0.5 * math.log(n + 1) else (2 * L2 - L3)
    Zp += math.exp(-S)
    if n > 100 and S < 0.5 * math.log(n) - 0.5: lowok = False
check("9a (counterexample to 'Z finite on all of Omega') S_n >= 0.5 log n - 0.5 -> inf, yet partial Z grows like sqrt(n)",
      lowok and Zp > 300, f"partial Z at n=2e5: {Zp:.1f}")

print("ALL REFEREE CHECKS PASSED" if not FAILS else f"FAILED: {FAILS}")
sys.exit(0 if not FAILS else 1)
