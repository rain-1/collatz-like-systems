"""Exact checks for the packet identity, its valuations, and the endpoint gcd bound."""

from fractions import Fraction
from itertools import groupby, product
from math import gcd, lcm

from _perm_common import T


def packet(word):
    exponent, shift, denominator = 0, 0, 1
    for digit in word:
        power = (1, 2, 2)[digit]
        sign = (0, -1, 1)[digit]
        shift = (shift << power) + sign * denominator
        exponent += power
        denominator *= 3
    return exponent, shift, Fraction(shift, denominator - 2**exponent)


def valuation_two(n):
    assert n
    return (n & -n).bit_length() - 1


def check_packets(q):
    packets = {word: packet(word) for word in product(range(3), repeat=q)}
    delta = lcm(*(center.denominator for _, _, center in packets.values()))
    assert gcd(delta, 6) == 1
    centers = {w: int(delta * values[2]) for w, values in packets.items()}
    for w, (aw, _, _) in packets.items():
        for v, (av, _, _) in packets.items():
            if w != v:
                assert valuation_two(centers[w] - centers[v]) < min(aw, av)

    for start in range(2, 400):
        y = start
        words = []
        for _ in range(7):
            digits = []
            for _ in range(q):
                digits.append(y % 3)
                y = T(y)
            words.append(tuple(digits))
            if len(words) == 1 and y == start:
                break
            runs = [(w, len(list(group))) for w, group in groupby(words)]
            first, k_first = runs[0]
            last, k_last = runs[-1]
            h = q * len(words)
            a = sum(packets[w][0] * k for w, k in runs)
            t_first = q * k_first
            b = packets[last][0] * k_last
            u, remainder_u = divmod(delta * start - centers[first], 3**t_first)
            v, remainder_v = divmod(delta * y - centers[last], 2**b)
            assert remainder_u == remainder_v == 0 and u and v

            terms = [2 ** (a - b) * u]
            jumps = []
            steps = exponent = 0
            for (w, k), (following, _) in zip(runs, runs[1:]):
                steps += q * k
                exponent += packets[w][0] * k
                jump = centers[w] - centers[following]
                jumps.append(jump)
                terms.append(jump * 3 ** (steps - t_first) * 2 ** (a - exponent - b))
            assert sum(terms) == 3 ** (h - t_first) * v
            assert all(valuation_two(i) > valuation_two(j) for i, j in zip(terms, terms[1:]))
            if jumps:
                assert (jumps[0] * jumps[-1]) % gcd(*terms) == 0


def check_gcd_bound():
    for h in range(1, 8):
        bound = 4**h - 3**h
        for word in product(range(3), repeat=h):
            _, shift, _ = packet(word)
            if any(word):
                assert 0 < abs(shift) <= bound
    for h in range(1, 25):
        bound = 4**h - 3**h
        t = pow(3**h, -1, bound) + bound
        x = 3**h * t - 1
        y = x
        for _ in range(h):
            assert y % 3 == 2
            y = T(y)
        assert y == 4**h * t - 1 and gcd(x, y) == bound


if __name__ == "__main__":
    assert 4**100 < 3**127
    assert (8 % 3, T(8) % 3, T(T(8)) % 3) == (2, 2, 0)
    for q in range(1, 5):
        check_packets(q)
    check_gcd_bound()
    print("Packet centers, signed sums, valuations and endpoint gcd checks passed.")
