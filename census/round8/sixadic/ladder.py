"""Rigorous two-sided bounds for the Haar measure of the wandering set W = W_3 x W_2.

  W_3 = {x3 in Z_3 : 2^{E_n} > 3^n for all n >= 1}     (forward digits uniform, a=1 w.p. 1/3, a=2 w.p. 2/3)
  W_2 = {x2 in Z_2 : 3^n > 2^{E'_n} for all n >= 1}    (backward digits: a=1 w.p. 1/2, a=2 w.p. 1/2)
  mu(W) = p_plus * p_minus,  p_plus = mu_3(W_3),  p_minus = mu_2(W_2).

Upper bounds: exact DP (integers) over the first N steps, U_N = P(condition for n <= N) >= p.
Lower bounds: p >= U_N - sum_states P_N(state) * exp(-theta * s_state), where theta > 0 satisfies
E[exp(-theta X)] <= 1 for the step X (then exp(-theta S_n) is a supermartingale and, since the walk
hits (-inf, 0] only at a point where exp(-theta S) >= 1, P(ever hit | S_N = s) <= exp(-theta s)).
theta = 1 works exactly (the step mgf at 1 is the total mass of the Radon-Nikodym density), so the
bounds are exact rationals.

Also a Monte Carlo check of the conjugacy/measure claims: random residues x3 mod 3^K and x2 mod 2^K,
iterate T on the 3-adic coordinate and T^{-1} on the 2-adic one (truncated), and test W at horizon H.
Exit 0 iff the rigorous interval is consistent with the Monte Carlo estimate (it can fail).
"""
import sys, random
from fractions import Fraction


def dp(N, probs, forward):
    """probs: dict a -> Fraction. forward: condition 2^E > 3^n; else 3^n > 2^E.
    Returns (U_N as Fraction, list of (prob, E, n) surviving states at time N)."""
    states = {0: Fraction(1)}
    p3 = 1
    for n in range(1, N + 1):
        p3 *= 3
        new = {}
        for E, w in states.items():
            for a, pa in probs.items():
                E2 = E + a
                ok = (1 << E2) > p3 if forward else p3 > (1 << E2)
                if ok:
                    new[E2] = new.get(E2, 0) + w * pa
        states = new
    U = sum(states.values(), Fraction(0))
    return U, [(w, E, N) for E, w in states.items()]


def lower(U, states, forward):
    """theta = 1 is admissible exactly: E[exp(-X)] = E_q[3/2^a] = 1 (forward) and
    E[exp(-Y)] = E_p[2^a/3] = 1 (backward); exp(-S_N) is then the rational 3^N/2^E, resp. 2^E/3^N."""
    tail = Fraction(0)
    for w, E, n in states:
        tail += w * (Fraction(3 ** n, 2 ** E) if forward else Fraction(2 ** E, 3 ** n))
    return U - tail


def main():
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 600
    fwd = {1: Fraction(1, 3), 2: Fraction(2, 3)}
    bwd = {1: Fraction(1, 2), 2: Fraction(1, 2)}
    res = {}
    for name, probs, forward in (("p_plus", fwd, True), ("p_minus", bwd, False)):
        U, st = dp(N, probs, forward)
        lo = lower(U, st, forward)
        res[name] = (lo, U)
        print(f"{name}: {float(lo):.12f} <= {name} <= {float(U):.12f}  (N={N}, exact rationals)")
    lo = res["p_plus"][0] * res["p_minus"][0]
    hi = res["p_plus"][1] * res["p_minus"][1]
    print(f"mu(W) in [{float(lo):.12f}, {float(hi):.12f}]")
    # Monte Carlo through the actual 6-adic map (independent of the DP)
    random.seed(1)
    K, H, M = 400, 150, 100000
    m3, m2 = 3 ** K, 2 ** K
    hits = 0; zsum = 0.0; zsq = 0.0
    from math import log, exp
    for _ in range(M):
        x3 = random.randrange(m3); x2 = random.randrange(m2)
        ok = True
        # forward on Z_3 (exact mod 3^K for H < K steps since each step loses one 3-adic digit)
        y, mod, E = x3, m3, 0; Z = 1.0
        for n in range(1, H + 1):
            r = y % 3
            q = (y - r) // 3
            mod //= 3
            if r == 0: y = (2 * q) % mod; E += 1
            elif r == 1: y = (4 * q + 1) % mod; E += 2
            else: y = (4 * q + 3) % mod; E += 2
            if not (E * log(2) - n * log(3) > 0): ok = False; break
            Z += exp(-(E * log(2) - n * log(3)))
        if ok:
            y, mod, E = x2, m2, 0
            for n in range(1, H + 1):
                if y % 2 == 0: y = (3 * (y // 2)) % (mod // 2); mod //= 2; E += 1
                elif y % 4 == 1: y = (3 * ((y - 1) // 4) + 1) % (mod // 4); mod //= 4; E += 2
                else: y = (3 * ((y - 3) // 4) + 2) % (mod // 4); mod //= 4; E += 2
                if not (n * log(3) - E * log(2) > 0): ok = False; break
                Z += exp(-(n * log(3) - E * log(2)))
        hits += ok
        if ok: zsum += Z; zsq += Z * Z
    est = hits / M
    sd = (est * (1 - est) / M) ** 0.5
    print(f"Monte Carlo through T on Z_3 x Z_2 (horizon {H}, {M} samples): {est:.4f} +- {sd:.4f}")
    # identity: integral over W of Z = sum_j exp(-S_j) equals sum_j mu(T^j W) = 1 (Hopf / RN formula)
    zm = zsum / M; zsd = ((zsq / M - zm * zm) / M) ** 0.5
    print(f"Monte Carlo of int_W Z dmu (should be 1): {zm:.4f} +- {zsd:.4f}")
    # horizon-H estimate is >= mu(W) and close to it; require consistency within 5 sd
    ok = (float(lo) - 5 * sd <= est <= float(hi) + 5 * sd + 0.003) and abs(zm - 1) <= 5 * zsd + 0.01
    print("CONSISTENT" if ok else "INCONSISTENT")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
