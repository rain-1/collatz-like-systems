# Referee report: round9/sibling_average

Referee: independent check, 29 Nov 2026. I did not edit any of the author's files. My script is
`referee_check.py`. It does not import `common.py`. The map, the word enumeration, the Moebius
function, the factorisation (Pollard rho) and the density of multiples are all written again from
scratch, and the density uses a different, exact method. It exits 1 on any mismatch. It did fail
during development: three comparators were too strict and one routine was a lower bound only. Its
R9 block shows that it rejects damaged input. Run it with
`ulimit -v 4000000; nice python3 referee_check.py` (a few seconds of wall time, under 1.5 GB). The final
run gives **0 failures, exit 0**. The author's `check.py` also exits 0 when I re-run it.

## Scope check (D = 1, orbit of 8)

Nothing in THEORY.md or README.md claims anything new about D = 1 or about the orbit of 8. The
places where D = 1 appears are:

* the quoted round-8 values I_L (Thm 3(a), Thm 7(c));
* implications of the form "family statement ⇒ statement about T" (§2 "Why the two sides cannot meet", §5);
* the d = 1 column of the EVIDENCE tables.

None of these asserts a new fact about T itself. 8 appears only in the disclaimer. **CONFIRMED.**

## Verdicts

| # | claim | verdict |
|---|---|---|
| 1 | Thm 1 (exact counting, inheritance) | CONFIRMED |
| 2 | Thm 2 (averages in X, constant 2/3) | CONFIRMED |
| 3 | Thm 3(a)(b) (Z^- ≤ Z ≤ U_L; uniform-in-X form) | CONFIRMED_WITH_FIX (README wording) |
| 3c | Thm 3(c) (explicit bounds on Z^-_L, L ≥ 10) | CONFIRMED |
| 3d | Thm 3(d) (asymptotics) | CONFIRMED (conditional on quoted Matveev / Nicolas–Robin); constant improvable |
| 3' | "gap cannot be closed" (§2, README 3') | CONFIRMED_WITH_FIX ("integer cycles") |
| 4 | Thm 4 and Table 3 | CONFIRMED |
| 4.1 | Prop 4.1 / Table 5 | CONFIRMED (bounds valid but conservative; exact values below) |
| 5 | Thm 5 | CONFIRMED |
| 6 | Thm 6 (+ Nicolas–Robin variant, data 473) | CONFIRMED (modulo Wigert, a classical theorem) |
| 7 | Thm 7 (primes) | CONFIRMED_WITH_FIX (two wording points) |
| 7.1 | Cor 7.1 | CONFIRMED |
| §5 | exact obstruction (a)-(d) | CONFIRMED |
| 8-11 | EVIDENCE items (Tables 1, 2, 4, 6; lambda statistics) | CONFIRMED as evidence (numbers reproduced); one small bias in item 11 |

## Line-by-line notes on the PROVED items

**Facts used (§0).**

* *T preserves reduced denominators.* For x = n/D, T(x) = (2^a n + sD)/(3D), and
  gcd((2^a n + sD)/3, D) = gcd(n, D) = 1, so the denominator stays D.
* *r_w follows w.* I re-proved this directly. The set of x in Z_3 that follow w for L steps is one
  residue class U mod 3^L. On U the map T^L = f_w has slope 2^E/3^L. So f_w^{-1} maps Z_3 into U and
  contracts by the factor 3^{-L}. Its fixed point C_w/N_w therefore lies in U.
* *Distinct words give distinct points.* The itinerary determines the word.
* *Primitive words and exact period.* If w = u^k, then r_w = r_u, because f_w = f_u^k has a unique
  fixed point. So primitive words correspond exactly to points of exact period L.
* *Numerical checks.* R1a checks with exact Fractions that r_w follows w (all words with L ≤ 8,
  400 random words for each L ≤ 15). R2a-c find the periodic points of T_D without using words, by
  iterating T_D on every integer |n| < D·4^L, for D ≤ 61 and L ≤ 7. They agree with
  #{w : d_w | D} and with the cycle and new-cycle counts.

**Thm 1.**

* (a) and (b) are correct as written. In (b), #{D ≤ X, D prime to 6, d | D} = phi6(X/d).
* (c) is correct. R2d checks it by direct iteration, every cycle being (D/d) times a new cycle of T_d.
* I re-iterated all 4654 census lines myself (R8a): length, R, g and sign type.

**Thm 2.**

* The extremes of phi6(Y) − Y/3 are +2/3 (at Y = 1, 7, ...) and −2/3 (approached as Y → 5⁻). On
  [0, 1) the difference lies in (−1/3, 0]. So the proof is correct.
