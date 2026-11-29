# Round 8, lens "six-adic system and ergodic theory" (29 Nov 2026)

**Outcome: new theorems about the six-adic extension and about the family, no decision on 8.**
The orbit of 8 under Collatz's 1932 permutation is still OPEN. Refereed once (`REFEREE1.md`: one
false clause, several inaccurate statements); every item has been repaired, see "Revision after
REFEREE1" at the end. Full statements and proofs are in `theory.md`. `python3 check.py` runs every
check in about ten seconds, with four mutation tests, and exits 0.

## Results

| # | Statement | Status | Where |
|---|---|---|---|
| 1 | T extends to a homeomorphism of Z_6 = Z_3 x Z_2, conjugate to the full 3-shift. The forward code depends on x_3 only and the backward code on x_2 only. Periodic points are exactly the 3^L rationals r_w. The only invariant clopen sets are empty and Z_6 | PROVED | theory.md §1; sixadic_check.py 1-3 |
| 2 | Haar measure goes to (past ~ (1/2,1/4,1/4)) x (future ~ uniform). The Radon-Nikodym derivative of T^n is 3^n/2^{E_n} = 1/(real slope) (product formula). The adelic map on R x Z_6 preserves Lebesgue x Haar | PROVED | §2 |
| 3 | T is totally dissipative. An explicit wandering set is W = W_3 x W_2 = {S_n > 0 for all n != 0}, the points where both one-sided multiplier cocycles start with a strict record. Its translates cover the set where S attains its minimum, which has full measure. tau = -argmin S satisfies tau(Tx) = tau(x)+1. Z = sum_n exp(-S_n) is finite mu-a.e. (not on all of Omega: Remark 3.1), satisfies Z(Tx) = lambda_1 Z(x), and int_W Z = 1 | PROVED (corrected, Rev. R1) | §3 |
| 4 | mu(W) = p_+ p_- = 0.236891833789 x 0.210136239317 = 0.049779559077, with exact rational upper and lower bounds that agree to 12 digits. theta = 1 is an exact Lundberg exponent, because the step generating function at 1 is the mass of the RN density | PROVED | §3(e); ladder.py |
| 5 | The domain of tau is meager but has full measure. W has empty interior. tau is unbounded above and below on every open set; no height is continuous on any open set; every measurable height defined on an invariant set of positive measure is essentially unbounded above and below on every open set (Thm 4(d), added in Rev. R1) | PROVED | §4 |
| 6 | Centre identity T^k x - x = (lambda_k - 1)(x - r_{w_k}). Window-shadow identity x - y_{B,F} = -(T^F x - T^{-B} x) 3^F 2^{E'_B}/N. No-super-shadow bound: abs(y-8)_inf abs(y-8)_2 abs(y-8)_3 >= 1/d | PROVED | §5; window_shadows.py, sixadic_check.py 4 |
| 7 | Integers: periodic implies not in dom(tau). Membership in dom(tau) implies an infinite orbit. Infinite orbit with sum 1/T^k(n) finite implies membership in Omega | PROVED | Prop. 5.4 |
| 8 | 8 is in W if and only if every periodic point made by periodising a one-sided initial window of 8's itinerary is < 8. 8 in W implies that 8 escapes | PROVED (equivalence). The condition is checked for all windows up to 1.5e6 (EVIDENCE) | Prop. 5.5 |
| 9 | Among 6-adic points that share 8's itinerary on [-1.5e6, 1.5e6), all but a Haar proportion 10^{-36000} lie in W. For 44 the proportion in W is 0 | PROVED (given the stored run) | Prop. 6.1 |
| 10 | **Orbit minima have upper density at most mu(W) = 0.04978.** So at most (0.0498+o(1))X distinct T-orbits meet [1,X]. The density bound holds for every T_D; the orbit count for T_D is (0.0498+o(1))X + D/2, the D/2 covering sign-changing orbits (Rev. R1) | PROVED | §8 |
| 11 | The density of orbit-segment minima (horizon 3000) up to 1e7 is 0.049765 (Haar value 0.049780). The real and cocycle minima coincide for every n <= 1e7 | EVIDENCE | minima.c |
| 12 | The integer periodic points of period <= 22 are exactly 0 and the four known cycles with their negatives. This uses all 4.7e10 words, with no height bound | PROVED (exhaustive) | words.c |
| 13 | T has no cycles of length <= 15600 other than (1), (2 3), (4 5 7 9 6) and the 12-cycle through 44, plus their mirrors (candidate minima up to 35,316,059). There are no mixed-sign cycles | PROVED (minimum bound + exhaustive test) | cyclesG.c; out/cyclesG_D1_L15600.txt |
| 14 | Complete lists of the cycles of T_D for every D <= 1000 prime to 6, of length <= 200, covering positive, negative and mixed-sign cycles: 3929 positive cycles and 725 mixed-sign cycles. For L <= 22 they agree with the word enumeration for every D | PROVED (two independent methods) | cyclesD.c, census_D.py |
| 15 | Family: T_D has more than D^{0.98} cycles for infinitely many D (F1). For c < 1, the number of D <= X having a cycle of exact denominator D and length <= c log_3 X is at most 1.5 X^c (F2). Exact formula for the average over D (F3) | PROVED | §7 |
| 16 | Counting heuristic (H) with the gcd(N,D) factor. It predicts 3.28 more cycles of T with 13 <= L <= 200 and none are found (Poisson probability 0.04). For T_D, D <= 1000, 23 <= L <= 200, it predicts 2657 cycles and 1881 are found. It matches the big cases (D = 467: 236 vs 238.9; T_5137 at L = 53: 2262 vs 2381.1, run now stored in out/cyclesD_L53_D5137.txt). It is over-dispersed (chi-square 572 on 333 values of D). Exact averages for L <= 22 differ from it by factors 0.85 to 4.1. So (H) has the right order of magnitude but is not exact | EVIDENCE | census_D.py, out/census_D.txt |
| 17 | Shadowing spectrum. The closest period-L point to 8 is at distance 3^{-L} times a factor between about 19 and 2000 (L <= 22; corrected in Rev. R1). The best joint approximation (min of |y-8|_inf|y-8|_2|y-8|_3) has defect 1 at L = 1, 3, 4, 5, 9, 10, 12, 14, 21, 22; defect-1 words also exist at other L (L = 2, and 12 words at L = 7); only 5 of these 10 records start with 8's itinerary (corrected in Rev. R1). Window shadows of 8 sit about 7 from 8, except at near-collisions of forward and backward orbits (L = 236, distance 0.039, and a period-665 family) | EVIDENCE | words.c, window_shadows.py |
| 18 | No return of 8 within 10^7 steps in either direction (ends at 815,066 and 847,921 bits). min S_n(8) over 1 <= abs(n) <= 10^7 is still attained at n = 3 and n = -1 | EVIDENCE | cocycle.c; out/cocycle_8_10000000.txt |

## What this says about 8, and where it stalls

* The six-adic system turns the question into whether the integer point 8 belongs to the
  full-measure, meager set where the cocycle attains its minimum (Theorem 3, Prop. 5.4/5.5). The
  data say yes at every finite horizon, and the cylinder of 8 is overwhelmingly made of such
  points (Prop. 6.1). But every finite horizon is a clopen condition, and every clopen set contains
  periodic rationals. Some of them (perm_1932_s8.md) match 8 on any finite window in the real metric
  as well. So no finite certificate exists in this language, and the ergodic theory cannot single out
  one point of a measure-zero countable set. **Stall: membership of 8 in D_tau (or in W) is a
  condition on the whole infinite itinerary. Membership of 8 in D_tau is equivalent to the open
  problem (8 escapes), up to the slow-growth gap in Prop. 5.4(c). Membership in W implies escape,
  but escape gives 8 in W only if in addition every one-sided shadow r_k of 8 is below 8 (Prop. 5.5:
  T^k(8) > 8 also allows lambda_k < 1 with r_k > 8).** [Rev. R1: the first version said "W" where
  only D_tau is right.]
* For which integers can membership be proved? **None**, for T or for any T_D: membership implies
  an infinite orbit, and no infinite orbit is known for any of these maps. Membership is
  disproved for every periodic integer, in particular for all periods <= 15600 by item 13.
* The one new unconditional statement about integer orbits is Theorem 8, an upper bound on the
  number of orbits. **Stall for the matching lower bound:** a lower bound would need control of
  returns below the start after arbitrarily long excursions. That is the same obstacle as for 8. It
  would imply infinitely many orbits, which we could not prove.
* Tests required by the standards. (i) The known cycles are outside W and get conditional
  probability 0 in Prop. 6.1, so nothing here "proves" that 4 or 44 escapes. (ii) The siblings T_D
  and the negative integers are covered by the same statements, using oddness. (iii) The rational
  shadows of 8 lie in every cylinder of 8 and outside W. They are exactly why no statement here
  reaches 8 itself.

## Honest limits

* **A mistake caught by the checks.** I first claimed that the forward-prefix shadows r_{w_k}
  converge to x 2-adically. That is false: the congruence is T^k(x) = r_{w_k} mod 2^{E_k}. Check 4
  of sixadic_check.py failed, and Prop. 5.1 was corrected.
* **Classification to 15600** finished (43 min). The next continued-fraction denominator, 15601, would need minima up to about 1.25e8 and was not attempted.
* **External results:** none are used beyond the strong law of large numbers and Ville's maximal
  inequality for a nonnegative supermartingale, P(sup M >= 1) <= M_0 (standard, quoted from
  memory; the first version called it "optional stopping"). The Baire category theorem is not
  needed (meagerness is shown directly). The Lundberg bound is proved inline.
* **Floating point:** the cocycle sign tests in cocycle.c, minima.c and integers_W.py use doubles
  with margins far above rounding (|S_n| >= 0.17 on the orbit of 8). The theorems use exact
  arithmetic (ladder.py, sixadic_check.py, window_shadows.py identity, words.c, cyclesD/cyclesG).
  The long-double bound in cyclesD/cyclesG has a relative safety margin of 1e-6 + 2.
* **Heuristic comparisons** (item 16) are EVIDENCE only. The chi-square is a descriptive number, not
  a test with a stated null.
* **Novelty** was not checked against the literature. The dissipativity of two-sided product
  shifts with different past and future marginals is classical (Hamachi-type examples, quoted
  from memory and not used in any proof). The 1932-map specific statements were not found in the
  repo.

## Files

* `theory.md`: statements and proofs (§1-§8).
* `check.py`: runs everything (exit 0, about 6-10 s); includes four mutation tests (a non-bijective
  branch, a shrunken minimum bound that must lose the 44-cycle, the rerun comparisons, and the
  linear-target mutation of `revision1_check.py`).
* `revision1_check.py` (Rev. R1): counterexample to the old Thm 3(d) clause, defect-1 words,
  T_D residue densities, stored T_5137 run. `--mutate` must exit 1.
* `REFEREE1.md`, `referee1_check.py`: the referee's report and independent check script (not edited).
* `sixadic_check.py`: exact checks of Theorems 1-2, Prop. 5.1, oddness, density(W_H cap Z) = mu(W_H).
* `ladder.py`: exact bounds for p_+, p_-, mu(W), and a Monte Carlo through the true map.
* `window_shadows.py`: window-shadow identity (exact) and spectrum; `out/window_shadows_3000.txt`.
* `integers_W.py`: horizon-H membership of small integers; `out/integers_W.txt`.
* `cocycle.c`: cocycle, partition function and distortion along the orbit of a seed;
  `out/cocycle_8_1500000.txt`, `out/cocycle_8_10000000.txt`.
* `words.c`: all words up to length 22, with denominators, integer points and shadow records;
  `out/words_L22_D1000.txt` (16 min on 12 cores).
* `cyclesD.c`, `cyclesG.c`: complete cycle lists by the minimum bound; `out/cyclesD_L200_D1000.txt`,
  `out/cyclesG_D1_L3000.txt`, `out/cyclesG_D1_L15600.txt`.
* `census_D.py`: cross-check of the two methods and the heuristic comparison, now including the
  T_5137, L = 53 comparison and a truncation scan; `out/census_D.txt`.
* `out/cyclesD_L53_D5137.txt` (Rev. R1): `./cyclesD 53 5137 5137`, 4 s; 1136 positive cycles of
  length <= 53 (1130 of length 53) and 3 mixed-sign cycles (2 of length 53).
* `minima.c`: orbit-minimum densities; `out/minima_1e7_H3000.txt`.

## Revision after REFEREE1

Referee report: `REFEREE1.md` (needs_repair = true because one PROVED theorem contained a false
clause). Every finding was addressed in the files; nothing was papered over. The orbit of 8 is still
OPEN, and no claim about 8 changed.

| Referee item | What was wrong | Repair | Status now |
|---|---|---|---|
| (A) Thm 3(d) | "Z is finite exactly on a set containing Omega" is FALSE | Clause replaced by "Z finite mu-a.e. (where S_n grows linearly at both ends)". New Remark 3.1 proves the counterexample: greedy forward digits with S_n = (1/2) log n + O(1), backward digits 0, give a point of Omega (and of D_tau) with Z = infinity. Prop. 5.4(c) now proves Z(n) < infinity directly, so no other result depended on the clause. Checked numerically by `revision1_check.py` R1 (partial sum 966 at n = 2e5, about 2.16 sqrt(n); digits realised by the true map) | PROVED (corrected statement and counterexample) |
| (B) README item 5 / Thm 4 | "Every height is unbounded on every open set" was proved only for tau. The proof of 4(c) used "backward digits 1 for ever", which leaves Omega | New Thm 4(d), with proof: every measurable height on an invariant set of positive measure is essentially unbounded above and below on every open set (mixing of product cylinders). Proof of 4(c) corrected to m backward 1's followed by backward 0's. README item 5 restated | PROVED |
| (C) Thm 8 for T_D | Reduction to residues for T_D not justified; orbit count for T_D ignored sign-changing orbits | Added: n -> n/D permutes classes mod 3^H 2^{2H} (checked exactly for H <= 4, six D, R3). Orbit count for T_D is now (mu(W)+o(1))X + D/2. The referee wrote D/4. That covers only orbits crossing from positive to negative; orbits crossing the other way need the mirrored crossing points, so D/2 is the bound proved | PROVED |
| (D) README stall paragraph | Said "membership of 8 in W" is equivalent to the problem up to the 5.4(c) gap; that holds for D_tau, not W | Rewritten with D_tau, plus the extra condition from Prop. 5.5 under which escape gives W | PROVED (the statements); the problem itself is OPEN |
| (E1) Item 17 / §7 | "3^{-L} times 10 to 400" contradicted the stored SHAD records | Now "between about 19 and 2000" (L = 5: 18.7; L = 6: 1940); the "density about 1/40" remark is withdrawn | EVIDENCE |
| (E2) Item 17 / §7 | "Defect-1 optimum attained at L = 1, 3, ..., 22, mostly by words starting with 8's itinerary" | Restated as "the best joint approximation has defect 1 at those L". Defect-1 words also exist at L = 2 (y = 2) and L = 7. The referee said there are 13 at L = 7; an exact recount (R2) finds **12**, all with N = 139. Only 5 of the 10 records start with 8's itinerary | EVIDENCE (exact finite facts) |
| (F) Item 16 | T_5137, L = 53 figure had no stored source; "exceed by factors 0.85" | Run stored in `out/cyclesD_L53_D5137.txt` (2262 = 2 x 1130 + 2 mixed). `census_D.py` now reads it and prints expected 2381.1. Wording changed to "differ from it by factors 0.85 to 4.1" | EVIDENCE |
| (G) Minor | "optional stopping"; Baire not needed; Hamachi not used; check.py docstring said "a few minutes"; `cyclesD.c` truncated output silently; Prop. 6.1 is weak | Named as Ville's maximal inequality. Baire removed from the list and noted as unused. Hamachi marked as unused. Docstring now says about 10 s. `cyclesD.c` now prints a `WARNING TRUNCATED` line (and a warning on stderr) when the per-D buffer overflows, and `census_D.py` scans the stored census for it (none found). A note on the weakness of Prop. 6.1 added to §6 | done |

Checks after the revision (all with `ulimit -v 4000000; nice`, one job at a time):
* `python3 check.py`: ALL CHECKS PASSED in 6 s (18 lines, 4 mutation tests).
* `python3 revision1_check.py`: all pass in under 1 s. `--mutate` exits 1.
* `python3 census_D.py`: output identical to the stored `out/census_D.txt` apart from the new
  T_5137 line (stored output refreshed).
* `./cyclesD 53 5137 5137`: 3.7 s; rebuilt binary with the truncation warning. No stored long run was
  regenerated. The long runs (words to L = 22, cyclesG to 15600, minima to 1e7, cocycle to 1e7) were
  not redone in this revision, and their status is unchanged.

Not changed, because the referee confirmed them: Theorems 1, 2, 3(a)-(c), 3(e), Props 5.1-5.5, 6.1,
the cycle classifications (items 12-14) and F1-F3.
