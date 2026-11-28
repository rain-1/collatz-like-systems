"""Exact checks for the integer cycle results using the parts coprime to 6."""
from math import gcd

from _perm_common import T, cycle_of


def split_power(n, prime):
    exponent = 0
    while n % prime == 0:
        exponent += 1
        n //= prime
    return exponent, n


def rise_edge(n):
    assert n > 0 and n % 3
    a, u = split_power(n, 2)
    b, v = split_power(T(n), 3)
    sign = -1 if n % 3 == 1 else 1
    assert 3 ** (b + 1) * v == 2 ** (a + 2) * u + sign
    return u, v, a, b


def check_edges():
    lifts = {}
    for u in range(1, 501):
        if gcd(u, 6) != 1:
            continue
        for a in range(24):
            _, v, _, b = rise_edge(u << a)
            lifts.setdefault((u, v), []).append((a, b))
    for choices in lifts.values():
        assert len(choices) <= 2
        if len(choices) == 2:
            (a, b), (other_a, other_b) = choices
            k, ell = other_a - a, other_b - b
            assert a == 0 and k % 2 == ell % 2 == 1
            assert 3 ** (ell - 1) <= 2 ** (k - 1)
    assert lifts[1, 1] == [(0, 0), (1, 1)]


def check_examples():
    assert [rise_edge(n) for n in (20, 8, 11)] == [
        (5, 1, 2, 3), (1, 11, 3, 0), (11, 5, 0, 1)]
    assert rise_edge(1)[:2] == (1, 1)
    assert pow(3, 5, 11) == 1
    n = 34
    visits = []
    for j in range(25):
        if n % 3 and split_power(n, 2)[1] == 17:
            visits.append((j, n))
        n = T(n)
    assert visits == [(0, 34), (12, 17), (24, 68)]


def minimum_bound(length, falls):
    p = 2 ** (2 * length - falls)
    q = 3 ** length
    delta = abs(p - q)
    return (delta + length * max(p, q)) // (4 * delta)


def check_seven_kernels():
    length_limit = 4 * 7
    bound = max(minimum_bound(length, falls)
                for length in range(1, length_limit + 1)
                for falls in range(length + 1))
    assert bound == 224
    found = []
    for seed in range(1, bound + 1):
        cycle = cycle_of(T, seed, length_limit)
        if cycle and seed == min(cycle):
            kernels = {rise_edge(n)[0] for n in cycle if n % 3}
            found.append((seed, len(cycle), len(kernels)))
    assert found == [(1, 1, 1), (2, 2, 1), (4, 5, 3), (44, 12, 7)]
    return found


def check_decoder_constants():
    # Square the coefficients in the real-field logarithm bound to avoid roots.
    for n, cap in [(2, 2 * 10**9), (3, 3 * 10**11)]:
        assert 14**2 * 30**(2*(n+3)) * n**9 * 2**2 < 10**2 * cap**2
    assert 2 * 10**21 * (1 + 26 * 3)**2 < 10**26  # log(10) < 3
    assert 10**26 * 2**149 < 3**149


if __name__ == "__main__":
    check_edges()
    check_examples()
    check_decoder_constants()
    print("Cycles (minimum, period, distinct kernels):", check_seven_kernels())
