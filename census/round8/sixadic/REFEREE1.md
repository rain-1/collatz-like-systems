# Referee report 1: round8/sixadic (29 Nov 2026)

I refereed `README.md` and `theory.md` §1–§8 line by line, read every C and Python source, and
replaced an unfinished `referee1_check.py` from an interrupted earlier pass with my own script,
written from scratch. It shares no code with the author's scripts. It reads the stored outputs one
line at a time, only to compare against them. There was no earlier `REFEREE1.md`. I did not edit
any author file and I did not commit anything.

**Overall verdict.** The folder does not decide the orbit of 8 and does not claim to. No argument in
it proves that a periodic point escapes. On 4, 44, −8, the siblings T_D and the rational shadows of
8, every statement behaves as it should. The core theorems are correct: the coding, the measure and
cocycle, dissipativity, mu(W), the topology results, the centre and window identities, Prop. 5.5,
Theorem 8, and the cycle classifications. However:
* one clause of Theorem 3(d) is false;
* three statements in the README or the EVIDENCE are inaccurate;
* two points need small additions.

Every repair is a change of wording. **needs_repair = true** because a PROVED theorem contains a
false clause.

## Checks run

* `python3 check.py` (author, quick mode) passes: ALL CHECKS PASSED in 5 s, including its three
  mutation tests.
* `python3 referee1_check.py` (mine) has three modes:
  * quick (3 s): passes.
  * `--full` (112 s, under 1 GB): passes 31 of 31.
  * `--mutate` (branch 2 replaced by 4q+2): exits 1, with 8 checks failing. So the script can fail.
* Command used each time: `ulimit -v 4000000; nice …`. I ran one heavy job at a time.

What my script checks independently:

1. **Map basics.**
   * T is a bijection on [1, 30000].
   * The four known cycles have (L, E) = (1,2), (2,3), (5,8), (12,19).
   * Oddness holds on rationals.
   * The branch rule for T^{-1} works on Q_(6).
   * The level classes tile Z/3^4 x Z/2^7 exactly once, which checks the Jacobian 3/2^a.
2. **Ladder for mu(W).**
   * My own integer-count DP at N = 1500 gives p+ in [0.2368918337885, 0.2368918337886] and
     p- in [0.2101362393174, 0.2101362393175]. So mu(W) lies in
     [0.0497795590773, 0.0497795590774], an interval of width 5e-14.
   * The density of integers in W_H equals U_H^+ U_H^- exactly for H <= 5. The author checked
     H <= 4.
3. **Theorem 8 lemma, exact above n_0(H).** For H = 8, n_0 = 13186. Every horizon-8 segment minimum
   in [n_0, n_0 + 2e4) lies in W_8: 1976 minima, none outside.
   * EVIDENCE: real minima and cocycle minima agree for every n <= 1e5 at H = 300, at density
     0.04995. This matches the stored 4995/1e5.
4. **My own word enumeration to L <= 13** (2.4e6 words, no height bound):
   * The integer periodic points are 0, ±{1,2,3,4,5,6,7,9}, ±12-cycle (all 41 found).
   * The shadow distances for L = 1..13 match the README list.
   * Möbius inversion of my word counts reproduces the stored cyclesD census exactly for all
     333 D <= 1000 and all L <= 12. This is a method independent of the minimum bound.
5. **My own minimum-bound cycle search.**
   * T, L <= 1000, candidates up to 2,227,741: exactly 1, 2, 4, 44.
   * The bound tables recomputed in Decimal arithmetic give 2227740.1 and 35316021.9. These
     reproduce the stored 2,227,744 and 35,316,059 after the author's ×(1+1e-6)+2 margin.
   * T_D for D in {5, 7, 11, 13, 25, 467} and L <= 30: the positive and mixed cycles equal the
     stored census.
   * I also reran the author's `cyclesD 53 5137 5137` (4 s). It reproduces the 2262 cycles of
     T_5137 at L = 53 quoted in item 16. No stored output in the folder backs that number.
