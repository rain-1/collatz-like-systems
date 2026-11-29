"""Exact arithmetic for transitions between reset inputs of the 1932 permutation."""

from fractions import Fraction

from _perm_common import T, Tinv
from perm_1932_pass_renewal import K, follow, passes


MAX_DROP_LENGTH = 17549
WORD_LENGTH = MAX_DROP_LENGTH + K


def decreasing_reset_length(residue):
    """For a known reset input >= 2**80, give its next lower link length, or None.

    None means that its immediate successor among reset inputs is higher or
    does not exist. Only the residue modulo 3**WORD_LENGTH is used.
    """
    digits, _ = follow(residue % (3**WORD_LENGTH), WORD_LENGTH)
    flags = passes(digits)
    if not flags[0]:
        return None
    balance = falls = 0
    for n in range(1, MAX_DROP_LENGTH+1):
        falls += digits[n-1] == 0
        balance += 8 - 125*flags[n]
        if balance <= 0:
            return n if 31867*falls > 13226*n else None
    return None


def check_bounds():
    assert 3**28000 < 2**44379  # log2(4/3) - 83/200 > 1/28000
    assert Fraction(117 + 25*381 + 376, 200) < 51
    loss = Fraction(1, 10**6)
    assert (4*2**19-1)*Fraction(2, 3) > 1/loss
    assert Fraction(1, 28000)-loss > Fraction(1, 30000)
    assert Fraction(1, 28000) > 2*loss
    assert 117*150 == 17550
    assert WORD_LENGTH == 17677
    assert 2**(2*79335-32927) > 3**79335
    assert 2**(2*31867-13226) < 3**31867
    assert 13226*79335 - 32927*31867 == 1
    assert (1-Fraction(17550, 79335))/31867 > Fraction(1, 45000)
    assert Fraction(17550*3, 2*(4*2**29-1)) < Fraction(1, 45000)

    # Inputs from the stored forward/reverse verification.
    checkpoint = 425 + 8*2621440000 - 125*22814426
    assert checkpoint == 18119717175 and checkpoint-117*127 > 117
    bits = 214218669 - Fraction(checkpoint+8*127+376, 200)
    assert bits == Fraction(123620076165, 1000)
    assert 3**200 < 2**317
    assert (123620076-70)*200//117+1 == 211316250


def check_backward_resets():
    past = 20000
    heights = [8]
    for _ in range(past):
        heights.append(Tinv(heights[-1]))
    heights.reverse()
    for _ in range(K):
        heights.append(T(heights[-1]))
    assert all(T(u) == v for u, v in zip(heights, heights[1:]))

    digits = [x % 3 for x in heights]
    flags = passes(digits[:-1])
    scores = [0]
    for digit in digits[:-1]:
        scores.append(scores[-1] + (5 if digit == 0 else -3))
    minima = [min(scores[i:i+K]) for i in range(past+2)]
    slack = [5*flags[i] - (minima[i+1]-minima[i]) for i in range(past+1)]
    assert min(slack) >= 0

    # Bound (3), applied to a shortest maximizing suffix, gives this upper
    # bound at the oldest input. Monotonicity certifies all values after
    # the two reflected trajectories agree.
    lower = 0
    upper = 25*381 + 376 + 200*heights[0].bit_length()
    resets = []
    for i, passing in enumerate(flags):
        old_lower, old_upper = lower, upper
        increment = 8 - 125*passing
        lower, upper = max(0, lower+increment), max(0, upper+increment)
        if upper == 0 and old_lower == old_upper:
            resets.append((i, old_upper))
    assert resets[-1][0] == past-101 and heights[past-101:past-99] == [2142, 1428]

    for (a, _), (b, terminal_balance) in zip(resets, resets[1:]):
        length = b-a
        falls = digits[a:b].count(0)
        passing = sum(flags[a:b])
        total_slack = sum(slack[a:b])
        assert 8*length - 125*passing == terminal_balance-117
        assert 200*falls == 83*length+117-terminal_balance-25*total_slack
        if heights[a] >= 2**70 and heights[b] <= heights[a]:
            assert 3*heights[b] >= 2*heights[a]
            assert (3*heights[b] == 2*heights[a]) == (length == 1)
            assert 150*(terminal_balance+25*total_slack)+length < 150*117

    a, b = past-5220, past-5172
    assert [(i, h) for i, h in resets if a <= i <= b] == [(a, 8), (b, 1)]
    assert heights[a].bit_length() == heights[b].bit_length() == 461
    assert heights[b] < heights[a]
    assert digits[a:b].count(0) == 20 and sum(flags[a:b]) == 4
    assert [(i-a, slack[i]) for i in range(a, b) if slack[i]] == [(17, 4)]
    assert decreasing_reset_length(heights[a]) == 48
    print("Four units occur on the 48-step decreasing reset transition from time -5220 to -5172.")

    threshold = 2**256
    a, b = past-3240, past-3236
    assert [i for i, _ in resets if a <= i <= b] == [a, b]
    assert heights[a] >= threshold and sum(slack[a:b]) == 1
    assert digits[a:b] == [0, 0, 2, 1] and 81*heights[b] == 64*heights[a]+9
    assert decreasing_reset_length(heights[a]) == 4
    assert all(heights[i] < threshold for i, _ in resets if i >= b)
    print("Last downward crossing of 2^256 by reset inputs before 8: times -3240 and -3236.")

    rising_start = next(a for (a, _), (b, _) in zip(resets, resets[1:])
                        if 2**80 <= heights[a] < heights[b])
    assert decreasing_reset_length(heights[rising_start]) is None


if __name__ == "__main__":
    check_bounds()
    check_backward_resets()
