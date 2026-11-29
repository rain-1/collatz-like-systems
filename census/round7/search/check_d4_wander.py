"""Exact check (REFEREE1 repair 3): D4 wanders for 1 <= j <= 11 and fails at j = 12.

D4 = positive integers whose binary expansion has every 1 followed by at least three 0s
(set bits at positions p_1 > ... > p_t with p_t >= 3 and p_i - p_{i+1} >= 4).

Method, independent of wander.py:
  * Cylinders by exact symbolic composition of the affine branches of T (F1): for each
    residue r in [1, 3^j], x = 3^j h + r and each step maps A h + B with A = 0 mod 3,
    B = rho mod 3 to (v/3)(A h + B - rho) + s.  This is valid for every h >= 0 (no sampling).
  * For a cylinder (3^j, r) -> (2^e, c) decide exactly whether some h >= 0 has both
    3^j h + r and 2^e h + c in D4: BFS over (carry1, carry2, z1, z2), reading the bits of h
    least significant first, where z is the LSB reader state of D4 (zeros since the last 1,
    capped at 3).  A node is accepting when flushing the remaining carries keeps both
    readers alive.  The graph is finite (carries bounded by max(initial, multiplier)), so
    the BFS is complete.  Every hit is confirmed by direct iteration of T.
  * The LSB reader is compared with a regex and with the README's MSB DFA on [1, 2^16).
  * Brute force over D4 elements below 2^22: first collision times are 12, 41, 65.
Exits 0 only if everything holds.  Usage: python check_d4_wander.py  (about a minute).
"""
import re
import sys
from collections import deque

BR = [(3, 0, 2, 0), (3, 1, 4, 1), (3, 2, 4, 3)]   # x = 3q + r -> v q + s


def T(n):
    q, r = divmod(n, 3)
    return 2 * q if r == 0 else (4 * q + 1 if r == 1 else 4 * q + 3)


def z_step(z, bit):
    """LSB reader of D4; returns -1 for dead."""
    if z < 0:
        return -1
    if bit == 0:
        return min(z + 1, 3)
    return 0 if z >= 3 else -1


def flush_ok(z, k):
    while k and z >= 0:
        z = z_step(z, k & 1)
        k >>= 1
    return z >= 0


def in_d4(n):
    return n >= 1 and flush_ok(0, n)


def cylinders(j):
    M = 3 ** j
    for r in range(1, M + 1):
        A, B = M, r
        for _ in range(j):
            assert A % 3 == 0
            rho = B % 3
            _, _, v, s = BR[rho]
            A, B = (v * A) // 3, (v * (B - rho)) // 3 + s
        assert A & (A - 1) == 0
        yield M, r, A, B


def both_in(u, r, v, c):
    start = (r, c, 0, 0)
    seen = {start}
    dq = deque([(start, 0, 0)])        # node, h so far, number of digits
    while dq:
        (k1, k2, z1, z2), h, d = dq.popleft()
        if flush_ok(z1, k1) and flush_ok(z2, k2):
            return h
        for e in (0, 1):
            t1, t2 = u * e + k1, v * e + k2
            n1, n2 = z_step(z1, t1 & 1), z_step(z2, t2 & 1)
            if n1 < 0 or n2 < 0:
                continue
            nxt = (t1 >> 1, t2 >> 1, n1, n2)
            if nxt not in seen:
                seen.add(nxt)
                dq.append((nxt, h + (e << d), d + 1))
    return None


fails = 0


def ok(cond, msg):
    global fails
    if not cond:
        fails += 1
        print("FAIL", msg)


# reader against regex and against the README's MSB DFA
D4_MSB = [[0, 1], [2, 3], [4, 3], [3, 3], [0, 3]]
pat = re.compile(r"(1000+)+")


def msb_mem(n):
    st = 0
    for ch in bin(n)[2:]:
        st = D4_MSB[st][int(ch)]
    return st == 0


ok(all(in_d4(n) == bool(pat.fullmatch(bin(n)[2:])) == msb_mem(n) for n in range(1, 1 << 16)),
   "D4 reader vs regex vs README DFA")
ok(in_d4(8) and in_d4(32) and not in_d4(12), "sample members")

# cylinder formula spot check by iteration
for j in (1, 5, 9):
    for (u, r, v, c) in list(cylinders(j))[:200]:
        for h in (0, 1, 7, 10 ** 12 + 3):
            x = u * h + r
            for _ in range(j):
                x = T(x)
            ok(x == v * h + c, "cylinder formula")

hits = {}
for j in range(1, 13):
    hits[j] = []
    for (u, r, v, c) in cylinders(j):
        h = both_in(u, r, v, c)
        if h is not None:
            x = u * h + r
            y = x
            for _ in range(j):
                y = T(y)
            ok(in_d4(x) and in_d4(y) and y == v * h + c, "hit confirmed")
            hits[j].append((x, y))
    print(f"j = {j:2d}: cylinders {3 ** j:7d}, cylinders meeting D4 on both ends: {len(hits[j])}",
          flush=True)
for j in range(1, 12):
    ok(hits[j] == [], f"D4 not wandering at j = {j}")
ok(len(hits[12]) == 12, f"expected 12 cylinders at j = 12, got {len(hits[12])}")
ok(any(y == 8 for (_, y) in hits[12]), "a j = 12 hit ends at 8")
x = 32
for _ in range(12):
    x = T(x)
ok(x == 8, "T^12(32) = 8")

# brute force: first collision times among D4 elements below 2^22
elems = []


def gen(pos, val):
    # choose set bits from high to low; val built so far; next bit position must be <= pos
    if val:
        elems.append(val)
    for p in range(3, pos + 1):
        gen(p - 4, val | (1 << p))


gen(21, 0)
E = set(elems)
ok(len(E) == len(elems) and E == set(n for n in range(1, 1 << 22) if in_d4(n)),
   "enumeration of D4 below 2^22")
times = set()
for n in E:
    y = n
    for j in range(1, 70):
        y = T(y)
        if y in E:
            times.add(j)
first = sorted(times)[:3]
print("brute-force collision times (<= 69) within D4 below 2^22:", sorted(times))
ok(first == [12, 41, 65], f"first collision times {first}")

print("FAILURES:", fails)
sys.exit(1 if fails else 0)
