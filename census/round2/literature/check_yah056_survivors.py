"""Finite checks for yah056_survivors.md. Run with Python 3."""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import comb, lcm, log, prod


COST = {"A": 2, "B": 3}
SLOPE = {"A": Fraction(3, 4), "B": Fraction(9, 8)}


def advance(x, letter):
    return SLOPE[letter] * x + (Fraction(1, 4) if letter == "A" else 0)


def check_word_counts():
    for size in range(1, 13):
        counts = Counter()
        for word in product("AB", repeat=size):
            cost = sum(COST[letter] for letter in word)
            slope = prod(SLOPE[letter] for letter in word)
            counts[cost, slope] += 1
        for b in range(size + 1):
            cost = 2 * size + b
            slope = Fraction(3 ** (size + b), 2**cost)
            assert counts.pop((cost, slope)) == comb(size, b)
        assert not counts

    p = log(4 / 3) / log(3 / 2)
    s = -(p * log(p) + (1 - p) * log(1 - p)) / ((2 + p) * log(2))
    t = (log(p) + 3 * s * log(2)) / log(9 / 8)
    assert abs(log(1 - p) + 2 * s * log(2) - t * log(3 / 4)) < 1e-12
    assert abs(1 / s - 3.116703250296) < 1e-10
    print(f"s = {s:.12f}, 1/s = {1/s:.12f}, c* = {1/(s*log(1.5)):.12f}")


def rational_cycles():
    # Positive rational cycles exercise both branches and repeated wraps.
    # One common odd denominator then gives integer coordinates for word decoding.
    edges = {}
    for word in ("A", "AB", "ABB", "AABB", "AABABB", "AAABBBBBBB"):
        intercept = Fraction(0)
        for letter in word:
            intercept = advance(intercept, letter)
        slope = prod(SLOPE[letter] for letter in word)
        assert slope < 1
        first = intercept / (1 - slope)
        x = first
        for letter in word:
            y = advance(x, letter)
            assert edges.setdefault(x, (letter, y)) == (letter, y)
            x = y
        assert x == first
    denominator = lcm(*(x.denominator for x in edges))
    assert denominator % 2 and denominator % 3
    return {int(x * denominator): (letter, int(y * denominator))
            for x, (letter, y) in edges.items()}, denominator


def check_expanded_positions():
    edges, denominator = rational_cycles()
    ticks = {}
    for x, (letter, y) in edges.items():
        for r in range(COST[letter]):
            ticks[x, r] = ((x, r + 1) if r + 1 < COST[letter] else (y, 0))
    assert set(ticks.values()) == set(ticks)
    for cutoff in sorted(edges):
        k = (cutoff - 1).bit_length() + 2
        low = [z for z in ticks if z[0] <= cutoff]
        images = []
        tick_counts = Counter()
        word_sources = {}
        for x, r in low:
            pos = (x, r)
            word = []
            correction = Fraction(1)
            slope = Fraction(1)
            for _ in range(k):
                v, offset = pos
                letter, _ = edges[v]
                pos = ticks[pos]
                if offset + 1 == COST[letter]:
                    word.append(letter)
                    tick_counts[v] += 1
                    slope *= SLOPE[letter]
                    if letter == "A":
                        correction *= 1 + Fraction(denominator, 3 * v)
            y, end_offset = pos
            assert sum(COST[letter] for letter in word) == k + r - end_offset
            assert Fraction(y, x) == slope * correction
            assert word_sources.setdefault(tuple(word), x) == x
            images.append(pos)
        assert max(tick_counts.values()) <= k
        assert len(set(images)) == len(low)
        assert prod(y for y, _ in images) >= prod(x for x, _ in low)
    print(f"checked {len(edges)} height cutoffs on {len(ticks)} expanded positions")


if __name__ == "__main__":
    check_word_counts()
    check_expanded_positions()
