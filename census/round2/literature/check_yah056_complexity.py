"""Exact finite parts of the branch-complexity theorem for CLS-056."""
from fractions import Fraction
from math import gcd


def step(x):
    if x % 4 == 1:
        return (3*x+1)//4
    if x % 8 == 0:
        return 9*x//8
    return None


def log_interval(z):
    r = Fraction(z-1, z+1)
    terms = 90
    lower = 2*sum(r**(2*i+1)/(2*i+1) for i in range(terms))
    tail = 2*r**(2*terms+1)/((2*terms+1)*(1-r*r))
    return lower, lower+tail


def check_constants():
    lo2, hi2 = log_interval(2)
    lo3, hi3 = log_interval(3)
    assert hi2 < Fraction(7, 10) and lo3 > 1
    assert 12*(4*8**11 - 9**11) > 4*8**11
    # Effective real two-logarithm bound with A_1=1, A_2=2, D=1.
    assert (14*30**5*2)**2 * 2**9 < (10*2*10**9)**2
    assert 3*10**14 < 2**49 and 3*10**11*(1+49*hi2) < 10**14
    for p, q, limit in [(483615324366283, 766512153894657, 10**14),
                        (79335, 125743, 9200)]:
        assert gcd(p, q) == 1 and 6*limit < q
        assert -Fraction(1, q) < q*lo2/hi3-p < q*hi2/lo3-p < Fraction(1, q)
    assert 4*766512153894657*10**14 < 3*2**98
    assert 132*99*hi2+12 < 9200
    assert 4*125743*9200 < 3*2**31


def leaves(limit):
    # x = r + 2^bits t; the image after the prefix is c + s*t.
    stack = [(0, 0, 0, 1)]
    while stack:
        r, bits, c, s = stack.pop()
        if r > limit:
            continue
        if 2**bits > limit:
            if r:
                yield r
            continue
        for width, target, numerator, offset in [(2, 1, 3, 1), (3, 0, 9, 0)]:
            q = 2**width
            digit = (target-c)*pow(s, -1, q) % q
            image = numerator*(c+s*digit) + offset
            assert image % q == 0
            stack.append((r+(digit << bits), bits+width, image//q, numerator*s))


def direct_leaf(x, limit):
    modulus = 1
    while modulus <= limit:
        y = step(x)
        if y is None:
            return False
        modulus *= 4 if x % 4 == 1 else 8
        x = y
    return True


def check_small_minima():
    for limit in (127, 1024, 4097):
        assert sorted(leaves(limit)) == [x for x in range(1, limit+1)
                                         if direct_leaf(x, limit)]
    candidates = list(leaves(2**31))
    assert len(candidates) == len(set(candidates)) == 3071
    longest = 0
    for start in candidates:
        x = start
        if x == 1:
            assert step(x) == 1
            continue
        for tests in range(1, 21):
            x = step(x)
            if x is None:
                longest = max(longest, tests)
                break
        else:
            raise AssertionError(start)
    assert longest == 20
    return len(candidates), longest


def check_rational_cycle():
    prefix = "AAABABBBAA"
    assert len({prefix[i:i+3] for i in range(len(prefix)-2)}) == 8
    word = prefix + "B"*79 + "A"*28
    slope, intercept = Fraction(1), Fraction(0)
    for letter in word:
        if letter == "A":
            slope, intercept = 3*slope/4, (3*intercept+1)/4
        else:
            slope, intercept = 9*slope/8, 9*intercept/8
    start = intercept/(1-slope)
    assert start.numerator * pow(start.denominator, -1, 5) % 5 == 2
    x = start
    for letter in word:
        assert x > 250 and x.denominator > 1 and gcd(x.denominator, 30) == 1
        residue = x.numerator * pow(x.denominator, -1, 8) % 8
        if letter == "A":
            assert residue % 4 == 1
            x = (3*x+1)/4
        else:
            assert residue == 0
            x = 9*x/8
    assert x == start
    print("Positive rational completion verified on all", len(word), "steps.")


if __name__ == "__main__":
    check_constants()
    check_rational_cycle()
    print("Candidates and maximum further tests from their original starts:",
          check_small_minima())
