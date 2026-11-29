"""Exact finite checks for the 40% fall-count reduction on the 1932 permutation."""

from fractions import Fraction
from itertools import product
from math import comb

from _perm_common import T


def positive_minimum(scores):
    return max(0, min(scores))


def cumulative_scores(digits, a, b):
    scores = [0]
    for digit in digits:
        scores.append(scores[-1] + b * (digit == 0) - a)
    return scores


def surviving_words(length, margin):
    """Number of ternary words with 8F(j) - 3j >= margin for every prefix."""
    counts = {0: 1}
    for _ in range(length):
        following = {}
        for score, count in counts.items():
            for new_score, multiplicity in ((score + 5, 1), (score - 3, 2)):
                if new_score >= margin:
                    following[new_score] = following.get(new_score, 0) + multiplicity * count
        counts = following
    return sum(counts.values())


def check_window_formulas():
    for length in range(1, 8):
        for digits in product(range(3), repeat=length):
            for a, b in ((3, 8), (2, 5)):
                scores = cumulative_scores(digits, a, b)
                rotation_sum = 0
                for i in range(length):
                    rotated = digits[i:] + digits[:i]
                    rotation_sum += positive_minimum(cumulative_scores(rotated, a, b)[1:])
                assert rotation_sum == max(0, scores[-1])
                for k in range(1, length + 1):
                    window_sum = sum(
                        max(0, min(scores[i + 1:i + k + 1]) - scores[i])
                        for i in range(length - k + 1)
                    )
                    assert scores[-1] <= window_sum + (k - 1) * (b - a)


def check_arithmetic_mean():
    for k in (1, 8, 16, 32, 128):
        counts = [surviving_words(k, r) for r in range(1, 6)]
        binomial_sum = sum(
            max(0, 8 * f - 3 * k) * comb(k, f) * 2**(k - f) for f in range(k + 1)
        )
        assert k * sum(counts) == binomial_sum
        if k == 128:
            assert counts[0] == 102765705687446058833582230899723628003317514858213539149279
            assert 87162 * 3**k < 10_000_000 * counts[0] < 87163 * 3**k

    k = 7
    direct_count = 0
    for x in range(1, 3**k + 1):
        digits = []
        for _ in range(k):
            digits.append(x % 3)
            x = T(x)
        direct_count += min(cumulative_scores(digits, 3, 8)[1:]) > 0
    assert direct_count == surviving_words(k, 1)


def check_cycle():
    heights = [44]
    while (x := T(heights[-1])) != 44:
        heights.append(x)
        assert len(heights) <= 12
    digits = [x % 3 for x in heights]
    assert len(heights) == 12 and cumulative_scores(digits, 3, 8)[-1] == 4
    hits = [
        x for i, x in enumerate(heights)
        if min(cumulative_scores(digits[i:] + digits[:i], 3, 8)[1:]) > 0
    ]
    assert hits == [105, 111, 99]


def check_seed():
    assert 4**200 > 2**83 * 3**200
    assert Fraction(18, 3 * 65_536) < Fraction(1, 10_000)
    assert (8 * Fraction(4149, 10_000) - 3) / 5 > Fraction(638, 10_000)
    n, k = 10_000, 128
    x = 8
    digits = []
    for _ in range(n + k - 1):
        digits.append(x % 3)
        x = T(x)
    scores = cumulative_scores(digits, 3, 8)
    hits = sum(min(scores[i + 1:i + k + 1]) > scores[i] for i in range(n))
    assert digits[:n].count(0) == 3446 and hits == 144
    print(f"{hits} of the first {n} positions from 8 pass the {k}-step test.")


if __name__ == "__main__":
    check_window_formulas()
    check_arithmetic_mean()
    check_cycle()
    check_seed()
    print("Finite-window inequalities, cyclic identities and exact residue counts passed.")
