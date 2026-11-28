"""Exact checks for the {2, 4, 6} subsystem of the positive Kakutani map."""

from fractions import Fraction
from itertools import product
from math import gcd


def valuation(n, p):
    assert n > 0
    exponent = 0
    while n % p == 0:
        exponent += 1
        n //= p
    return exponent


def step(x):
    value = 5*x + 1
    h = 2**valuation(value, 2) * 3**valuation(value, 3)
    return h, value // h


def return_forward(x):
    """One whole return from a source of clock 2, or None if a large clock intervenes."""
    if x % 12 != 5:
        return None
    s = valuation(5*x - 1, 3)
    v, remainder = divmod(5*x - 1, 4*6**s)
    if remainder or 2*5**s*v % 3 != 1:
        return None
    shifted = 1 + 5**s*v
    twos = valuation(shifted, 2)
    if twos % 2:
        return None
    r = twos // 2
    next_x = 2*5**r*(shifted // 4**r) - 1
    return next_x, s, r, v


def return_reverse(y):
    if y % 12 != 5:
        return None
    r = valuation(y + 1, 5)
    w = 4**r*((y+1) // 5**r) - 1
    s = valuation(w - 1, 5)
    if not s:
        return None
    v = (w-1) // (2*5**s)
    x, rem = divmod(4*6**s*v + 1, 5)
    if rem or return_forward(x) != (y, s, r, v):
        return None
    return x, s, r, v


def direct_return(x):
    h, y = step(x)
    assert h == 2
    clocks = []
    while True:
        h, z = step(y)
        if h == 2:
            return y, clocks
        if h not in (4, 6):
            return None
        clocks.append(h)
        y = z


def direct_reverse(y):
    h_by_residue = {1: 6, 3: 2, 4: 4}
    while (h := h_by_residue.get(y % 5)) is not None:
        x = (h*y-1) // 5
        if x < 1 or gcd(x, 6) != 1 or x == y:
            break
        if h == 2:
            return x
        y = x
    return None


def check_returns():
    success = pairs = 0
    for x in range(5, 250000, 12):
        result = return_forward(x)
        actual = direct_return(x)
        if result is None:
            assert actual is None
        else:
            y, s, r, v = result
            success += 1
            assert actual == (y, [6]*s + [4]*r)
            assert return_reverse(y) == (x, s, r, v)
            assert v % 5 == 1 and v % 3 and v > 0
            assert s > 5 or y > x
            assert s < 2*r+6 or y < x
            nxt = return_forward(y)
            if nxt:
                _, t, _, u = nxt
                pairs += 1
                assert 2*4**r*6**t*u + 3*4**r == 5**(r+1) + 5**(r+s+1)*v
                assert v % 4 in (2, 3) and v & (v - 1)
                odd_parts = (v >> valuation(v, 2), u >> valuation(u, 2))
                assert any(part % 4 == 3 for part in odd_parts)
        pred = return_reverse(x)
        assert (pred[0] if pred else None) == direct_reverse(x)
    print(f"20,833 clock-2 sources, {success} complete returns and {pairs} adjacent returns checked.")


def check_cylinders():
    # The terminal sign y mod 3 identifies one odd residue mod 6.
    states = (5, 1)
    edges = {5: [(4, 5), (2, 1)], 1: [(6, 5), (6, 1)]}
    layer = [(state, state, 1, 0) for state in states]
    intervals = [(1, 50), (87_311, 200), (10**25-1, 90)]
    lifetime = {}
    for left, width in intervals:
        for x in range(left, left+width):
            if gcd(x, 6) == 1:
                z = x
                for k in range(7):
                    h, z = step(z)
                    if h not in (2, 4, 6):
                        break
                else:
                    k = 7
                lifetime[x] = k
    for k in range(8):
        counts = [0]*len(intervals)
        density = 0
        for start, end, H, offset in layer:
            modulus = 6*H
            x = ((H*end - offset)*pow(5**k, -1, modulus)) % modulus
            assert x % 6 == start
            for i, (left, width) in enumerate(intervals):
                counts[i] += (left+width-1-x)//modulus - (left-1-x)//modulus
            for j in (0, 1):
                z = x + j*modulus
                hh = 1
                for _ in range(k):
                    h, z = step(z)
                    assert h in (2, 4, 6)
                    hh *= h
                assert hh == H and z % 6 == end
                assert H*z == 5**k*(x+j*modulus) + offset
            density += Fraction(1, 2*H)
        for count, (left, width) in zip(counts, intervals):
            assert count == sum(lifetime.get(x, -1) >= k for x in range(left, left+width))
        assert density == (15*Fraction(1, 2)**k - Fraction(-1, 12)**k)/14
        layer = [(start, nxt, H*h, 5*offset+H) for start, end, H, offset in layer
                 for h, nxt in edges[end]]
    assert Fraction(5, 2)*Fraction(5, 6)**5 > 1
    assert Fraction(5, 2)*Fraction(5, 6)**6 * (1 + Fraction(1, 5**6)) < 1


def check_return_words():
    pairs = list(product(range(1, 4), range(3)))
    for word in product(pairs, repeat=2):
        H, offset, k = 1, 0, 0
        for s, r in word:
            for h in [2] + [6]*s + [4]*r:
                H, offset, k = H*h, 5*offset+H, k+1
        modulus = 12*H
        residue = (5*H-offset)*pow(5**k, -1, modulus) % modulus
        for x in (residue, residue+modulus):
            assert x % 12 == 5
            for s, r in word:
                x, clocks = direct_return(x)
                assert clocks == [6]*s+[4]*r
            assert x % 12 == 5
    six_sum = Fraction(1, 6)/(1-Fraction(1, 6))
    four_sum = 1/(1-Fraction(1, 4))
    assert six_sum*four_sum/2 == Fraction(2, 15)
    print("Prescribed two-return words and the 2/15 return density checked.")


def check_rational_repetitions():
    for s in range(6, 20):
        x = Fraction(2*6**s - 5**s, 2*6**s - 5**(s+1))
        assert x > 1 and x.denominator > 1 and gcd(x.denominator, 30) == 1
        if s >= 9:
            assert x < 2
        template = x
        word = [2] + [6]*s
        for h in word:
            value = 5*template + 1
            assert 2**valuation(value.numerator, 2) * 3**valuation(value.numerator, 3) == h
            template = value / h
        assert template == x
        # Ordinary integer starts replay multiple periods, including their terminal sign.
        depth = 3
        modulus = 6*(2*6**s)**depth
        z = x.numerator * pow(x.denominator, -1, modulus) % modulus
        for expected in word*depth:
            h, z = step(z)
            assert h == expected
    print("Clock-cylinder densities and positive rational periodic examples passed.")


if __name__ == "__main__":
    check_returns()
    check_cylinders()
    check_return_words()
    check_rational_repetitions()
