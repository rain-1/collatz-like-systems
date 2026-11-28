"""Check the exact counting certificate, target dichotomy, and constructed witnesses."""

from bisect import bisect_right
from collections import deque
from math import gcd, prod

from mixed_divisor_ancestor import SYSTEMS, construct


def step(x, divisors, prime):
    for p in divisors:
        if x % p == 0:
            return x // p
    return prime*x + 1


def smooth(n, divisors):
    for p in divisors:
        while n % p == 0:
            n //= p
    return n == 1


def weight_minimum(divisors, prime):
    cubes = [i**3 for i in range(1025)]
    weights = {}
    for h in range(2*prime, 12001):
        if h % prod(divisors) == 0 and smooth(h, divisors):
            weights[h] = bisect_right(cubes, prime*1024**3//h) - 1
    return min(sum(b for h, b in weights.items()
                   if h*v % prime == 1 and h*v % prime**2 != 1)
               for v in range(1, prime**2) if v % prime)


def products_modulo(divisors, modulus):
    queue = deque([1])
    seen = {1}
    while queue:
        h = queue.popleft()
        for p in divisors:
            nxt = h*p % modulus
            if nxt not in seen:
                seen.add(nxt)
                queue.append(nxt)
    return seen


def check_targets(divisors, prime):
    product = prod(divisors)
    modulus = product * prime**2
    choices = [products_modulo(divisors[:i+1], modulus) for i in range(len(divisors))]
    for y in range(1, modulus+1):
        first = next((i for i, p in enumerate(divisors) if y % p == 0), len(divisors)-1)
        hits = [h*y for h in choices[first]
                if h*y % prime == 1 and gcd(h*y-1, product) == 1]
        if y % prime == 0:
            dense = False
        elif y % 2:
            dense = True
        elif prime == 7:
            dense = y % 7 in {1, 2, 4}
        else:
            a = next(i for i in range(4) if 2**i*y % 5 == 1)
            dense = 2**a*y % 3 != 1
        assert dense == bool(hits) == any(v % prime**2 != 1 for v in hits)


def check_witness(divisors, prime, root, residue, modulus, minimum):
    g, exponent, moves = construct(divisors, prime, root, residue, modulus, minimum)
    # The current height is (a * g**exponent * root + b) / c.
    product = prod(divisors)
    a, b, c = 1, 0, 1
    for scale, denominator in moves:
        assert smooth(scale, divisors)
        a *= scale
        b = scale*b - c*int(denominator != 1)
        c *= denominator
        num = (a*pow(g, exponent, c*product)*root + b) % (c*product)
        assert num % c == 0
        if denominator != 1:
            assert denominator == prime and gcd(num//c, product) == 1
    num = (a*pow(g, exponent, c*modulus)*root + b) % (c*modulus)
    assert num == c*(residue % modulus)
    # Prove the cutoff without writing out g**exponent when it is enormous.
    required_power = max(1, (c*minimum-b + a*root-1)//(a*root))
    assert exponent >= required_power.bit_length() or g**exponent >= required_power
    if exponent <= 256:
        start = (a*g**exponent*root + b)//c
        x = start
        for _ in range(10000):
            if x == root:
                break
            x = step(x, divisors, prime)
        assert x == root, (start, root)
        return True
    return False


def first_hit(x, targets, divisors, prime, cap):
    for i in range(cap+1):
        if x in targets:
            return x, i
        x = step(x, divisors, prime)
    raise AssertionError("target not reached within example's step limit")


if __name__ == "__main__":
    expected = {((2, 3, 5), 7): 1049, ((2, 3), 5): 1451, ((2, 3), 7): 1037}
    for divisors, prime in sorted(SYSTEMS):
        assert weight_minimum(divisors, prime) == expected[divisors, prime] >= 1024
        check_targets(divisors, prime)
        tested = direct = 0
        for modulus in (*range(1, 26), 72, 150, 210, 11**2, 2**4*3**2*5*7):
            for residue in sorted({0, 1, 2, modulus//2, modulus-1}):
                for root in (1, 19):
                    direct += check_witness(divisors, prime, root, residue, modulus, 200)
                    tested += 1
        print(f"D={divisors}, l={prime}: minimum {expected[divisors, prime]}/1024,"
              f" {tested} symbolic witnesses, {direct} also replayed")
    for root, period in [(1, 4), (19, 34)]:
        assert first_hit(step(root, (2, 3), 7), {root}, (2, 3), 7, period) == (root, period-1)
    assert first_hit(2026, {1, 19}, (2, 3), 7, 1113) == (1, 1113)
    assert first_hit(12026, {1, 19}, (2, 3), 7, 1705) == (19, 1705)
