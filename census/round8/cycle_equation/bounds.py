"""Rigorous bounds for cycles of the 1932 permutation with r runs (see README, Theorem A).

Lb(r, n): upper bound on the period L of any cycle with r runs whose minimum is n.
N0(r):    every cycle with <= r runs has minimum <= N0(r)  (given the Matveev cutoff Lmax(r)).

Upper bounds on logarithms are computed in decimal arithmetic with directed rounding
(ROUND_CEILING for quantities that must be over-estimated); theta bounds carry a margin.
"""
from decimal import Decimal, getcontext, localcontext, ROUND_CEILING, ROUND_FLOOR
import math
from cf import convergents, THETA, LN2, LN3, EPS

getcontext().prec = 400
TH_LO = THETA - EPS
TH_HI = THETA + EPS
LOG2E_HI = 1 / LN2 + EPS  # log_2 e, upper


def log2_up(n):
    """Upper bound for log_2(n) for a positive integer n."""
    with localcontext() as c:
        c.prec = 60
        c.rounding = ROUND_CEILING
        return Decimal(n).ln() / (LN2 - EPS) + Decimal(10) ** -50


def lb_runs(r, n, D=1):
    """Lb(r,n) = sum_j floor(min(uF_{j-1}, uB_{r+1-j}) / theta_lo), u = log_2(height+1) bounds.
    Forward:  u -> u + floor(u/theta_lo)*(2-theta_lo)      (a run start x <= X: k <= log_3(X+1),
                                                            end+1 <= (4/3)^k (X+1))
    Backward: u -> u + floor(u)*(theta_hi-1)                (end y <= Y: start+1 <= (3/2)^{floor log2 Y}(Y+1))
    """
    with localcontext() as c:
        c.prec = 60
        c.rounding = ROUND_CEILING
        u0 = log2_up(n + D)
        uF = [u0]
        uB = [u0]
        for _ in range(r):
            u = uF[-1]
            uF.append(u + int(u / TH_LO) * (2 - TH_LO))
            u = uB[-1]
            uB.append(u + int(u) * (TH_HI - 1))
        tot = 0
        for j in range(1, r + 1):
            m = min(uF[j - 1], uB[r + 1 - j])
            tot += int(m / TH_LO)
        return tot


def gamma(r):
    """Gamma_r = sum_j min((2/theta)^{j-1}, theta^{r+1-j}) (floats, upper-rounded by 1e-9 relative)."""
    t = float(THETA)
    s = sum(min((2 / t) ** (j - 1), t ** (r + 1 - j)) for j in range(1, r + 1))
    return s * (1 + 1e-9)


# Matveev (Bugeaud-Mignotte-Siksek, Annals 163 (2006), Theorem 9.4), n = 2, D = 1:
# log|b1 log 2 + b2 log 3| > -1.4 * 30^5 * 2^4.5 * (1 + log B) * log 2 * log 3,  B >= max|b_i|.
MATVEEV_C = 1.4 * 30**5 * 2**4.5 * math.log(2) * math.log(3) * (1 + 1e-9)


def lmax_matveev(r, D=1):
    """Every r-run cycle has L <= Lmax(r).  From |Lambda| <= 2r/(n-1), log|Lambda| > -C(1+log 2L)
    and L <= Gamma_r * log_3(n+1):  L*log3/Gamma_r <= log(n+1) <= log(4r) + C(1+log(2L)) (n >= 3)."""
    g = gamma(r)
    C = MATVEEV_C
    # For n >= 3D: log(n+D) <= log 2 + log(n-D) <= log(4Dr) + log 2 + C(1+log 2L)  (the extra log 2
    # converts the bound for |2^E 3^-L - 1| into one for |Lambda|, valid as |Lambda| < 1/2).
    # For D < n < 3D: L <= Gamma_r log_3(4D), smaller.
    A = math.log(4 * D * r) + math.log(2)
    L = 10.0
    for _ in range(200):
        L_new = g * (A + C * (1 + math.log(2 * L))) / math.log(3)
        if abs(L_new - L) < 1e-6 * L:
            break
        L = L_new
    # verify the inequality fails just above: f(L) = L log3/g - log(4r) - C(1+log 2L) > 0 for L > Lmax
    L = L * 1.01 + 10
    assert L * math.log(3) / g > A + C * (1 + math.log(2 * L))
    assert L > g * math.log(4 * D) / math.log(3)
    # f is increasing for L > C*g/log3, check this holds
    assert L > C * g / math.log(3)
    return int(L) + 1


def N0(r, conv, D=1):
    """Largest possible minimum of an r-run cycle.  n is a candidate iff
    ||L theta|| <= 2r/((n-1) log 2) for some L <= Lb(r,n)."""
    lmax = lmax_matveev(r, D)
    assert conv[-1][1] > lmax, "need more convergents"
    best = 0
    detail = None
    for p, q, lo, hi in conv:
        if q > lmax:
            break
        # n_k = floor(1 + 2r/(log2 * lo))
        with localcontext() as c:
            c.prec = 60
            c.rounding = ROUND_FLOOR
            nk = int(D + Decimal(2 * D * r) / ((LN2 - EPS) * lo))
        if lb_runs(r, nk, D) >= q:
            if nk > best:
                best, detail = nk, q
    # convergents with q_k > Lb(r, N) for all relevant N: handled by Lmax (L <= Lmax for every cycle)
    return best, detail, lmax


if __name__ == "__main__":
    conv = convergents(10**60)
    for r in list(range(2, 41, 2)) + [45, 50, 55, 60, 65, 70, 80, 90, 100]:
        n0, q, lm = N0(r, conv)
        print(r, "N0=%d" % n0, "via q=%d" % q, "Lb(r,N0)=%d" % lb_runs(r, n0), "Lmax=%.3e" % lm, "Gamma=%.3e" % gamma(r))
