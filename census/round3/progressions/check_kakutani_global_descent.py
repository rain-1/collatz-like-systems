"""Exact checks for the weights and a concrete two-sided descent obstruction."""

from fractions import Fraction
from math import gcd


def check_weights():
    # Exponents i >= 1 of 2; the third-power exponent j is zero or positive.
    even_i = Fraction(1, 16) / (1 - Fraction(1, 16))
    odd_i = Fraction(1, 4) / (1 - Fraction(1, 16))
    positive_j = Fraction(1, 9) / (1 - Fraction(1, 9))
    groups = {4: even_i, 2: odd_i, 0: (even_i + odd_i) * positive_j}
    states = (1, 5)
    matrix = [[Fraction(0) for _ in states] for _ in states]
    for i, state in enumerate(states):
        for residue, total in groups.items():
            dest = ((residue * state + 1) * pow(5, -1, 6)) % 6
            if dest in states:
                matrix[i][states.index(dest)] += 5 * total
    assert matrix == [[Fraction(1, 3), Fraction(5, 24)],
                      [Fraction(4, 3), Fraction(5, 24)]]
    vector = [1, Fraction(9, 4)]
    q = max(sum(entry * v for entry, v in zip(row, vector)) / vector[i]
            for i, row in enumerate(matrix))
    assert q == Fraction(77, 96)
    other_anchors = q * vector[1] * Fraction(5, 6)**2 * (Fraction(1, 25) + Fraction(1, 10))
    bad = Fraction(1, 5) + q * (q - Fraction(5, 16)) + other_anchors
    assert bad == Fraction(8849, 11520) < Fraction(4, 5)
    print(f"uncovered unit mass at least {Fraction(4, 5) - bad}")


def core(n):
    for p in (2, 3):
        while n % p == 0:
            n //= p
    return n


def smaller_ancestor(z, cutoff, remaining):
    if z < cutoff:
        return z
    if remaining == 0:
        return None
    # G(v) <= 3v. The immediate predecessor on any successful path is at
    # most 3**(remaining-1) times the largest admissible start.
    limit = (5 * 3**(remaining-1) * (cutoff-1) + 1) // z
    power_of_two = 2
    while power_of_two <= limit:
        h = power_of_two
        while h <= limit:
            pred, rem = divmod(h*z - 1, 5)
            if rem == 0 and gcd(pred, 6) == 1:
                assert core(5*pred + 1) == z
                witness = smaller_ancestor(pred, cutoff, remaining-1)
                if witness is not None:
                    return witness
            h *= 3
        power_of_two *= 2
    return None


def check_example():
    # A convenient finite example, independent of the proof's size bound.
    x, depth = 374_218_751, 6
    assert x % (6 * 4**depth) == 6 * 4**depth - 1
    assert x % 5**depth == 1
    z = x
    for t in range(depth + 1):
        assert 4**t * (z + 1) == 5**t * (x + 1)
        assert smaller_ancestor(z, x, depth) is None
        z = core(5*z + 1)
    orbit = x
    raw_steps = core_steps = 0
    while orbit != 1 and raw_steps < 94:
        if orbit % 2 == 0:
            orbit //= 2
        elif orbit % 3 == 0:
            orbit //= 3
        else:
            orbit = 5*orbit + 1
            core_steps += 1
        raw_steps += 1
    assert (orbit, raw_steps, core_steps) == (1, 94, 22)
    print(f"no smaller core merges with {x} within {depth} steps on each side")
    print(f"the same start reaches 1 after {core_steps} core steps ({raw_steps} raw steps)")


if __name__ == "__main__":
    check_weights()
    check_example()
