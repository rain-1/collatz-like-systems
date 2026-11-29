# Round 9: averages over the sibling family T_D of the 1932 map

T(3q) = 2q, T(3q+1) = 4q+1, T(3q+2) = 4q+3; T_D(n) = D T(n/D) for D prime to 6. Each word w gives
one periodic rational r_w = C_w/(3^L - 2^{E(w)}) with reduced denominator d_w. So counting cycles over the family
means counting words by d_w. Proofs are in `THEORY.md`. `python3 check.py` exits 0 only if checks K1-K7 pass.
K6 shows that the checks detect damaged input. Not refereed.

**Read this first.** Everything here is about the *family*. **None of it says anything about D = 1 (the 1932 map)
or about the orbit of 8.** THEORY.md §5 goes further: every "almost all D" statement that covers
*all* cycles of T_D is at least as hard as the matching statement for D = 1.

## Results

| # | statement | status | check |
|---|---|---|---|
| 1 | Exact count: sum_{D<=X} P_L(D) = sum_w phi6(X/d_w); cycles of T_D = union over d \| D of (D/d) x (new cycles of T_d) | PROVED | K1, K2a-b, K3 |
| 2 | Average over D <= X of the number of cycles of exact length L = Z_L + O(3^L/(LX)), with explicit constant 2/3; Z_L = sum_d new_L(d)/d | PROVED | K2c |
| 3 | 2^{-kappa L} L^{-O(1)} <= Z_L <= 2^{(2.13+o(1)) L/ln L}, kappa = 0.020930. Explicit forms: Z_L >= Z^-_L (gcd-free) and Z_L <= \|Div(3^L-2^E)\|(7/4 + M_L/2); the upper bound also holds uniformly in X | PROVED (asymptotics quote Matveev and Nicolas-Robin) | asym.py |
| 3' | The gap in 3 cannot be closed by family arguments: Z_L >= #(integer cycles of T of length L), and sum Z_L < infinity would imply that T has finitely many cycles | PROVED | — |
| 4 | delta_L = density of D with a cycle of length L exists, and max 1/d <= delta_L <= sum_{d in D_L} 1/d <= Z_L; delta_L = 1 iff T has an integer L-cycle. Values for L <= 22 are in Table 3 | PROVED | K4, tables.py |
| 4.1 | **At least 61.38% of D** have a cycle of length in [23, 200]; at least 37.9% one in [50, 200], 5.7% in [100, 200], 2.1% in [150, 200]. So "almost all D have no cycle of length in [23, 200]" is false | PROVED | tables.py (Table 5) |
| 5 | A cycle of length L with denominator d has d \| 3^L - 2^E. T_D has no *new* cycle of length < lambda(D) (> log_4 D) | PROVED | K5, lam_stats.py |
| 6 | For almost all D (all but X^{0.961c+o(1)}), T_D has no new cycle of length <= c ln D ln ln D, for any c < 1.0407. Round 8's F2 reached c' log_3 D | PROVED (Wigert's divisor bound) | lam_stats.py |
| 7 | For almost all primes p (exceptions O(X/ln^4 X)), every cycle of T_p of length <= p^{1/3}/ln p is p x (an integer cycle of T). Up to length 15600 that means p x {0, +-1, +-(2 3), +-(4..6), +-44-cycle}. No prime p <= 10^6 is exceptional | PROVED | lam_stats.py |
| 8 | Round 8's deficit (1881 found against 2657 predicted): 729.8 of the 776 missing cycles is the d = 1 term, i.e. the model's 2.19 expected integer cycles of T, charged to all 333 D. Another 198 comes from T_11 and T_23 through their multiples. New cycles alone: 1099 against 1042 | EVIDENCE (exact bookkeeping) | tables.py (Table 4) |
| 9 | Round 8's ratios 0.85-4.1 for L <= 22: power words (11-77% of S_L) plus discrete integer cycles. The d > 1000 part matches the uniform model for each L (e.g. 0.1239 against 0.1240 at L = 13) | EVIDENCE | tables.py (Tables 1-2) |
| 10 | Round 8's under-represented D (11, 23 factors): 7 of 8 are multiples of 11 or 23 and inherit one ordinary fluctuation of T_11 or T_23 | EVIDENCE | tables.py |
| 11 | lambda(D) is typically of order sqrt(D): median 0.82 sqrt(D) for all D, 1.13 sqrt(p) for primes (heuristic 1.18) | EVIDENCE | lam_stats.py |
| — | Upper bound < 1 for the density of D with a cycle of length >= L0, for any L0 > 12; equidistribution of C_w modulo large divisors; exponents 1/2 in Theorems 6-7 | OPEN | — |

## Honest limits

* Target (1): the exact formula and the X-asymptotics are complete. The L-asymptotics are only two-sided
  (2^{-kappa L} against 2^{O(L/log L)}). The missing piece is exactly the small-denominator part, and its d = 1
  term is the cycle problem for T.
* Target (2), in the form "for almost all D, no cycle of period in a range": it is **false** for [23, 200]
  (Proposition 4.1). For [L0, infinity) it is **at least as hard as the D = 1 problem** (Section 5). What is
  proved instead concerns new cycles (Theorems 5-6) and the prime family (Theorem 7).
* "Finitely many cycles for almost all D": any proof would imply that T has finitely many cycles. Not reachable.
* Target (3): the explanations are exact bookkeeping identities applied to the round-8 data. They are EVIDENCE
  about the model, not theorems.
* Quoted without rechecking here: Matveev's bound (statement checked in round 8), Wigert's divisor bound, and
  the Nicolas-Robin constant 1.5379 (from memory).

## Files

* `THEORY.md`: statements and proofs.
* `check.py`: all exact checks (about 2 s). `common.py`: shared helpers, including the rigorous
  multiples-density routine.
* `tables.py` writes `out/tables.txt` (Tables 1-6). `asym.py` writes `out/asym.txt` (full run about 2.5 min;
  `--quick` mode is used by the check).
* `lam.c` writes `out/lam_D1e6_L5000.txt` (`./lam 1000000 5000`, 8 s). `lam_stats.py` writes `out/lam_stats.txt`.
* `scratch/explore_first_look.py`: first exploration, superseded by Table 4.
* Inputs (read only): `round8/sixadic/out/words_L22_D1000.txt` and `round8/sixadic/out/cyclesD_L200_D1000.txt`.