* The bound is **sharp**: L = 1, X = 1 gives an error of exactly (2/3)·Cyc_1 (my R3c worst ratio is
  0.667). The author's K2c found only 0.43 because it used X ≥ 70.
* Passing to the average uses Z_L ≤ Cyc_L and phi6(X) = X/3 + O(1). The O(3^L/(LX)) is then
  correct.
* S_L = Σ_{m|L} m Z_m is correct.

**Thm 3(a)(b).** I re-derived the product identity Π_rises (1 + s d/(4n)) = 3^L/2^{L+R}. It gives:

* |ln λ| ≤ R d/(4m − d) when 4m > d. If 4m ≤ d, the bound on m holds trivially.
* R ≥ 1, since R = 0 gives a strictly decreasing orbit. So m ≤ (d/4)(1 + M_L).
* A positive n goes to a value ≤ 0 only through digit 1 with n < d/4 (d is odd). So each mixed
  cycle contains such an n.
* Adding 1 for the zero cycle gives new_L(d) ≤ (d/2)(1 + M_L) + d/4 + 1.

R4b checks this bound for every d with L ≤ 12, and R2e checks both proof steps on actual cycles.
The uniform-in-X bound 5 U_L is correct: phi6(Y) ≤ Y for Y ≥ 1, and phi6(X) ≥ X/5 for X ≥ 5.

*Fix (README row 3):* "the upper bound also holds uniformly in X" should say "with the factor 5:
the average over D ≤ X is at most 5 U_L for X ≥ 5", as THEORY.md does.

**Thm 3(c).** I checked all three cases:

* 2^E ≥ 2·3^L: |N| ≥ 2^{E−1} and f < f*, so the ratio is ≤ 2·2^{L(H(f)−1)}.
* 2^E ≤ 3^L/2: H − id decreases for f > 1/3.
* Two remaining E: |f − f*| < 1/L. On [f* − 0.1, f* + 0.1], max|H' − 1| = 1.087 ≤ 1.1 at L = 10.
  Also 2^{1.1} < 2.15.

The identity H(f*) + 1 − f* = log2 3 − κ is correct, as is the lower bound through E_0 (with
2^{2.1} = 4.29 < 4.3). There are at most (3/2)3^{L/2} non-primitive words. κ = 0.0209300 (R5a);
the docstring of `asym.py` says 0.020935, which is a harmless typo. R5b checks both sides
numerically for 10 ≤ L ≤ 400.

**Thm 3(d).**

* *Lower side.* The lower side is correct given Matveev in the form quoted in
  round8/cycle_equation/README.md, log|2^E 3^{-L} − 1| > −C(1 + log 2L), which gives
  ρ_L ≤ exp(C(1 + log 2L)). Because C = 5.87e8, the subtracted term is negligible only for
  astronomically large L. This is asymptotically fine.
* *Upper side.* The upper side is correct. The Nicolas–Robin bound
  d(n) ≤ n^{1.5379 log 2 / log log n} for n ≥ 3 agrees with my own recollection of the 1983 result.
  1.5379·ln 4 = 2.132.
* *Remark (not an error).* Wigert's theorem, which the author already uses for Thm 6, gives the
  sharper exponent (ln 4 + o(1)) L/ln L ≈ 1.386 L/ln L in place of 2.13.

**§2 "cannot meet" / README 3'.** The logic is correct.

*Fix:* "T has finitely many cycles" must read "T has finitely many **integer** cycles". T has
infinitely many cycles on Q_(6): Cyc_L of each length.

**Thm 4.**

* (a) D_L ⊂ Div_L, so it is finite. Σ_{D_L} 1/d ≤ Z_L because new_L(d) ≥ 1.
* (b) The union-bound argument is correct; the statement is vacuous if Σ 1/d diverges.
* (c) is correct. If 1 ∉ D_L, the D prime to all primes of D_L form a set of positive density
  that avoids B_L.
* Table 3 is reproduced from my own enumeration for L ≤ 15 (R6c), so the values δ_13 ∈ [0.0012, 0.125]
  are reproduced too. The printed bounds are one-sided rigorous: the printed lower bound is ≤ exact
  and the printed upper bound is ≥ mine.
* For L ≤ 12 I computed the exact δ_L from the *full* set D_L. Each value lies inside the printed
  interval, for example δ_7 = 0.064498, δ_9 = 0.002987, δ_11 = 0.208393.
* δ_21 depends on the round-8 HIST data for L = 21. I did not enumerate that far, but the same data
  agree with my enumeration for every L ≤ 15.

