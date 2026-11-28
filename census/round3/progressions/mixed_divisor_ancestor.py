"""Construct an ancestor in a specified progression for the three mixed-divisor maps.

The returned instructions start at g**exponent * root. A move (s, 1) scales
by s, and (s, l) sends z to (s*z-1)/l. Keeping the power symbolic is useful
even for small examples.
"""

from collections import deque
from math import gcd, lcm, prod


SYSTEMS = {((2, 3), 5), ((2, 3), 7), ((2, 3, 5), 7)}


def split_power(n, p):
    exponent = 0
    while n % p == 0:
        n //= p
        exponent += 1
    return exponent, n


def order(g, modulus):
    if modulus == 1:
        return 1
    value, size = g % modulus, 1
    while value != 1:
        value = value * g % modulus
        size += 1
    return size


def exponent_in_class(g, initial, step, multiplier, residue, modulus, choices):
    for i in range(choices):
        h = initial + step * i
        if pow(g, h, modulus) * multiplier % modulus == residue % modulus:
            return h
    raise ArithmeticError("the required exponent class was absent")


def good_modulus_path(start, target, q, product, prime):
    queue = deque([start])
    parent = {start: None}
    while target not in parent:
        x = queue.popleft()
        for move, value in [((2, 1), 2*x), ((product, prime), (product*x-1)*pow(prime, -1, q))]:
            nxt = value % q
            if nxt not in parent:
                parent[nxt] = (x, move)
                queue.append(nxt)
    path = []
    while target != start:
        target, move = parent[target]
        path.append(move)
    return path[::-1]


def construct(divisors, prime, root, residue, modulus, minimum=1):
    if (divisors, prime) not in SYSTEMS or modulus < 1 or minimum < 1:
        raise ValueError("unsupported system, modulus, or minimum")
    product = prod(divisors)
    if root < 1 or gcd(root, product * prime) != 1:
        raise ValueError("root must be a positive core coprime to the multiplier")
    suffix = []
    twos, odd_part = split_power(modulus, 2)
    if twos:
        x = residue % modulus or modulus
        prefix = []
        expansions = 0
        while twos:
            divisor = next((p for p in divisors if x % p == 0), None)
            if divisor is None:
                x = prime*x + 1
                expansions += 1
                prefix.append((1, prime))
            else:
                x //= divisor
                twos -= divisor == 2
                prefix.append((divisor, 1))
        suffix = prefix[::-1]
        modulus, residue = odd_part * (product//2) * prime**expansions, x

    for i in range(len(divisors)-1, 0, -1):
        p = divisors[i]
        power, m = split_power(modulus, p)
        if not power:
            continue
        pv = p**power
        source = residue % modulus or modulus
        t = source
        for earlier in divisors[1:i+1]:
            _, t = split_power(t, earlier)
        a = exponent_in_class(2, 0, 1, -pow(prime, -1, pv), t, pv, (p-1)*(pv//p))
        enlarged = m * prod(divisors[1:i])
        h = pv * 2 * prod(divisors[i+1:])
        local_target = pow(pow(2, a, enlarged), -1, enlarged) * t % enlarged
        modulus = prime * enlarged
        residue = (prime*local_target + 1) * pow(h, -1, modulus) % modulus
        suffix = [(h, prime), ((source//t) * 2**a, 1)] + suffix

    depth, q = split_power(modulus, prime)
    g = 2 if prime == 5 else 3
    o = order(g, q)
    d = 1 + split_power(o, prime)[0]
    ld = prime**d
    period_d = (prime-1)*(ld//prime)
    h0 = exponent_in_class(g, 0, 1, root, pow(product-prime, -1, ld), ld, period_d)
    start = pow(g, h0, q) * root % q
    for _ in range(d):
        start = (product*start-1) * pow(prime, -1, q) % q
    path = [(product, prime)]*d + good_modulus_path(start, residue % q, q, product, prime)

    precision = prime**depth
    target = residue % precision
    for scale, denominator in reversed(path):
        precision *= denominator
        target = (denominator*target + int(denominator != 1)) * pow(scale, -1, precision) % precision
    h, period = h0, lcm(o, period_d)
    while ld < precision:
        ld *= prime
        h = exponent_in_class(g, h, period, root, target, ld, prime)
        period *= prime

    moves = path + suffix
    needed = minimum
    for scale, denominator in reversed(moves):
        needed = max(1, (denominator*needed + int(denominator != 1) + scale-1)//scale)
    h += max(0, (needed.bit_length()-h + period-1)//period) * period
    return g, h, moves
