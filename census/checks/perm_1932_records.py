"""Exact checks for record renewal and the periodic rational example."""
from fractions import Fraction

from _perm_common import T, Tinv
from perm_1932_pass_renewal import K, affine, compose, passes, periodic_passes


def repeat(block, count):
    result = (1, 0, 1)
    while count:
        if count % 2:
            result = compose(result, block)
        count //= 2
        if count:
            block = compose(block, block)
    return result


def reflected(initial, flags):
    values = [initial]
    for passing in flags:
        values.append(max(0, values[-1] + 8 - 125*passing))
    return values


def check_integer_record():
    past, record = 111, 715
    z = 8
    for _ in range(past):
        z = Tinv(z)
    assert z == 3861
    heights = [z]
    for _ in range(past + record + 63 + K):
        heights.append(T(heights[-1]))
    digits = [x % 3 for x in heights]
    flags = passes(digits)
    assert heights[past] == 8
    assert 8*past - 125*sum(flags[:past]) == 13
    for initial in (0, 384):
        assert reflected(initial, flags[:past])[-1] == 425

    hs = reflected(425, flags[past:past+record+63])
    assert hs[record] == 5895 and max(hs[:record]) < 5895
    assert max(hs[record:record+63]) == 5895 and hs[record+63] == 5899
    scores = [0]
    for digit in digits[past:past+record]:
        scores.append(scores[-1] + (5 if digit == 0 else -3))
    assert scores[-1] <= min(scores[-K:-1])
    assert heights[past+record] == 509484692246492362593
    return heights[:past+record+1], digits[:past+record], hs[:record+1]


def check_rational(heights, prefix, integer_balances):
    contract = (0, 0, 0, 2, 2, 2, 2)
    expand = (0, 0, 2, 2, 2)
    assert affine(contract) == (2048, 4725, 2187)
    assert affine(expand) == (256, 333, 243)
    for word in (contract, expand):
        score = 0
        for digit in word:
            score += 5 if digit == 0 else -3
            assert score > 0

    u, s, t = 1024, 4538, 573
    lap = prefix + list(contract)*u + list(expand)*s + [0]*t
    a, b, d = affine(prefix)
    for word, count in ((contract, u), (expand, s), ((0,), t)):
        a, b, d = compose((a, b, d), repeat(affine(word), count))
    start = Fraction(b, d-a)
    den = start.denominator
    assert den % 2 and den % 3
    inv = pow(den, -1, 3)
    n = start.numerator
    minimum = n
    for i, digit in enumerate(lap):
        assert (n % 3)*inv % 3 == digit
        minimum = min(minimum, n)
        if i < len(heights):
            assert n > den*heights[i]
        if i == 111:
            assert 0 < 1000*(n-8*den) < den
        numerator = 2*n if digit == 0 else 4*n + (den if digit == 2 else -den)
        n, remainder = divmod(numerator, 3)
        assert remainder == 0
    assert n == start.numerator and minimum > 8*den

    flags = periodic_passes(lap)
    balance = highest_suffix = 0
    for passing in reversed(flags):
        balance += 8 - 125*passing
        highest_suffix = max(highest_suffix, balance)
    assert balance < 0
    trace = reflected(highest_suffix, flags)
    assert trace[-1] == trace[0] and trace[0] <= 384
    assert trace[111:len(prefix)+1] == integer_balances
    assert max(trace) == trace[len(prefix)] == 5895
    print(f"Rational example: {len(lap):,} steps close exactly; maximum H = {max(trace)}.")


def check_counting_constant():
    states = {0: 1}
    for _ in range(K):
        next_states = {}
        for score, count in states.items():
            for change, multiplicity in ((5, 1), (-3, 2)):
                new_score = score + change
                if new_score > 0:
                    next_states[new_score] = next_states.get(new_score, 0) + multiplicity*count
        states = next_states
    assert 100*sum(states.values()) < 3**K
    assert 101**64 < 2*100**64


if __name__ == "__main__":
    check_counting_constant()
    heights, prefix, balances = check_integer_record()
    print("Integer 8: H = 5,895 at step 715, next exceeded at step 778 (H = 5,899).")
    check_rational(heights, prefix, balances)
