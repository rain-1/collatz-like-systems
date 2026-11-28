"""Exact checks for the Kakutani clock and delayed-merge proofs."""
from fractions import Fraction
from itertools import product
from math import gcd, prod


def core(n):
    while n % 2 == 0:
        n //= 2
    while n % 3 == 0:
        n //= 3
    return n


def reverse_state(a, h):
    return 5 * (h * a + 1) % 6


def check_mod6():
    s = 2
    for source, tq, fix in [(1, 2, Fraction(1, 3)), (5, 1, Fraction(4, 3))]:
        r = Fraction(1, 4**s)
        assert 5 * Fraction(1, 2**(tq*s)) / (1-r) == fix
        second = 5 * Fraction(1, 2**s - 1) * Fraction(1, 3**s - 1)
        assert second == Fraction(5, 24)
        for v, t, q in product(range(5), range(1, 9), range(7)):
            h = 2**t * 3**v
            assert reverse_state(source, h * 4**q) == reverse_state(source, h)
            dst = reverse_state(source, h)
            assert (dst == 5) == (v > 0)
            assert (dst == 1) == (v == 0 and t % 2 == tq % 2)
    det = Fraction(1, 3) * Fraction(5, 24) - Fraction(4, 3) * Fraction(5, 24)
    assert (det, Fraction(1, 3) + Fraction(5, 24)) == (Fraction(-5, 24), Fraction(13, 24))


def check_clock_words():
    count = 0
    for x in range(1, 10000):
        if gcd(x, 6) != 1:
            continue
        H, B, z = 1, 0, x
        for k in range(1, 10):
            val = 5*z+1
            y = core(val)
            h = val//y
            assert reverse_state(-y % 6, h) == -z % 6
            if h == 2:
                assert (5*y+1)%6 == 0
            B, H = 5*B+H, H*h
            assert H*y == 5**k*x+B
            assert x % H == (-B * pow(5**k, -1, H)) % H
            assert 3*H**2 >= 12**k
            z = y
            count += 1
    return count


def check_cycle_buffer():
    count = 0
    for tail, period in product(range(7), range(1, 8)):
        # Distinct positive height labels, ordered independently of the path.
        labels = [2**j * (7 if j%2==0 else 1) for j in range(tail+period)]
        assert len(set(labels)) == len(labels)
        for j in range(13):
            def shift(i):
                val = i+j
                return val if val < tail else tail + (val-tail)%period
            for X in [3, 8, 42, 102, 1201]:
                starts = [i for i,height in enumerate(labels) if height <= X]
                images = [labels[shift(i)] for i in starts]
                assert len(images)-len(set(images)) <= j
                trunc_ratio = prod(Fraction(min(y,X),X) for y in images)
                trunc_ratio /= prod(Fraction(labels[i],X) for i in starts)
                assert trunc_ratio*X**j >= 1
                count += 1
    return count


def clock(n):
    value = 5*n + 1
    next_core = core(value)
    return value // next_core, next_core


def check_sparse_family():
    for a, b in product(range(6), range(4)):
        modulus = 2**a * 3**b
        # F(t) = (25**t - 1)/24. Compute its residues without large powers.
        residues = {(pow(25, t, 24*modulus) - 1) // 24 for t in range(modulus)}
        assert len(residues) == modulus
    for t in range(2, 70):
        r = 2*t - 3
        n = 6*4**r - 1
        for expected in [4]*r + [2, 6]:
            h, n = clock(n)
            assert h == expected
        w = (25**t - 13) // 12
        assert (w % 3 == 0) == (t % 3 == 2)
        if w % 3:
            assert clock(n) == (6, w)


def check_target_markers():
    for length in range(1, 5):
        modulus = 5**(length+2)
        order = 4*5**(length+1)
        exponents = [j for j in range(1, order+1) if 11*pow(2, j, modulus) % modulus == modulus-4]
        assert len(exponents) == 1
        j, = exponents
        assert j % 4 == 0
        marker = (11*2**j - 1) // 5
        u, rem = divmod(marker+1, 6*5**length)
        assert not rem and u % 5 == 0
        start = 6*4**length*u - 1
        for _ in range(length):
            h, start = clock(start)
            assert h == 4
        assert start == marker and clock(marker) == (2**j, 11)
    assert core(5*11+1) == 7 and core(5*7+1) == 1


if __name__ == '__main__':
    check_mod6()
    print('Reverse states, skeleton invariance and s=2 matrix exact.')
    print(f'{check_clock_words()} genuine forward word checks passed.')
    print(f'{check_cycle_buffer()} transient/cycle rank checks passed.')
    check_sparse_family()
    check_target_markers()
    print('Sparse-family exits and target markers passed.')
