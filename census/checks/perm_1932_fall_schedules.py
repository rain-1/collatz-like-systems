"""Exact certificates for the fall-discrepancy and changing-slope bounds."""

from collections import Counter
from fractions import Fraction

from _perm_common import T, Tinv, cycle_of


def check_closing_identity():
    for minimum in (2, 4, 44):
        heights = cycle_of(T, minimum, 12)
        length = len(heights)
        falls = [0]
        rounding = [Fraction(1)]
        for x in heights:
            fall = x % 3 == 0
            falls.append(falls[-1]+fall)
            factor = Fraction(3*T(x), (2 if fall else 4)*x)
            rounding.append(rounding[-1]*factor)
        for j, x in enumerate(heights):
            exponent = j*falls[-1]-length*falls[j]
            suffix = rounding[-1]/rounding[j]
            assert (Fraction(x, minimum)**length ==
                    Fraction(2)**exponent * rounding[j]**(length-j) / suffix**j)


def check_checkpoint_constants():
    length = 2621440127
    assert 31+24*length < 31*2**31
    assert Fraction(3, 62)+Fraction(31, 12) < 3
    assert 214218670-1-3-3 == 214218663
    assert 2*214218663 == 428437326


def check_return_segment():
    x = 8
    backward_digits = []
    for j in range(1, 20001):
        previous = Tinv(x)
        assert T(previous) == x and previous <= 2*x
        x = previous
        if j > 101:
            backward_digits.append(x % 3 == 0)
    assert 3+20000 < 123620076
    digits = backward_digits[::-1]
    start = 0
    pair_types = set()
    intervals = []
    for end in range(1, len(digits)):
        if end > start and digits[end-1] == digits[end]:
            pair_types.add(digits[end])
        if len(pair_types) == 2:
            intervals.append((start, end))
            start = end+1
            pair_types.clear()
    assert len(digits) == 19899 and len(intervals) == 2243
    assert all(a[1] < b[0] for a, b in zip(intervals, intervals[1:]))
    for start, end in intervals:
        pairs = set(zip(digits[start:end], digits[start+1:end+1]))
        assert (True, True) in pairs and (False, False) in pairs
    print("Return segment: 2,243 disjoint intervals each contain consecutive falls and consecutive rises.")

    fall_positions = [i for i, fall in enumerate(digits) if fall]
    gaps = [b-a-1 for a, b in zip(fall_positions, fall_positions[1:])]
    counts = Counter(gaps)
    assert (len(gaps), counts[0], counts[1]) == (9993, 5004, 2476)
    best = max(counts[i]+counts[i+1] for i in range(max(counts)+1))
    assert len(gaps)-best == 2513
    zero_seen = long_seen = False
    mixed_lists = 0
    for gap in gaps:
        zero_seen |= gap == 0
        long_seen |= gap >= 2
        if zero_seen and long_seen:
            mixed_lists += 1
            zero_seen = long_seen = False
    assert mixed_lists == 2170
    print("A single rate for the return gaps requires at least 2,513 exceptional gap lengths.")


if __name__ == "__main__":
    check_closing_identity()
    check_checkpoint_constants()
    check_return_segment()
