"""Window shadows of 8: for B, F >= 0 with L = B + F >= 1, let w be the itinerary of 8 on the
window [-B, F) (B backward branches, then F forward branches) and y = y_{B,F} the periodic point of
the periodised word, at the position of 8.  Exact identities (proved in theory.md, Prop. 5):

    8 - y = -Delta * 3^F * 2^{E'_B} / N,   Delta = T^F(8) - T^{-B}(8),  N = 3^L - 2^{E_F + E'_B}

so v_3(8-y) = F + v_3(Delta), v_2(8-y) = E'_B + v_2(Delta), and the product formula reads
|8-y|_inf |8-y|_2 |8-y|_3 = |Delta|_{6'} / |N|  (prime-to-6 part).  A return of 8 is Delta = 0.

This script (a) verifies the identity exactly against the periodic point computed from the word for
all B + F <= 60 (exit 1 on any mismatch), (b) tabulates, for each L up to LMAX, the split minimising
the real distance |8 - y| and the split minimising |Delta|_{6'}.
Usage: python3 window_shadows.py [LMAX]
"""
import sys
from fractions import Fraction
from math import log

LMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 2000


def T(n):
    q, r = divmod(n, 3)
    return 2 * q if r == 0 else (4 * q + 1 if r == 1 else 4 * q + 3)


def Tinv(n):
    if n % 2 == 0: return 3 * (n // 2)
    if n % 4 == 1: return 3 * ((n - 1) // 4) + 1
    return 3 * ((n - 3) // 4) + 2


def a_of(n):  # slope exponent of the branch used at n (forward)
    return 1 if n % 3 == 0 else 2


fw = [8]; Ef = [0]
for i in range(LMAX):
    Ef.append(Ef[-1] + a_of(fw[-1])); fw.append(T(fw[-1]))
bw = [8]; Eb = [0]
for i in range(LMAX):
    p = Tinv(bw[-1]); Eb.append(Eb[-1] + a_of(p)); bw.append(p)
assert all(T(bw[i + 1]) == bw[i] for i in range(LMAX))


def periodic_point(word):
    """fixed point of the composite of the branches in word (chronological)."""
    A, C = Fraction(1), Fraction(0)  # map y -> A y + C
    for r in word:
        a = 1 if r == 0 else 2
        s = 0 if r == 0 else (-1 if r == 1 else 1)
        A, C = A * 2 ** a / 3, (C * 2 ** a + s) / 3
    return C / (1 - A)


def strip6(n):
    n = abs(n)
    while n % 2 == 0: n //= 2
    while n % 3 == 0: n //= 3
    return n


# (a) exact verification of the identity
bad = 0
for L in range(1, 61):
    for B in range(0, L + 1):
        F = L - B
        # word starts at T^{-B}(8): positions -B..-1 are bw[B], ..., bw[1]
        word = [bw[k] % 3 for k in range(B, 0, -1)] + [fw[j] % 3 for j in range(F)]
        y0 = periodic_point(word)  # the point at position -B
        # move to position 0 by applying the first B branches
        y = y0
        for r in word[:B]:
            a = 1 if r == 0 else 2; s = 0 if r == 0 else (-1 if r == 1 else 1)
            y = (y * 2 ** a + s) / 3
        N = 3 ** L - 2 ** (Ef[F] + Eb[B])
        Delta = fw[F] - bw[B]
        rhs = Fraction(-Delta * 3 ** F * 2 ** Eb[B], N)
        if 8 - y != rhs: bad += 1
print("identity 8 - y = -Delta 3^F 2^E'/N checked for all B+F <= 60:", "OK" if bad == 0 else f"{bad} FAILURES")

# (b) spectrum
P3 = [1]
for i in range(LMAX + 1): P3.append(P3[-1] * 3)
P2 = [1]
for i in range(4 * LMAX + 2): P2.append(P2[-1] * 2)
print("# L  best_real_split(B,F)  log10|8-y|  log10|Delta|  | best_joint_split(B,F) |Delta|_6' log10(|Delta|_6'/|N|)")
rows = []
for L in range(1, LMAX + 1):
    bestr = None; bestj = None
    for B in range(0, L + 1):
        F = L - B
        Delta = fw[F] - bw[B]
        if Delta == 0:
            print("RETURN FOUND", B, F); sys.exit(2)
        E = Ef[F] + Eb[B]
        N = P3[L] - P2[E]
        lr = log(abs(Delta)) + F * log(3) + Eb[B] * log(2) - log(abs(N))
        if bestr is None or lr < bestr[0]: bestr = (lr, B, F, Delta)
        q = strip6(Delta)
        lj = log(q) - log(abs(N))
        if bestj is None or q < bestj[0] or (q == bestj[0] and lj < bestj[1]): bestj = (q, lj, B, F)
    rows.append((L, bestr, bestj))
    if L <= 40 or L % 100 == 0 or bestr[0] < -2:
        print(L, (bestr[1], bestr[2]), f"{bestr[0] / log(10):.3f}", f"{log(abs(bestr[3])) / log(10):.2f}", "|", (bestj[2], bestj[3]), bestj[0], f"{bestj[1] / log(10):.2f}")
mins = min(r[1][0] for r in rows)
print("min over L<=%d of log10|8-y_{B,F}| = %.3f" % (LMAX, mins / log(10)))
print("number of L with some window shadow within 1 of 8:", sum(1 for r in rows if r[1][0] < 0))
print("number of L with a window shadow of joint defect |Delta|_6' = 1:", sum(1 for r in rows if r[2][0] == 1))
sys.exit(0 if bad == 0 else 1)
