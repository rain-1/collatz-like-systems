"""Exact check of the state bounds in Lemma N(b) (REFEREE1 repair 2).

For any F within [1, N] the set L = F u (N, oo) is recognised by
  * an MSB DFA (any base b) with at most N + 2 states,
  * an LSB DFA (any base b) with at most b N / (b - 1) + 2 states,
  * a mixed-form automaton (start state chosen by n mod M, then MSB on floor(n / M))
    with at most N + 2M states.
This script builds exactly the automata described in the proof (README section 4) and
compares membership with the definition of L on [1, 4N] exhaustively and on random
integers below 10^30, for several N, bases and moduli, with F = the forward orbit of 8
sampled to 10^5 steps (intersected with [1, N]) and with random F.  It also checks the
padding conventions of exact.Auto (by constructing Auto objects).  Exits 0 iff all pass.
"""
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from exact import Auto  # noqa: E402


def T(n):
    q, r = divmod(n, 3)
    return 2 * q if r == 0 else (4 * q + 1 if r == 1 else 4 * q + 3)


def msb_dfa(F, N, b):
    """States: values 0..N (state v = word of value v), BIG = N + 1, DEAD unused."""
    BIG = N + 1
    delta = []
    for v in range(N + 1):
        delta.append([(v * b + d) if v * b + d <= N else BIG for d in range(b)])
    delta.append([BIG] * b)
    acc = [v for v in range(1, N + 1) if v in F] + [BIG]
    return Auto(b, delta, acc, "msb")


def lsb_dfa(F, N, b):
    idx, states = {}, []
    L = 0
    while b ** L <= N:
        for v in range(b ** L):
            idx[(v, L)] = len(states)
            states.append((v, L))
        L += 1
    P, Q = len(states), len(states) + 1
    delta = []
    for (v, l) in states:
        row = []
        for d in range(b):
            w = v + d * b ** l
            if (w, l + 1) in idx:
                row.append(idx[(w, l + 1)])
            else:
                row.append(P if (w > N or w in F) else Q)
        delta.append(row)
    delta.append([P] * b)
    delta.append([Q] + [P] * (b - 1))
    acc = [idx[(v, l)] for (v, l) in states if v in F] + [P]
    # state (0, 0) is the start; v = 0 states are never accepting (0 is irrelevant)
    return Auto(b, delta, acc, "lsb")


def mixed_auto(F, N, b, M):
    delta, acc, start = [], [], []
    for c in range(M):
        Nc = (N - c) // M if N >= c else -1      # Mw + c <= N  iff  w <= Nc
        Fc = {(n - c) // M for n in F if n % M == c}
        base = len(delta)
        BIG = base + Nc + 1
        for v in range(Nc + 1):
            delta.append([base + v * b + d if v * b + d <= Nc else BIG for d in range(b)])
            if v in Fc and v * M + c >= 1:
                acc.append(base + v)
        delta.append([BIG] * b)
        acc.append(BIG)
        start.append(base if Nc >= 0 else BIG)
    return Auto(b, delta, acc, "msb", M, start)


fails = 0


def ok(cond, msg):
    global fails
    if not cond:
        fails += 1
        print("FAIL", msg)


orbit, x = set(), 8
for _ in range(10 ** 5):
    x = T(x)
    orbit.add(x)
ok(8 not in orbit and 11 in orbit, "orbit sample")
rng = random.Random(7)
for N in (11, 50, 129, 300, 513):
    for F in ({n for n in orbit if n <= N}, {n for n in range(1, N + 1) if rng.random() < 0.3}):
        mem = lambda n: n > N or n in F
        tests = list(range(1, 4 * N + 1)) + [rng.randrange(1, 10 ** 30) for _ in range(300)]
        for b in (2, 3, 4, 5, 6, 12):
            A = msb_dfa(F, N, b)
            ok(A.k <= N + 2 and all(A.mem(n) == mem(n) for n in tests), f"msb N={N} b={b}")
            A = lsb_dfa(F, N, b)
            ok(A.k <= b * N / (b - 1) + 2 and all(A.mem(n) == mem(n) for n in tests), f"lsb N={N} b={b}")
            for M in (6, 36):
                A = mixed_auto(F, N, b, M)
                ok(A.k <= N + 2 * M and all(A.mem(n) == mem(n) for n in tests), f"mix N={N} b={b} M={M}")
# the test can fail: a wrong bound is detected
ok(lsb_dfa(set(), 100, 2).k > 100 + 2, "LSB construction exceeds N+2 for b = 2 (so the LSB bound differs)")
print("FAILURES:", fails)
sys.exit(1 if fails else 0)