6. **Identities.**
   * The centre identity holds on 200 random rationals with D | 35·13·11.
   * The Prop. 5.5 equivalence holds for |k| <= 150 on 8, 14, 4 and 44, and in mirrored form on −8.
     It is checked with exact rationals, for both the forward and the backward one-sided shadows.
   * For the window-shadow identity, I computed y from the periodised word itself, not from the
     identity. It holds for B, F <= 20 on 8, −8, 4 and 44. For 4 and 44 the shadow equals the
     point whenever L is a multiple of the period.
   * Near-collision at (B, F) = (177, 59): Δ = ±1 and distance 0.0386. At (496, 405) the distance
     is 0.0483.
   * The itinerary of 8 starts 2 2 0 1 1 2 2 1 2 1 1 1 0.
7. **Orbit of 8, exact (Python integers, ±1.5e6 steps).**
   * No return in either direction.
   * min S_n = 0.169899037 at n = 3, and min S_{-n} = 0.405465108 at n = −1.
   * All sampled values of S_n and all bit sizes equal `out/cocycle_8_1500000.txt`:
     S_N = 83981.191786 and S_{-N} = 88482.837650.
   * Hence e^{-S_N} + e^{-S_{-N}} ≈ 10^{-36473}, which is below 10^{-36000}.
   * I did not redo the 1e7 run.
8. **F1 exponent.** The bound (binom(L,F) 2^{L-F} − L 3^{L/2})/L exceeds D^0.98 for every L in
   [1548, 6000]. This agrees with the asymptotic claim.
9. **Counterexample to the finiteness clause of Thm 3(d).** See below.

Not redone (long runs): words to L = 22 (16 min on 12 cores), cyclesG to L = 15600 (43 min),
minima to 1e7, cocycle to 1e7. I sampled each of them at smaller size, as listed above.

## Attack tests required by the brief

* **Known cycles.** 4 and 44 fail W_150, and their shadow at the period equals the point itself.
  Prop. 6.1 gives conditional probability 0 for 44, because S_12(44) = 19 log 2 − 12 log 3 < 0.
  Prop. 5.5 applied to 4 and 44 correctly gives "not in W". Nothing in the folder implies that a
  cycle escapes. The only escape statement is "8 in W ⇒ 8 escapes", and its hypothesis fails on
  every cycle.
* **Negative integers.** −8 has the same cocycle as 8, and the mirrored Prop. 5.5 (shadow above −8)
  holds exactly.
* **Siblings.** The same theorems hold for T_D through oddness and the D/(4n) distortion. The cycle
  census was checked two independent ways (see 4 and 5). See below for one gap in the T_D clause
  of Theorem 8.
* **Rational periodic shadows of 8.**
  * They lie in every cylinder of 8 and outside D_tau (S_L ≠ 0). So no clopen or finite-horizon
    statement can place 8 in W.
  * The folder says exactly this, and its citation of the approximation theorem in
    `results/perm_1932_s8.md` (cycles staying above 8, real-close and congruent mod M on any
    finite window) is accurate.
  * Prop. 6.1 is honest that the stored data do not separate 8 from a cycle of period > N.

## Verdicts per claim (README numbering)

