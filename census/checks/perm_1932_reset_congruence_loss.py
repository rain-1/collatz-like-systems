"""Check the identical-prefix words that yield opposite third reset transitions."""

from perm_1932_pass_renewal import K, passes


def reset_inputs(digits):
    balance = 0
    resets = []
    for i, passing in enumerate(passes(digits)):
        balance = max(0, balance+8-125*passing)
        if balance == 0:
            resets.append(i)
    return resets


def check_words(m):
    k = (64*m + 116)//117
    block = [0]*3 + [2]*5
    increase = [0] + block*m + [0]*(k-1)
    length = 8*m+k
    assert len(increase) == length and length >= 17550
    assert 1 <= 64*m-117*(k-1) <= 117
    prefix = [0] + increase
    first = reset_inputs(prefix + [0]*(K+1))
    second = reset_inputs(prefix + increase + [0]*(K+1))
    assert first[:4] == [0, 1, 1+length, 2+length]
    assert second[:4] == [0, 1, 1+length, 1+2*length]


if __name__ == "__main__":
    for parameter in (3000, 3042, 3510):
        check_words(parameter)
    print("Same first decrease and long increase, with both possible directions for the third reset transition.")
