"""Exact bounds for a cycle through 8 with a prescribed number of drops between minima."""
from fractions import Fraction
from math import ceil

from _perm_common import T, Tinv


def maximum_charge(h):
    """For each fall length, take the least expansion multiplier exceeding one."""
    z = Fraction(1)
    charge = Fraction(0)
    for falls in range(1, h + 1):
        z *= Fraction(2, 3)
        while z <= 1:
            z *= Fraction(4, 3)
        charge = max(charge, Fraction(3 * falls, 4) * z / (z - 1))
    return charge


def period_bound(drops):
    assert drops >= 1
    log_height = Fraction(3)  # log_2(8)
    falling_steps_on_drops = 0
    for _ in range(drops):
        falling_steps_on_drops += int(log_height)
        log_height *= Fraction(8, 5)
    h = ceil(log_height)
    bound = Fraction(5, 2) * falling_steps_on_drops * (1 + maximum_charge(h))
    return falling_steps_on_drops, h, ceil(bound) - 1


def previous_block(end):
    """Reverse the falls and then the rises until the preceding even minimum."""
    n = end
    falls = rises = 0
    while n % 2 == 0:
        n = Tinv(n)
        falls += 1
    while n % 2:
        n = Tinv(n)
        rises += 1
    return n, rises, falls


def check_block_inequalities():
    for end in range(2, 20000, 2):
        if end % 3 == 0:
            continue
        start, k, ell = previous_block(end)
        peak = (end >> ell) * 3**ell
        assert start < peak and end == (end >> ell) << ell
        z = Fraction(4, 3)**k * Fraction(2, 3)**ell
        correction = Fraction(2, 3)**ell
        assert z*(start-1) + correction <= end <= z*(start+1) - correction
        if start < end:
            assert z > 1 and Fraction(end, start) >= 3*z/(z+2)
        elif start > end:
            assert z < 1


def check_seed_and_examples():
    n = last_minimum = 8
    drops = 0
    for step in range(1, 124):
        previous, n = n, T(n)
        assert n != 8
        if previous % 3 == 0 and n % 3:
            drops += n < last_minimum
            last_minimum = n
    assert (n, drops) == (34766, 11)
    for count in (1, 2, 10, 100):
        n = 2 + 6 * 9**count
        for i in range(1, count + 1):
            peak = T(n)
            new = T(peak)
            assert n < peak and new < n and peak % 3 == 0 and new % 3 == 2
            assert new == 2 + 6 * 8**i * 9**(count-i)
            n = new


if __name__ == "__main__":
    check_block_inequalities()
    check_seed_and_examples()
    assert 3**5 < 2**8
    expected = {3: (14, 13, 12786), 7: (126, 81, 1985293),
                10: (540, 330, 125920020)}
    for d, row in expected.items():
        assert period_bound(d) == row
        print(f"At most {d} dropping blocks: period <= {row[2]:,}")
    print("The first 123 steps from 8 already contain 11 dropping blocks.")