| # | Claim | Verdict |
|---|---|---|
| 1 | Thm 1 / Cor 1.1 / Lemma 1.2: homeomorphism, 3-shift coding, x_3/x_2 split, periodic points r_w, invariant clopen sets, oddness | CONFIRMED |
| 2 | Thm 2: Haar → (p past) × (q future), RN derivative 3^n/2^{E_n} = 1/slope, adelic map preserves Lebesgue × Haar | CONFIRMED |
| 3 | Thm 3(a)–(c): W = W_3 × W_2, wandering, translates = D_tau ⊇ Omega, full measure, tau(Tx) = tau(x)+1, no periodic point in D_tau | CONFIRMED |
| 3' | Thm 3(d), clause "Z is finite exactly on a set containing Omega" | **WRONG** (fix: "finite mu-a.e.") |
| 3'' | Thm 3(d) rest: Z(Tx) = lambda_1 Z(x), H(Tx) = H(x) + S_1, int_W Z = 1 | CONFIRMED |
| 4 | Thm 3(e): mu(W) = 0.049779559077, theta = 1 exact | CONFIRMED (recomputed at N = 1500) |
| 5 | Thm 4: D_tau meager, W empty interior, tau unbounded on open sets | CONFIRMED_WITH_FIX (README overstates; see below) |
| 6 | Prop 5.1, 5.2, Cor 5.3 | CONFIRMED |
| 7 | Prop 5.4 | CONFIRMED |
| 8 | Prop 5.5 (equivalence; 8 ∈ W ⇒ escape) + EVIDENCE to 1.5e6 | CONFIRMED (equivalence re-derived and tested on 8, −8, 4, 44, 14; data recomputed exactly to 1.5e6) |
| 9 | Prop 6.1 | CONFIRMED (stored run recomputed exactly) |
| 10 | Thm 8: orbit minima have upper density <= mu(W); same for every T_D | CONFIRMED_WITH_FIX (T_D orbit-count corollary: see below) |
| 11 | minima density EVIDENCE | CONFIRMED (sampled to 1e5) |
| 12 | integer periodic points of period <= 22 | CONFIRMED (independent enumeration to L = 13; words.c reviewed, int64 safe) |
| 13 | no cycles of T of length <= 15600 except the four known | CONFIRMED (argument re-derived; independent search to L = 1000; bound values reproduced) |
| 14 | complete T_D census, D <= 1000, L <= 200; 3929 positive, 725 mixed | CONFIRMED (counts recounted; independent checks for L <= 12 all D and L <= 30 six D) |
| 15 | F1, F2, F3 | CONFIRMED |
| 16 | heuristic (H) EVIDENCE | CONFIRMED_WITH_FIX (T_5137 number has no stored source; wording "exceed by factors 0.85") |
| 17 | shadowing spectrum EVIDENCE | CONFIRMED_WITH_FIX (two misstatements, below) |
| 18 | no return within 1e7 | CONFIRMED to 1.5e6 (exact); 1e7 not redone |
| — | README "Stall" paragraph: "membership of 8 in W ... equivalent to the open problem up to the gap of 5.4(c)" | CONFIRMED_WITH_FIX |

## Findings in detail

**(A) Theorem 3(d): Z is not finite on all of Omega (WRONG as stated).** The proof only shows
finiteness where S_n grows linearly, which is a full-measure subset of Omega. Here is a
counterexample.
* Choose forward digits greedily so that S_n tracks (1/2) log n. Take a fall when S_n is above the
  target and a rise otherwise.
* Then S_n ≥ (1/2) log n − 1/2 → +∞, so with typical backward digits the point lies in Omega.
* But Σ exp(−S_n) ~ Σ n^{−1/2} = ∞. Check 9a shows the partial sum reaching 965 at n = 2e5,
  growing like √n.
* By Theorem 1 the digit sequence is realised by a unique x_3.

**Fix:** "Z is finite mu-almost everywhere (on the subset of Omega where S_n grows linearly in both
directions)". Nothing else depends on the clause. Prop. 5.4(c) proves Z(n) < ∞ directly, and
int_W Z = 1 uses only Tonelli.

