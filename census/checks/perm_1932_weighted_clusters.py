"""Exact checks for the weighted blocks and short packets of the 1932 permutation."""

from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import product
from math import prod

from _perm_common import T, Tinv


HORIZON = 128
TYPES = {(1, 5): 1, (2, 2): 1, (4, 4): 2, (7, 3): 3, (12, 4): 5}
SMALL = {1, 2, 3, 4, 5, 6, 7, 9}


def trajectory(x, length):
    heights, scores = [x], [0]
    for _ in range(length):
        scores.append(scores[-1] + (5 if x % 3 == 0 else -3))
        x = T(x)
        heights.append(x)
    return heights, scores


def block(scores, i, k):
    future = scores[i + 1:i + k + 1]
    assert len(future) == k
    target = max(scores[i], min(future))
    h = next(h for h, s in enumerate(future, 1) if s <= target)
    return h, target - scores[i]


def groups(weights, k):
    starts = [i for i, w in enumerate(weights) if w > 0]
    clusters = []
    for i in starts:
        if not clusters or i - clusters[-1][-1] > k:
            clusters.append([])
        clusters[-1].append(i)
    return clusters


def check_accounting():
    for k in range(1, 5):
        for raw in product((-3, 5), repeat=8 + k):
            scores = [0]
            for s in raw:
                scores.append(scores[-1] + s)
            weights = [block(scores, i, k)[1] for i in range(8)]
            for cluster in groups(weights, k):
                a, b = cluster[0], cluster[-1]
                assert sum(weights[i] for i in cluster) == scores[b] - scores[a] + weights[b]
            i = 0
            while i < 8:
                h, w = block(scores, i, k)
                assert not any(weights[i + 1:i + h])
                if 5 * w > h:
                    assert (h, w) in TYPES
                i += h


def fixed_bound(h, f):
    slope = Fraction(2**(2 * h - f), 3**h)
    assert slope < 1
    return (Fraction(4, 3)**(h - f) - 1) / (1 - slope)


def check_heights():
    types = {
        (h, w): (3*h + w) // 8
        for w in range(1, 6) for h in range(1, 5*w)
        if (3*h + w) % 8 == 0 and (w != 5 or h == 1)
    }
    assert types == TYPES
    assert max(fixed_bound(h, f) for (h, _), f in types.items()) == Fraction(3449871, 7153) < 483
    exceptions, small_descents = [], []
    for x in range(1, 484):
        heights, scores = trajectory(x, HORIZON)
        for h, w in types:
            if scores[h] == w and all(s > w for s in scores[1:h]) and heights[h] >= x:
                exceptions.append((x, h, heights[h]))
        h, w = block(scores, 0, HORIZON)
        if 5*w > h:
            small_descents.append((x, h, heights[h]))
    assert exceptions == [(3, 2, 3)]
    assert small_descents == [(3, 2, 3), (111, 2, 99)]

    first, _ = trajectory(8, 30)
    assert 8 not in first[1:] and sum(x % 3 != 0 for x in first[:-1]) >= 9
    q = prod(Fraction(4*z - 1, 4*z) for z in range(10, 23, 3))
    assert q == Fraction(12578895, 13697024) and q**3 > Fraction(243, 256)**5
    assert Fraction(59, 60)**3 * Fraction(256, 243) > 1
    candidates = set()
    for v in range(1, 15):
        for _ in range(6):
            candidates.add(v)
            v = Tinv(v)
    assert len(candidates - SMALL) == 17
    for x in candidates - SMALL:
        heights, _ = trajectory(x, 6)
        for h in range(1, 7):
            f = sum(y % 3 == 0 for y in heights[:h])
            if h - f < 5 and 5*f <= 2*h:
                assert heights[h] > x


