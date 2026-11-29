"""High-precision continued fraction of theta = log_2 3 and the best-approximation table.

All arithmetic uses Python's decimal module (ln is correctly rounded) at PREC digits.
For each convergent p_k/q_k we store q_k and an interval [lo, hi] containing ||q_k theta||
(distance to the nearest integer).  The margin 10^-(PREC-30) dominates every rounding error.
"""
from decimal import Decimal, getcontext

PREC = 400
getcontext().prec = PREC
LN2 = Decimal(2).ln()
LN3 = Decimal(3).ln()
THETA = LN3 / LN2
EPS = Decimal(10) ** (-(PREC - 30))


def convergents(qmax):
    """Return list of (p, q, dist_lo, dist_hi) for all convergents with q <= qmax (plus one more)."""
    x = THETA
    p0, q0, p1, q1 = 1, 0, int(x), 1
    out = []
    frac = x - int(x)
    pqs = [(p1, q1)]
    while q1 <= qmax:
        if frac < EPS * 10**6:
            raise RuntimeError("precision exhausted")
        x = 1 / frac
        a = int(x)
        frac = x - a
        p0, q0, p1, q1 = p1, q1, a * p1 + p0, a * q1 + q0
        pqs.append((p1, q1))
    for p, q in pqs:
        d = abs(q * THETA - p)
        out.append((p, q, d - EPS * q, d + EPS * q))
    return out


def min_dist_upto(X, conv):
    """Lower bound for min_{1<=L<=X} ||L theta||: ||q_k theta|| for the largest q_k <= X
    (best approximation property of convergents)."""
    best = None
    for p, q, lo, hi in conv:
        if q <= X:
            best = lo
        else:
            break
    return best


if __name__ == "__main__":
    conv = convergents(10**40)
    for p, q, lo, hi in conv[:45]:
        print(q, p, "%.6e" % float(lo))
