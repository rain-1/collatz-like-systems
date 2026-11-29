"""Exact checks for renewal of the 128-step pass count in the 1932 permutation."""

from collections import Counter, deque
from fractions import Fraction
from math import gcd

from _perm_common import T


K = 128
ANCHOR = (2, 2, 2, 2, 0, 0, 0)


def passes(digits, k=K):
    scores = [0]
    for digit in digits:
        scores.append(scores[-1] + (5 if digit == 0 else -3))
    window = deque()
    result = []
    for j in range(1, len(scores)):
        while window and window[0] <= j-k:
            window.popleft()
        while window and scores[window[-1]] >= scores[j]:
            window.pop()
        window.append(j)
        if j >= k:
            result.append(scores[window[0]] > scores[j-k])
    return result


def periodic_passes(word):
    padded = list(word) + [word[i % len(word)] for i in range(K-1)]
    return passes(padded)


def follow(x, n):
    digits = []
    for _ in range(n):
        digits.append(x % 3)
        x = T(x)
    return digits, x


def compose(first, second):
    a, b, d = first
    u, v, w = second
    return u*a, u*b + v*d, w*d


def affine(word):
    result = 1, 0, 1
    for digit in word:
        result = compose(result, (2 if digit == 0 else 4, (0, -1, 1)[digit], 3))
    return result


def check_integer_step(digits):
    checkpoints = {10000: 144, 20000: 235, 40000: 429, 80000: 770,
                   160000: 1365, 320000: 2758}
    flags = passes(digits)
    assert len(flags) == max(checkpoints)
    total = 0
    peak_count, peak_length = 0, 1
    for n, passed in enumerate(flags, 1):
        total += passed
        if n in checkpoints:
            assert total == checkpoints[n]
        if n >= 10000 and total * peak_length > peak_count * n:
            peak_count, peak_length = total, n
    assert (peak_count, peak_length) == (194, 13013)
    assert 125 * peak_count < 8 * peak_length
    assert [i for i, good in enumerate(periodic_passes(ANCHOR)) if good] == [4]
    cycle, endpoint = follow(44, 12)
    assert endpoint == 44 and sum(periodic_passes(cycle)) == 3
    _, height = follow(8, 10000)
    assert height.bit_length() == 708
    assert 4**2430 * 3**10000 > (height+1) * 4**10000
    assert 3 * ((2429 - K + 1 + 11) // 12) == 576
    assert 2**103 < 3**65  # alpha < 27/65
    assert (Fraction(8, 125)-Fraction(1, 250)-Fraction(27, 65*7))*4096 > 2
    assert 4**7 > 4725 and 9*139 < 4725
    print("Integer 8: every prefix from 10,000 through 320,000 is good. Peak rate: 194/13013.")


def check_class_bound():
    states = Counter({0: 1})
    probabilities = [Fraction(1)]
    for d in range(1, K+1):
        nxt = Counter()
        for score, count in states.items():
            nxt[score + 5] += count
            if score > 3:
                nxt[score - 3] += 2*count
        states = nxt
        probabilities.append(Fraction(sum(states.values()), 3**d))
    p = probabilities[K]
    length = 10000
    variance = length*p*(1-p) + 2*p*sum(
        (length-d)*(probabilities[d]-p) for d in range(1, K)
    )
    assert Fraction(8716, 100) < length*p < Fraction(8717, 100)
    assert 758 < variance < 759
    assert 100*sum(states.values()) < 3**K
    assert Fraction(8, 125) - Fraction(3, 200) > Fraction(3, 64)


def check_balanced_anchor():
    length, falls = 20011, 8306
    assert gcd(length, falls) == 1
    assert 2**(2*length-falls) < 3**length < 2**(2*length-falls+1)
    assert Fraction(61, 147) < Fraction(falls, length) < Fraction(22, 53)
    assert 2**317 > 3**200
    assert 11*(Fraction(5, 12) - Fraction(61, 147)) < Fraction(1, 50)
    word = [0 if (i+1)*falls//length > i*falls//length else 2 for i in range(length)]
    flags = periodic_passes(word)
    wrapped = flags + flags[:11]
    assert all(sum(wrapped[i:i+12]) >= 2 for i in range(length))


def check_permanent_failure(digits):
    n, repeats, rises, falls = 10000, 12000, 6182, 4387
    prefix = digits[:n+K-1]
    word = prefix + [2] + list(ANCHOR)*repeats + [2]*rises + [0]*falls

    assert affine(ANCHOR) == (2048, 1400, 2187)
    q, d = 2048**repeats, 2187**repeats
    assert (d-q) % 139 == 0
    whole = affine(prefix + [2])
    whole = compose(whole, (q, 1400*((d-q)//139), d))
    whole = compose(whole, (4**rises, 4**rises - 3**rises, 3**rises))
    q, b, d = compose(whole, (2**falls, 0, 3**falls))
    den = d-q
    assert den > 0 and den % 2 and den % 3
    assert 0 < 1000*(b - 8*den) < den
    assert (b - 8*den) % 3**len(prefix) == 0
    flags = periodic_passes(word)
    assert sum(flags[:n]) == 144
    surplus = 0
    least = None
    for i, passed in enumerate(flags, 1):
        surplus += 125*passed - 8
        if i >= 2*n:
            least = surplus if least is None else min(least, surplus)
    assert least > 0 and surplus > 16*n
    print(f"Rational periodic witness: {len(word):,} steps, x in (8, 8.001), "
          f"least surplus from doubling to lap end {least:,}, full-lap surplus {surplus:,}.")


if __name__ == "__main__":
    digits, _ = follow(8, 320000+K-1)
    check_integer_step(digits)
    check_class_bound()
    check_balanced_anchor()
    check_permanent_failure(digits)
