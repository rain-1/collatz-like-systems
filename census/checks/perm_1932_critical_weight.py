"""Exact finite parts of the critical-weight and packet results for the 1932 map."""

from fractions import Fraction
from itertools import product

from _perm_common import T, Tinv
from perm_1932_weighted_clusters import HORIZON, block, trajectory


def check_sliding_identity():
    for k in range(1, 6):
        for steps in product((-3, 5), repeat=k + 1):
            scores = [0]
            for step in steps:
                scores.append(scores[-1] + step)
            for i in range(2):
                old = min(scores[i:i + k])
                new = min(scores[i + 1:i + k + 1])
                w = max(0, new - scores[i])
                v = max(0, old - scores[i + k])
                assert new - old == w - v


def check_rounding_bounds():
    # The proof uses ln 3 < 9/8 and exp(2) > 7.
    for arg, bound in ((Fraction(9, 8), 3), (Fraction(2), 7)):
        term = total = Fraction(1)
        for j in range(1, 7):
            term *= arg / j
            total += term
        assert total > bound
    assert 4 * (1 + 800 * Fraction(9, 8)) + 8 * Fraction(1153, 7) < 5000
    assert 12 * 2**2400 * 1000 < 3**2400
    assert 3 * 2400 - 381 >= Fraction(17, 6) * 2400
    assert 5000 < (Fraction(1, 4) - Fraction(1, 1000)) * 23078


def check_seed():
    n = 65536
    x, scores = 8, [0]
    for _ in range(n):
        scores.append(scores[-1] + (5 if x % 3 == 0 else -3))
        x = T(x)
        assert x != 8
    back = [max(0, min(scores[j-HORIZON:j]) - scores[j])
            for j in range(HORIZON, n + 1)]
    assert sum(back) == 23078 and sum(v > 0 for v in back) == 9158
    assert sum(back[:10000 - HORIZON + 1]) == 2841
    assert sum(block(scores, i, HORIZON)[1] for i in range(10000)) == 464
    print("8: no return through 65,536; backward weight 23,078 at 9,158 positions.")


def cycles_in_rectangle(maximum_minimum, maximum_period):
    cycles = {}
    for m in range(1, maximum_minimum + 1):
        forward = backward = m
        for _ in range(128):
            forward, backward = T(forward), Tinv(backward)
            if min(forward, backward) < m:
                break
        else:
            x = m
            for length in range(1, maximum_period + 1):
                x = Tinv(x)
                if x < m:
                    break
                if x == m:
                    heights, _ = trajectory(m, length)
                    assert heights[-1] == m and min(heights) == m
                    falls = sum(z % 3 == 0 for z in heights[:-1])
                    cycles[m] = length, falls
                    break
    return cycles


def check_cycle_classification():
    assert 26000 * (3**53 - 2**84) > 53 * 3**53
    assert 24000 * (2**233 - 3**147) > 147 * 2**233
    # exp(11) > (27/10)^11 > 1 + 3*32768/2.
    assert 27**11 > (1 + 3 * 32768 // 2) * 10**11
    assert Fraction(1, 8) + Fraction(11, 12) < Fraction(32768, 30000)
    assert 27**12 > (1 + 4 * 32768) * 10**12
    assert Fraction(1, 3) + 1 < Fraction(32768, 24000)
    cycles = cycles_in_rectangle(7500, 32768)
    assert cycles == {1: (1, 0), 2: (2, 1), 4: (5, 2), 44: (12, 5)}
    assert [m for m, (h, f) in cycles.items() if 53*f >= 22*h] == [2, 44]
    assert [m for m, (h, f) in cycles.items() if 147*f <= 61*h] == [1, 4]
    print("All cycles in the proved search rectangle (minimum: period, falls):", cycles)


def check_packet_cutoff():
    budget = Fraction(399, 1250)
    threshold = (3 + budget) / 8
    assert Fraction(39, 94) < threshold < Fraction(61, 147) < Fraction(22, 53)
    assert 22*94 - 39*53 == 1 and 94 + 53 == 147
    assert 2**233 > 3**147 and 2**84 < 3**53
    assert Fraction(22, 53) - Fraction(61, 147) == Fraction(1, 53 * 147)
    assert Fraction(1, 26000) - Fraction(1, 65536) > Fraction(7, 10 * 4 * 53 * 147)
    assert 27**11 > (1 + 3 * 65536 // 8) * 10**11
    assert Fraction(1, 32) + Fraction(11, 12) < 1
    for h in range(1, 147):
        f = threshold.numerator * h // threshold.denominator + 1
        assert Fraction(f, h) >= Fraction(22, 53)

    # A witness with all plus rises. Extra packets supply the forward lookahead.
    pair, five = [0, 2], [0, 0, 2, 2, 2]
    packet = (pair + five*2)*8 + (pair + five*3)*3
    assert (len(packet), packet.count(0)) == (147, 61)
    digits = packet * 3
    mult = den = 1
    add = 0
    for digit in digits:
        a, sign = (2, 0) if digit == 0 else (4, 1)
        mult, add, den = a*mult, a*add + sign*den, 3*den
    x = den + (-add * pow(mult, -1, den)) % den
    heights, scores = trajectory(x, len(digits))
    assert [z % 3 for z in heights[:-1]] == digits
    for i in (0, 147):
        assert heights[i + 147] > heights[i]
        assert sum(block(scores, j, HORIZON)[1] for j in range(i, i+147)) == 47
        assert scores[i + 147] - scores[i] == 47


if __name__ == "__main__":
    check_sliding_identity()
    check_rounding_bounds()
    check_seed()
    check_cycle_classification()
    check_packet_cutoff()
    print("Sliding identity, rounding constants, packet cutoff and expanding witness passed.")