**(B) README item 5 overstates Thm 4.** "Every height is unbounded on every open set" is proved in
theory.md only for tau. The statement is true for every measurable height, up to null sets, by a
short argument that should be added:
* Suppose tau' is bounded by M on U ∩ (domain of tau').
* Then U ⊂ ∪_{|j| <= M} T^j W' (a.e.), where W' = {tau' = 0}.
* So the sets T^i U, for i at distance more than 2M apart, would be a.e. disjoint.
* But for a cylinder U and large |i|, U ∩ T^i U is a nonempty cylinder of positive measure.

Either add this argument or restrict the README sentence to tau. A smaller point in the proof of
4(c): to push the minimum into the past, use m backward 1's *followed by* backward 0's forever, and
forward 1's. As written, "backward digits 1" forever would leave Omega.

**(C) Theorem 8, T_D clause.** The density statement for orbit minima is correct for T_D. The
reduction to residues uses that n -> n/D permutes the classes mod 3^H 2^{2H}, which should be said.

The corollary "number of orbits meeting [1, X] = number of orbit minima <= X" needs one more line
for T_D. An orbit of T_D can change sign, and then it has no positive minimum. Every such orbit
passes through a positive n < D/4 with branch 1, so there are at most D/4 such orbits, and the
count bound holds up to +O(D). For T itself there is no issue.

**(D) README stall paragraph (W versus D_tau).** The README says that proving 8 ∈ W "is equivalent
to the open problem, up to the slow-growth gap in Prop. 5.4(c)". That gap concerns D_tau, not W:
* Escape plus Σ 1/T^k(8) < ∞ gives 8 ∈ Omega ⊂ D_tau.
* It does not give 8 ∈ W. Escape gives T^k(8) > 8, but S_k(8) > 0 additionally needs the shadow
  r_k < 8, and T^k(8) − 8 = (λ_k − 1)(8 − r_k) > 0 also allows λ_k < 1 with r_k > 8.
* Prop. 5.5 of theory.md states this correctly ("needs the distortion sum to stay below
  log(T^k(8)/8)"), and so does §6 for D_tau.

**Fix:** replace W by D_tau in that README sentence, or mention the extra condition from 5.5.

**(E) Shadowing spectrum (item 17 / theory §7), two misstatements in EVIDENCE.**
1. "Distance about 3^{−L} times 10 to 400". From the stored SHAD records, distance × 3^L is:
   * 18.7 at L = 5 (the smallest);
   * 1157 at L = 11;
   * 1005 at L = 13;
   * 1940 at L = 6.

   **Fix:** "between about 19 and 2000".
2. "The product-formula optimum (defect 1) is attained at L = 1, 3, 4, 5, 9, 10, 12, 14, 21, 22."
   That list is the set of L where the word *minimising* |C − 8N|_{6'}/|N| has defect 1 (words.c
   JOINT records, reproduced by check 4c for L <= 12). Words of defect 1 exist at more lengths:
   * L = 2: y = 2, with |2 − 8| = 6 = 2·3;
   * L = 7: 13 words, for example y = 1110/139.

   So the parenthetical list does not mean what it says. Also, "mostly by words that begin with
   the itinerary of 8" holds for only 5 of the 10 records (L = 3, 5, 10, 21, 22). The others start
   0, 2000, 2002…, 2102… and 0021…, and ties between records are broken arbitrarily.

   **Fix:** state it as "the best joint approximation has defect 1 at L = …".

**(F) Item 16.**
* The T_5137, L = 53 figure (2262 cycles) has no script or output in the folder. I reproduced it
  with `./cyclesD 53 5137 5137`, and the run should be stored.
* "Exceed it by factors 0.85 to 4.1" should read "differ from it by factors 0.85 to 4.1".

**(G) Minor / honesty.**
* External results:
  * The SLLN is used correctly.
  * "Optional stopping for a positive martingale" is really Ville's maximal inequality for a
    nonnegative supermartingale, P(sup M ≥ 1) ≤ M_0. Its use is correct.
  * The Baire category theorem is not actually needed: meagerness is shown directly.
  * Hamachi's examples are quoted from memory but not used.

  All of these are labelled honestly.
* `check.py`'s docstring says "a few minutes"; the README says ten seconds. It actually took 5 s.
* `cyclesD.c` truncates its per-D output silently past about 190,000 characters, while still
  counting the cycles in `found`. This is harmless for D <= 1000, where at most 238 cycles occur
  per D, and for D = 5137 (1136 lines). It should print a warning.
* The label PROVED on Prop. 6.1 is fair. Note that "all but a proportion lie in W and have
  infinite orbits" is a weak statement: only countably many 6-adic points are periodic at all.
* Novelty was not checked against the literature, and the author says so.

## Files

* `/home/riv/Code/collatz/census/round8/sixadic/referee1_check.py`: my independent check. Quick,
  `--full` and `--mutate` modes.
* `/home/riv/Code/collatz/census/round8/sixadic/REFEREE1.md`: this report.