def check_mixed_packets():
    assert max(fixed_bound(h, (5*h + 11) // 12) for h in range(1, 13)) == Fraction(3449871, 7153)
    for x, y, length, weight in ((105, 111, 5, 1), (111, 99, 2, 2), (99, 105, 5, 1)):
        heights, scores = trajectory(x, HORIZON)
        assert block(scores, 0, HORIZON) == (length, weight) and heights[length] == y
    excluded = set()
    for seed, period in ((2, 2), (44, 12)):
        heights, _ = trajectory(seed, period)
        assert heights[-1] == seed and len(set(heights[:-1])) == period
        assert 12 * sum(x % 3 == 0 for x in heights[:-1]) >= 5*period
        excluded.update(heights[:-1])
    graph = {}
    for x in range(1, 484):
        if x in excluded:
            continue
        heights, _ = trajectory(x, 12)
        f = 0
        graph[x] = []
        for h in range(1, 13):
            f += heights[h - 1] % 3 == 0
            if 12*f >= 5*h:
                assert heights[h] <= 483 and heights[h] not in excluded
                graph[x].append((h, heights[h]))
    visiting = set()

    @cache
    def longest(x):
        assert x not in visiting, f"cycle in the remaining packet graph at {x}"
        visiting.add(x)
        result = max((h + longest(y) for h, y in graph[x]), default=0)
        visiting.remove(x)
        return result

    assert max(map(longest, graph)) == 64
    assert [x for x in graph if longest(x) == 64] == [440]
    assert 2**27 > 3**17


def check_growing_pattern():
    masks = []
    for mask in product((0, 1), repeat=5):
        s = 0
        scores = []
        for bit in mask:
            s += 5 if bit == 0 else -3
            scores.append(s)
        if s == 1 and min(scores[:-1]) > s:
            masks.append(mask)
    assert masks == [(0, 0, 1, 1, 1), (0, 1, 0, 1, 1)]
    patterns = {(0, 1) + a + b + c for a, b, c in product(masks, repeat=3)}
    constants = []
    for pattern in patterns:
        c = 0
        for j, bit in enumerate(pattern):
            c = 4*c + 3**j if bit else 2*c
        constants.append(c)
    assert max(constants) == 610150269 < 121 * (2**27 - 3**17)
    assert 333 < 121 * (256 - 243)
    for x in range(1, 122):
        heights, _ = trajectory(x, 17)
        assert tuple(int(y % 3 != 0) for y in heights[:-1]) not in patterns

    short = [0, 2]
    neutral = [0, 0, 2, 2, 2]
    pattern = short + 3 * neutral
    prefix, _ = trajectory(8, 12)
    digits = [x % 3 for x in prefix[:-1]] + pattern * 12
    scale, shift, denominator = 1, 0, 1
    for digit in digits:
        multiplier = 2 if digit == 0 else 4
        sign = (0, -1, 1)[digit]
        shift = multiplier * shift + sign * denominator
        scale *= multiplier
        denominator *= 3
    witness = (-shift * pow(scale, -1, denominator)) % denominator + denominator
    heights, scores = trajectory(witness, len(digits))
    assert [x % 3 for x in heights[:-1]] == digits
    for i in range(12, 12 + 4 * 17, 17):
        assert heights[i + 17] > heights[i]
        assert block(scores, i, HORIZON) == (2, 2)
        assert all(block(scores, i + offset, HORIZON) == (5, 1) for offset in (2, 7, 12))
        assert sum(block(scores, j, HORIZON)[1] for j in range(i, i + 17)) == 5


def check_seed():
    n = 10_000
    heights, scores = trajectory(8, n + HORIZON)
    weights = [block(scores, i, HORIZON)[1] for i in range(n)]
    assert sum(weights) == 464
    i = cost = savings = 0
    counts = Counter()
    while i < n:
        h, w = block(scores, i, HORIZON)
        if i + h > n:
            break
        change = 5*w - h
        assert (heights[i+h] < heights[i]) == (change > 0)
        assert heights[i+h] != heights[i]
        if change > 0:
            counts[h, w] += 1
            cost += change
        else:
            savings -= change
        i += h
    assert counts == {(1, 5): 60, (2, 2): 43, (4, 4): 2, (7, 3): 5, (12, 4): 1}
    assert (i, cost, savings) == (9969, 1864, 9513)
    assert 5 * sum(weights[:i]) - i == cost - savings
    clusters = groups(weights[:i], HORIZON)
    total_length, starts, ends = 0, 1, 1
    for cluster in clusters:
        a, b = cluster[0], cluster[-1]
        r = b + block(scores, b, HORIZON)[0]
        assert scores[r] - scores[a] == sum(weights[j] for j in cluster)
        total_length += r - a
        starts *= heights[a]
        ends *= heights[r]
    assert len(clusters) == 20 and total_length == 1776 and ends > 2**13 * starts
    assert 2**103 < 3**65
    assert Fraction(5, 12) - Fraction(27, 65) - Fraction(1, 32768) > Fraction(1, 800)
    assert (8 * Fraction(27, 65) - 3) * Fraction(3, 5) + Fraction(17, 4096) < Fraction(1, 5)
    print("At step 9,969: 20 clusters, 1,776 charged steps, 464 weight, 1,864 cost and 9,513 savings.")


if __name__ == "__main__":
    check_accounting()
    check_heights()
    check_mixed_packets()
    check_growing_pattern()
    check_seed()
    print("Five descent types, mixed packet classification, cluster identities and bounds passed.")
