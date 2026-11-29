"""Independent brute-force cross-check of enum_cycles (no run normal form, no pruning tables).

For the map T_D(y) = D*T(y/D) (D prime to 6, D = 1 is the 1932 permutation) it lists every cycle
whose minimum n satisfies D < n <= N and which has at most R runs, by iterating T_D step by step
from each n until the orbit goes below n, returns to n, or completes more than R runs.
A run boundary is a step where the 3-adic centre (0, D, -D) changes.

usage: brute_check.py D N R      prints the cycles as "CYCLE min=.. runs=.. period=.."
"""
import sys


def TD(y, D):
    # y/D mod 3 = y * D^{-1} mod 3; D^{-1} = D mod 3
    r = (y * D) % 3
    if r == 0:
        return 2 * y // 3
    if r == 1:
        return (4 * y - D) // 3
    return (4 * y + D) // 3


def centre(y, D):
    r = (y * D) % 3
    return 0 if r == 0 else (D if r == 1 else -D)


def search(D, N, R):
    out = []
    for n in range(D + 1, N + 1):
        x, steps, runs = n, 0, 0
        c = centre(n, D)
        while True:
            x = TD(x, D)
            steps += 1
            cx = centre(x, D)
            if cx != c:
                runs += 1
                c = cx
            if x < n:
                break
            if x == n:
                # n is a cycle minimum; runs counted at boundaries = number of runs of the cycle
                if runs <= R:
                    out.append((n, runs, steps))
                break
            if runs > R:
                break
    return out


if __name__ == "__main__":
    D, N, R = map(int, sys.argv[1:4])
    for n, r, L in search(D, N, R):
        print("CYCLE min=%d runs=%d period=%d" % (n, r, L))
