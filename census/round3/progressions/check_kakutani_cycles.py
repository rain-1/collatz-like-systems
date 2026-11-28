"""Integer certificates for the lower bound on rising runs in a Kakutani cycle."""

from fractions import Fraction
from itertools import product


def log_interval(denominator):
    """Enclose 2 atanh(1/denominator) using 100 positive terms."""
    r = Fraction(1, denominator)
    partial = 2 * sum(r**i / i for i in range(1, 200, 2))
    error = 2 * r**201 / (201 * (1-r*r))
    return partial, partial + error


two_lo, two_hi = log_interval(3)
extra3_lo, extra3_hi = log_interval(5)  # log(3/2)
extra5_lo, extra5_hi = log_interval(9)  # log(5/4)
LOGS = [(two_lo, two_hi), (two_lo + extra3_lo, two_hi + extra3_hi),
        (2*two_lo + extra5_lo, 2*two_hi + extra5_hi)]

# Each tuple is a basis vector (stored as a column in the derivation).
BASES = {
    70: [(113787772450244355120783, -128201904809150744170883, 26272743650760456726069),
         (-25526442133869073534457, 46145588766202269201100, 270808371706878664122548),
         (-307703996139997391582989, -152884949282210989518165, 113625409725126330657361)],
    20: [(-182918, 523635, -3753536), (-3898768, 1202774, -1346076),
         (-4495265, -9987168, -67470)],
    17: [(-269649, -368068, 135438), (-452567, 155567, 175949), (182627, 136610, 687579)],
}


def dot(u, v):
    return sum(a*b for a, b in zip(u, v))


def cross(u, v):
    return tuple(u[(i+1)%3]*v[(i+2)%3] - u[(i+2)%3]*v[(i+1)%3] for i in range(3))


def certified_basis(d):
    scaled = []
    for lo, hi in LOGS:
        rounded = int(10**d * lo + Fraction(1, 2))
        assert rounded == int(10**d * hi + Fraction(1, 2))
        scaled.append(rounded)
    p2, p3, p5 = scaled
    u, v, w = BASES[d]
    for a, b, t in (u, v, w):
        assert (t-a*p2-b*p3) % p5 == 0
    assert abs(dot(cross(u, v), w)) == p5
    return scaled, (u, v, w)


def exclude_short_vectors(d, max_k, delta):
    _, (u, v, w) = certified_basis(d)
    normal = cross(u, v)
    volume = dot(normal, w)
    squared_lengths = (dot(u, u), Fraction(dot(normal, normal), dot(u, u)),
                       Fraction(volume**2, dot(normal, normal)))
    max_norm_sq = (3*max_k)**2 + (2*max_k)**2 + (10**d*delta + 3*max_k)**2
    assert all(max_norm_sq < length for length in squared_lengths)


def exclude_small_cycles(max_k):
    # Enumerate via the dual basis. Using only the published floor m >= 10**16.
    (p2, p3, p5), (u, v, w) = certified_basis(17)
    max_t = 3*max_k + (10**17 * max_k) // (5*10**16)
    box = (3*max_k, 2*max_k, max_t)
    lim = [dot(tuple(map(abs, normal)), box) // p5
           for normal in (cross(v, w), cross(w, u), cross(u, v))]
    tested = 0
    for i, j, h in product(*(range(-n, n+1) for n in lim)):
        a, b, t = (i*x+j*y+h*z for x, y, z in zip(u, v, w))
        if not (0 < a <= box[0] and 0 <= b <= box[1] and abs(t) <= max_t):
            continue
        k, rem = divmod(a*p2+b*p3-t, p5)
        assert not rem
        if not (1 <= k <= max_k and k <= a <= 3*k and b <= 2*k):
            continue
        tested += 1
        lower = a*LOGS[0][0] + b*LOGS[1][0] - k*LOGS[2][1]
        upper = a*LOGS[0][1] + b*LOGS[1][1] - k*LOGS[2][0]
        assert upper <= 0 or lower > Fraction(k, 5*10**16), (a, b, k)
    print(f"Final lattice coefficient bounds {lim}; {tested} triples tested in the strip filter.")


if __name__ == "__main__":
    assert LOGS[2][1] / (2*two_lo) < Fraction(1161, 1000)
    assert 12 * (Fraction(1161, 1000)**37 - 1) < 3000
    assert two_hi < Fraction(7, 10)
    # At K = 10**20, the Matveev right side is strictly below K.
    assert 820*10**20 < 2**78 and 3*10**20 < 2**69
    assert 3000*(78 + 10**14*(1+69)) < 10**20
    exclude_short_vectors(70, 10**20, Fraction(1, 10**48))
    assert 410*(1+10**68//5) < 2**234 and 3000 * 234 * two_hi < 500000
    exclude_short_vectors(20, 500000, Fraction(1, 10**14))
    assert 410*(1+500000*10**14//5) < 2**73 and 3000 * 73 * two_hi < 152000
    exclude_small_cycles(152000)
    print("All cycle certificate inequalities passed.")