**Prop 4.1.**

* The argument needs only that the census cycles *exist*, not that the census is complete. I
  re-verified every line by iteration.
* The reduced denominators match: 170 / 150 / 105 / 59 / 30 / 10, with the same smallest elements.
* I recomputed the density of the multiples *exactly* by a recursion on prime valuations with CRT
  splitting into components. This is checked against full-period counts and against a sieve that
  converges to the exact value: 0.6341 at 3e6, 0.6322 at 3e7, 0.63149 at 2e8, against the exact
  0.63159. The exact densities are:

| L0 | stated lower bound | exact density of multiples of the witnesses |
|---|---|---|
| 23 | 0.6138 | **0.63159** |
| 30 | 0.5885 | 0.60169 |
| 50 | 0.3786 | 0.39129 |
| 75 | 0.2678 | 0.26809 |
| 100 | 0.0567 | 0.05673 |
| 150 | 0.0213 | 0.02134 |

  Every stated bound is valid. They are conservative because `density_of_multiples` applies
  inclusion-exclusion only to the first 60 minimal elements. *Suggestion:* quote the exact values
  ("at least 63.15%").

**Thm 5.** Correct:

* d_w | N_w with E = L + R.
* |N_E| < 4^L, so λ(d) > log_4 d.
* (b) is immediate. All divisors of N_E are prime to 6.

R7b recomputes {D ≤ 10^6 : λ(D) ≤ 25} from the divisors of the N_E, using my own factorisation, and
it equals `lam.c`'s output in both directions (1488 values). Brute force on 300 random D agrees with
the file (R7c).

**Thm 6.** The chain is correct:

* count ≤ Δ(L1) ≤ (L1 + 1)² max τ;
* ln n / ln ln n ≤ L1 ln 4 / ln(L1 ln 4);
* L1 / ln(L1 ln 4) = (c + o(1)) ln X;
* so the exponent is (1 + ε)·ln 2·ln 4·c = 2 ln²2·c = 0.961c.

The reduction "D ≤ X with threshold c ln D ln ln D ⊂ threshold c ln X ln ln X" is fine. The
Nicolas–Robin variant 1.5379 × 0.9609 = 1.4777, which gives c < 0.6767, is correct. The data count
473 is reproduced, as are the counts 26 and 0 (R7d).

**Thm 7.**

* (a) is correct.
* (b) is correct: Σ_{L ≤ L1} L(L+1) = L1(L1+1)(L1+2)/3, and |N_E| < 4^L.
* (c) is correct. R7e reproduces "no exceptional prime up to 10^6", and R7f checks the (b) bound
  numerically.

*Fixes:*

1. g(p) = p^{1/3}/ln p is not nondecreasing for p < e³ ≈ 20. This is harmless, since finitely many
   p are involved, but the example should say "nondecreasing for p ≥ 20" or use max(g, ·).
2. "the cycles of T_p of length ≤ min(15600, p^{1/3}/ln p) are exactly p·{0, ±1, ±(2 3),
   ±(4..6), ±44-cycle}" should read "are exactly those of p·{...} whose length is within the bound".
   The 44-cycle (length 12) enters only for p ≳ 6.5·10^6, and (4 5 7 9 6) only for p ≳ 2.3·10^5.

**Cor 7.1 and §5.** Correct as stated: union bound over at most ln Q / ln Y primes q > Y, each of
density 1/q. §5(d) is correct: the D divisible by |N_E| contribute exactly Σ_E |W'_E|/(L|N_E|) = Z^-_L.

## EVIDENCE items (8-11)

These numbers are reproduced:

* Table 1 split for L ≤ 15, and the model value at L = 13 for d > 1000 (0.12399 against 0.1239);
* Table 2;
* totals 1881 actual and 1099 new cycles;
* h(1) = 2.1915, so −729.8;
* 163 of the d have no new cycle;
* 7 of 8 of the under-represented D are multiples of 11 or 23;
* 106 / 48 primes.

They are correctly labelled EVIDENCE.

*Minor:* the λ(D)/√D quartiles in `lam_stats.py` leave out the 1586 D with λ > 5000. All of these
lie above the median, so the quoted median 0.82 is very slightly too low (about 0.25% in rank).
This is negligible, but it should be stated.

## Overall

Every PROVED item is correct. Four wording fixes are needed:

* README row 3: the factor 5;
* §2 and README 3': "integer cycles";
* Thm 7(c): monotonicity of g, and the length restriction on the list of cycles.

Prop 4.1 is valid and can be strengthened to 63.16%. No claim about D = 1 or the orbit of 8 is made.
