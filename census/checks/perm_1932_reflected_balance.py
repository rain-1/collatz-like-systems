"""Exact finite checks for the integer function defined by past pass balances."""

from fractions import Fraction

from _perm_common import Tinv
from perm_1932_critical_weight import cycles_in_rectangle
from perm_1932_pass_renewal import K, follow, passes, periodic_passes


def backward_word(y, length):
    """Return forward branch digits read backwards from y, and the earliest height."""
    word = bytearray()
    while len(word) < length:
        h = min(24, length - len(word))
        high = y >> (2*h)
        low = y & ((1 << (2*h)) - 1)
        bits = 0
        for _ in range(h):
            if low % 2 == 0:
                word.append(0)
                bits += 1
            else:
                word.append(1 if low % 4 == 1 else 2)
                bits += 2
            low = Tinv(low)
        y = ((high * 3**h) << (2*h-bits)) + low
    return word, y


def reflected_balance(y):
    """Return H(y), its shortest maximizing length, terminal score drop, lookback limit."""
    if y < 2:
        raise ValueError("the finite balance is defined for integers at least 2")
    future, _ = follow(y, K-1)
    score = lowest = 0
    for digit in future:
        score += 5 if digit == 0 else -3
        lowest = min(lowest, score)
    drop = -lowest
    limit = 280 * (25*drop + 376 + 200*(y-1).bit_length())
    past, _ = backward_word(y, limit)
    past.reverse()
    past.extend(future)
    balance = maximum = shortest = 0
    for n, passing in enumerate(reversed(passes(past)), 1):
        balance += 8-125*passing
        if balance > maximum:
            maximum, shortest = balance, n
    return maximum, shortest, drop, limit


def check_seed():
    for length in (1, 23, 24, 25, 127, 1000):
        y = 8
        expected = []
        for _ in range(length):
            y = Tinv(y)
            expected.append(y % 3)
        digits, earliest = backward_word(8, length)
        assert list(digits) == expected and earliest == y
    assert backward_word(8, 100)[1] == 1428
    assert reflected_balance(8) == (425, 100, 82, 847280)
    assert reflected_balance(11)[0] == 433
    digits, _ = follow(8, 10000+K-1)
    balance = 0
    for passing in passes(digits):
        balance += 8-125*passing
        assert balance >= 0
    assert 425 + 8*655360000 - 125*5701106 == 4530242175
    print("H(8) = 425, first attained 100 steps back; H(11) = 433.")


def check_balanced_block():
    length, falls = 20011, 8305
    f = Fraction(falls, length)
    assert Fraction(83, 200) < f < Fraction(5, 12)
    assert 11*(Fraction(5, 12) - Fraction(83, 200)) < Fraction(1, 50)
    assert 2**(2*length-falls-1) < 3**length < 2**(2*length-falls)
    word = [0 if (i+1)*falls//length > i*falls//length else 2 for i in range(length)]
    flags = passes(word)
    assert all(sum(flags[i:i+12]) >= 2 for i in range(len(flags)-11))
    assert 8*length - 125*sum(flags) < -100000


def check_cycle_bound():
    assert 200*(2**317-3**200) > 2**317
    assert 27**13 > (1+4*65536)*10**13  # ln(1+4*65536) < 13.
    assert 27**11 > 28000*10**11
    assert Fraction(1, 3) + Fraction(13, 12) < Fraction(65536, 40000)
    cycles = cycles_in_rectangle(10000, 65536)
    assert cycles == {1: (1, 0), 2: (2, 1), 4: (5, 2), 44: (12, 5)}
    for y, (length, _) in cycles.items():
        word, end = follow(y, length)
        assert end == y
        budget = 8*length-125*sum(periodic_passes(word))
        assert (budget < 0) == (y > 1)
    print("Verified the cycle bound and the sign of each exceptional lap balance.")


if __name__ == "__main__":
    check_seed()
    check_balanced_block()
    check_cycle_bound()
