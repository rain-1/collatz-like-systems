"""Certify the numerical bounds, check small gaps, and run the exhaustive sieve."""
from fractions import Fraction as F
from math import gcd
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory

from perm_1932_kernel_cycles import rise_edge


def log_bounds(n):
    """Enclose log(n) by the odd-power series and a geometric tail bound."""
    r = F(n - 1, n + 1)
    terms = 128
    lower = 2 * sum(r**(2*i + 1) / (2*i + 1) for i in range(terms))
    tail = 2 * r**(2*terms + 1) / ((2*terms + 1) * (1 - r*r))
    return lower, lower + tail


def certify_bounds():
    lo2, hi2 = log_bounds(2)
    lo3, hi3 = log_bounds(3)
    lo, hi = lo2 / hi3, hi2 / lo3
    assert F(1, 2) < lo2 < hi2 < F(7, 10)
    assert 1 < lo3 < hi3 < F(11, 10)
    for p, q, cap in [
        (171940427682738454384974395, 272519130235098249773351391, 10**26),
        (5750934602875680, 9115015689657667, 10**15),
    ]:
        assert gcd(p, q) == 1 and 2*cap < q
        assert -F(1, q) < q*lo - p < q*hi - p < F(1, q)
    assert 8 * 272519130235098249773351391 + 1 < 2**91
    assert 10**26 < 2**87
    assert 91 * hi2 < 64 and 1 + 87 * hi2 < 62
    # Square to certify the coefficient of Matveev's real three-factor bound.
    coefficient = F(14, 10) * 30**6 * F(7, 10) * F(11, 10)
    assert coefficient**2 * 3**9 < (12 * 10**10)**2
    assert 12 * 10**10 * 62 * 64 / lo2 < 10**15
    assert 8 * 9115015689657667 < 2**57

    p, q = 53715833, 85137581
    floor, scale = 56941470, 2**54
    assert floor < scale * (p - q*hi) < scale * (p - q*lo) < floor + 1
    assert 10**15 + q * (floor + 1) < scale
    assert 2*q < 2 * 2**27
    assert (p * 17087915) % q == 1


def check_small_gaps():
    hits = []
    for k in range(1, 128, 2):
        for ell in range(1, k + 1, 2):
            three = 3**ell
            x, remainder = divmod(three + 1, abs(three - 2**k))
            if remainder or x % 4 or gcd(x // 4, 6) != 1:
                continue
            lower = rise_edge(x // 4)
            upper = rise_edge((x // 4) << k)
            if lower[:2] == upper[:2] and upper[3] - lower[3] == ell:
                hits.append((k, ell, *lower[:2]))
    assert hits == [(1, 1, 1, 1)]
    print("Small gaps (k, l, source kernel, target kernel):", hits, flush=True)


if __name__ == "__main__":
    certify_bounds()
    check_small_gaps()
    source = Path(__file__).with_suffix(".cpp")
    with TemporaryDirectory() as directory:
        executable = Path(directory) / "sieve"
        run(["c++", "-std=c++17", "-O3", "-Wall", "-Wextra",
             str(source), "-o", str(executable)], check=True)
        run([str(executable)], check=True)
