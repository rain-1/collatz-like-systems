# Referee report 2: round8/sixadic (second pass after the R1 repair, 29 Nov 2026)

There was no earlier `REFEREE2.md`. For this pass I:
* re-read `README.md`, `theory.md` §1–§8, `REFEREE1.md`, every C source and every Python script;
* re-derived each PROVED statement line by line;
* checked that each REFEREE1 item was honestly resolved;
* wrote a new independent script, `referee2_check.py`. It shares no code with the author's scripts
  or with `referee1_check.py`.

I did not edit any author file and I did not commit anything. Every program ran under
`ulimit -v 4000000; nice`, one at a time. No stored long run was regenerated.

**Overall verdict.** The folder does not decide the orbit of 8, and it says so. No argument in it
proves an infinite orbit for T or for any T_D. Every escape statement has a hypothesis, namely
8 ∈ W, 8 ∈ D_tau or Z(8) < ∞. That hypothesis fails on every periodic point, and in particular on
1, 2, 4, 44, their negatives, the cycles of T_D, and the rational periodic shadows of 8. All the
REFEREE1 repairs are correct. On two points the author rightly corrected the referee:
* the T_D orbit count needs D/2, not D/4;
* there are 12 defect-1 words at L = 7, not 13.

I found no new GAP or WRONG item, only five wording nits (N1–N5 below). **needs_repair = false.**

## Checks run

* `python3 check.py` (author): ALL CHECKS PASSED in 6 s, 18 lines, including its 4 mutation tests.
* `python3 referee2_check.py` (mine) has four modes:
  * quick: 7 s, 34/34 pass;
  * `--full`: 70 s, 34/34 pass;
  * `--mutate`: branch 2 changed to 4q+2. It exits 1: checks 1a–1c fail, then an uncaught
    exception, which the script also counts as a failure;
  * `--mutate-ladder`: backward law replaced by the wrong law. It exits 1, with checks 2a and 2b
    failing.

  So the script can fail.

What `referee2_check.py` checks independently (sizes in brackets are those of `--full`):

| # | Check | Result |
|---|---|---|
| 1 | T is a bijection on [1, 466560]. The four known cycles have (L, E) = (1,2), (2,3), (5,8), (12,19). T is odd on random rationals. Forward 7-cylinders are exactly the classes mod 3^7. Backward 5-cylinders have 2-adic measure 2^{-E'}, i.e. p = (1/2, 1/4, 1/4) (Thms 1, 2a) | pass |
| 2 | My own integer-weight DP with the Ville tail, N = 1200: p+ in [0.2368918337863, 0.2368918338003], p- in [0.2101362393160, 0.2101362393275], mu(W) in [0.0497795590765, 0.0497795590822]. This contains the stored 0.049779559077. E_q[3/2^a] = E_p[2^a/3] = 1 exactly (theta = 1) | pass |
| 3 | Remark 3.1, independently. Greedy digits give g(n) − (3/2)log(3/2) ≤ S_n ≤ g(n) + log(4/3) and S_n > 0 for n ≤ 2e5, with S recomputed from the integer E so there is no drift. The partial sum of e^{−S_n} is 966.0 at 2e5, which is 2.16 √n. The first 60 digits are realised by an integer under T | pass |
| 4 | Prop 5.1 (centre identity, r_k ≡ x mod 3^k, T^k x ≡ r_k mod 2^E) on 300 random rationals. Prop 5.2 (window identity) for B, F ≤ 12 on 8, −8, 4, 44, 14 and 3/5, with y built from the periodised word. The identity sign(T^k x − x) = sign(λ_k − 1)·sign(x − r_k), and Prop 5.5 for 8 and in mirrored form for −8, for \|k\| ≤ 300 in both directions (2830 cases, exact). Cor 5.3 for all words with L ≤ 9 | pass |
| 5 | Orbit of 8 exactly, 2e5 steps each way: no return. min S_n = 0.169899037 at n = 3 and min S_{−n} = 0.405465108 at n = −1. Sampled S and bit sizes equal `out/cocycle_8_1500000.txt`. S_12(44) < 0. e^{−S_N} < 10^{−36000} for the stored S_{±N} | pass |
| 6 | Own minimum-bound search for T, L ≤ 700 (bound tables in 40-digit Decimal; candidates up to 2,227,740): exactly 1, 2, 4, 44, and no mixed cycle. The bound for L ≤ 15600 is attained at L = 14936 with value 35,316,022.04, and the stored 35,316,059 = floor(v(1 + 1e−6)) + 2. Own T_D search for 18 values of D (13 … 131), L ≤ 30: the positive and mixed cycle sets equal the stored census (184 cycles). The stored census has 3929 CYC, 725 MIX and 333 DONE lines | pass |
| 7 | Thm 8 lemma: sign(T_D^k n − n) = sign(S_k(n/D)) for 1 ≤ \|k\| ≤ H, for n in [n_0(H), n_0 + 15000) with (H, D) = (5,1), (6,1), (5,5), (5,7). Density of {n : n/D ∈ W_H} = U_H^+ U_H^- exactly for (H, D) = (3,13), (3,35), (4,13), (4,19), which are new D values. T_D changes sign only at 0 < m < D/4 with branch 1, or at −D/4 < m < 0 with branch 2 (D in {5, 7, 11, 13, 25, 35, 467}) | pass |
| 8 | Own word enumeration, L ≤ 13: the integer periodic points are 0 and ±{1, …, 7, 9, 44-cycle}, and r_w = 8 never occurs. The closest-point distances match the README list. 3^L·dist lies in [18.7 (L = 5), 1940 (L = 6)]. Defect-1 words: **exactly 12 at L = 7** (the author's recount is right; REFEREE1's 13 was wrong) and 1 at L = 2. Counts by L = 1..13: 2, 1, 1, 2, 4, 0, 12, 0, 2, 4, 0, 16, 0. The joint record has defect 1 at L = 1, 3, 4, 5, 9, 10, 12 | pass |
| 9 | Near-collision (B, F) = (177, 59): Δ = 1, \|8 − y\| = 0.0386. F1 for sampled L from 1548 to 4000: D = 3^L − 2^{2L−F} ≥ 3^L/2 is prime to 6, so infinitely many distinct D occur, and the count exceeds D^{0.98} | pass |

Not redone, because they are long runs: words to L = 22, cyclesG to 15600 (43 min), minima to
1e7, cocycle to 1e7. I sampled each one at a smaller size, as listed above. cyclesG was reviewed by
reading the source: the cap is found by binary search on suffix maxima, the search stops early when
the orbit falls below n, and multiples of 3 are skipped. All three are correct.

## Attack tests

* **Known cycles.** Every claim was tested on 4 and 44, and nothing in the folder says that 4 or 44
  escapes:
  * Prop 5.5 / 5.1: the sign identity holds and the shadow at the period equals the point.
  * Prop 6.1: it gives 0 for 44, because S_12(44) < 0.
  * Thm 8: it is only an upper bound.
  * Thm 3(c) / 5.4(a): periodic points are not in D_tau.
* **Negatives.** −8 satisfies the mirrored Prop 5.5 exactly.
* **Siblings T_D.**
  * The Thm 8 lemma and the residue reduction hold for several D.
  * The sign-change structure behind the D/2 bound is verified.
  * The census agrees with an independent search.
* **Rational shadows of 8.** The citation of `results/perm_1932_s8.md` matches its theorem
  ("Approximation on any fixed finite part of the orbit of 8": cycles above 8, ε-close and
  congruent mod M on [−B, F]). These shadows lie in every cylinder of 8 and outside D_tau. That is
  exactly why Prop 6.1 and every finite-horizon statement stop short of 8, and the folder says so.

## Re-derivations (PROVED items)

* **Thm 1.** f_r maps r + 3Z_3 onto Z_3 and maps Z_2 onto 2Z_2, 1 + 4Z_2, 3 + 4Z_2, which
  partition Z_2. The inverse branch is β(y_2). The two codings are homeomorphisms.
* **Cor 1.1, Lemma 1.2.** The invariant clopen sets are trivial because a dense orbit exists.
  Oddness: f_2(−x) = −f_1(x). Both OK.
* **Thm 2.** The Jacobian of branch r is 3·2^{−a}. The product formula is right. The adelic
  Jacobian is (2^a/3)(3/2^a) = 1. OK.
* **Thm 3(a)–(c).** Disjointness: S_{−j}(x) = −S_j(y). S_n ≠ S_m for n ≠ m. Periodic points have
  S_{kL} = kS_L. OK.
* **Thm 3(d), corrected statement.** The series converges where liminf S_n/|n| > 0. int_W Z = 1
  follows by Tonelli. OK.
* **Remark 3.1.** I redid both inductions:
  * upper bound: S_{n+1} ≤ g(n) + log(4/3) ≤ g(n+1) + log(4/3);
  * lower bound: with δ = (1/2)log(3/2) < log(4/3), the base case is S_1 = log(4/3) ≥ g(1) − c.

  The point has x_2 = 0, so it lies in Omega ⊂ D_tau, and Z = ∞. The counterexample is valid.
* **Thm 3(e).** Ville's maximal inequality for a nonnegative supermartingale,
  P(sup M_n ≥ c) ≤ E M_0 / c with c = 1. This is the standard statement; it is quoted from memory,
  and the README says so. It is applied correctly: hitting (−∞, 0] means M ≥ 1.
* **Thm 4(a)–(c).**
  * D_tau ⊂ ∪_B K_B, with each K_B closed and of empty interior.
  * The proof of (c) is now corrected: m backward 1's, then backward 0's.
  * OK.
* **Thm 4(d), new.** The mixing step is right: for |i| > J + k, A′ and C_i depend on disjoint
  coordinates. The proof of mu(U ∩ D′) > 0 is right too: a.e. point visits [u] in its forward
  future, and T is nonsingular. Then tau′(T^i x) = tau′(x) + i on a set of positive measure. OK.
* **Props 5.1–5.5.**
  * 5.1–5.3: re-derived. The identities in 5.1 and 5.2 and the bound in 5.3 were checked exactly
    (row 4).
  * 5.4(c): eps_k is Cauchy, which gives Z(n) < ∞ and the limits h_±.
  * 5.5: T^k(8) ≥ 9 because 1..7 lie on other cycles.
  * OK.
* **Thm 8.**
  * Heights within H steps are at least 2^{−H} n.
  * The distortion is at most H/(3·2^{−H}n − 1), which is below δ_H.
  * W_H is a union of classes mod 3^H 2^{2H}.
  * For T_D, n → n/D permutes those classes, since D is prime to 6.

  **Orbit count for T_D, +D/2.** A sign-changing orbit has a pos→neg crossing at some 0 < m < D/4
  with branch 1, or a neg→pos crossing at some −D/4 < m < 0 with branch 2. An orbit that is
  negative in the past and positive in the future has only the second kind. So REFEREE1's D/4 was
  too small, and the author's D/2 is correct. OK.

  Nit: for T_D the inequality T^{−1}(m) ≥ m/2 needs m ≥ D. That holds for large n, so nothing
  breaks.
* **Classification (cyclesG/cyclesD).**
  * Minimum bound: |ln λ| ≤ R·D/(4m − D).
  * The minimum of a cycle starts a rise.
  * A mixed cycle contains a pos→neg crossing.
  * The bound values were reproduced (row 6).
  * OK.
* **F1–F3.**
  * F1: E ≤ L log₂3 − 1 gives D ≥ 3^L/2, so infinitely many distinct D occur. The entropy exponent
    is about 0.987 > 0.98.
  * F2: the word count is (3^{L+1} − 3)/2.
  * F3: multiples of d have density 1/d among integers prime to 6.
  * OK.

## REFEREE1 items: were they honestly resolved?

| Item | Resolution | Verdict |
|---|---|---|
| (A) Thm 3(d) false clause | Replaced by "finite mu-a.e.". Remark 3.1 proves the counterexample, re-derived here. 5.4(c) now proves Z(n) < ∞ directly | resolved |
| (B) heights on open sets | New Thm 4(d) with a correct proof. The 4(c) proof is fixed | resolved |
| (C) Thm 8 for T_D | Residue permutation stated and checked. The orbit-count bound D/2 is correct, and better justified than the referee's D/4 | resolved (author right) |
| (D) stall paragraph, W vs D_tau | Rewritten correctly, including the extra Prop 5.5 condition | resolved |
| (E1) shadow factor | "19 to 2000", confirmed for L ≤ 13 | resolved |
| (E2) defect-1 words | Restated. The 12 at L = 7 is confirmed (REFEREE1's 13 was an error). "5 of 10 records start with 8's itinerary" agrees with the stored JOINT words | resolved |
| (F) T_5137 | Stored run: 1130 positive cycles of length 53 and 2 mixed ones, so 2262 in all; untruncated | resolved |
| (G) minor | Ville named; Baire and Hamachi marked unused; docstring fixed; truncation warning added | resolved (see N2) |

## Verdicts per claim (README numbering)

| # | Claim | Verdict |
|---|---|---|
| 1 | Thm 1, Cor 1.1, Lemma 1.2 | CONFIRMED |
| 2 | Thm 2 (measure, RN = 1/slope, adelic) | CONFIRMED |
| 3 | Thm 3(a)–(d), corrected statement plus Remark 3.1 | CONFIRMED |
| 4 | mu(W) = 0.049779559077, theta = 1 | CONFIRMED (own DP at N = 1200, interval width 6e−12) |
| 5 | Thm 4(a)–(d) | CONFIRMED |
| 6 | Prop 5.1, 5.2, Cor 5.3 | CONFIRMED |
| 7 | Prop 5.4 | CONFIRMED |
| 8 | Prop 5.5, plus EVIDENCE to 1.5e6 | CONFIRMED (equivalence exact to \|k\| ≤ 300 on 8, −8, 4, 44, 14; data exact to 2e5 here, and to 1.5e6 by REFEREE1) |
| 9 | Prop 6.1 | CONFIRMED (the label refers to the inequality, which is honestly called weak) |
| 10 | Thm 8, with the T_D orbit count +D/2 | CONFIRMED |
| 11 | minima density EVIDENCE | CONFIRMED (author's quick rerun 4995/1e5 reproduced by check.py) |
| 12 | integer periodic points, period ≤ 22 | CONFIRMED (own enumeration to L = 13; words.c reviewed) |
| 13 | no other cycles of T of length ≤ 15600 | CONFIRMED (argument re-derived; own search to L = 700; bound 35,316,059 reproduced) |
| 14 | T_D census, D ≤ 1000, L ≤ 200 | CONFIRMED (counts recounted; 18 new D independently to L = 30) |
| 15 | F1, F2, F3 | CONFIRMED |
| 16 | heuristic (H) EVIDENCE | CONFIRMED (stored source now exists; descriptive only) |
| 17 | shadowing spectrum EVIDENCE | CONFIRMED_WITH_FIX (N3) |
| 18 | no return within 1e7 | CONFIRMED to 2e5 here (exact); stored 1e7 run not redone |
| — | Stall paragraph / §6 | CONFIRMED_WITH_FIX (N1) |
| — | Rev. R1 note on truncation scan | CONFIRMED_WITH_FIX (N2) |

## Nits (wording only; no theorem affected)

* **N1 (theory.md §6, 4th bullet).** "97 of them (8, 14, 40, …) lie in the horizon-2000 version of
  W, i.e. are orbit minima" overstates. They are minima of the orbit *segment* \|k\| ≤ 2000. Only 8
  is provably an orbit minimum, trivially, because 1..7 lie on other cycles. For 14 this is open.
  **Fix:** write "i.e. are minima of their orbit segment of horizon 2000".
* **N2 (README Rev. table (G), census_D.py).** The claim "census_D.py scans the stored census for
  [WARNING TRUNCATED] (none found)" is vacuous. `out/cyclesD_L200_D1000.txt` (08:42) was produced
  by the binary from before the warning existed (`cyclesD.c` was modified at 10:39). Truncation is
  in fact excluded by size: the largest per-D output in the stored census is 4569 bytes (D = 311),
  against a buffer of 190,000 bytes. The Möbius cross-check for L ≤ 22 would also have caught
  missing lines. **Fix:** say this instead.
* **N3 (theory.md §7, last bullet).** "Window shadows of 8 sit at real distance about 7 … i.e. near
  rho_+ and rho_-". Taking rho_± as the limits gives distances 8 − rho_+ = h_+ ≈ 8.20 and
  8 − rho_- = h_- ≈ 7.92. The tabulated values are the minimum over splits, 10^{0.75..0.88} ≈ 5.7
  to 7.6. That fits 8 − y ≈ (tλ_F h_+ − h_-)/(t − 1), with t = λ_F/λ′_B, which lies outside
  (h_-, h_+). **Fix:** say "the best split gives distance about 6–7.6, i.e. just outside the
  interval [h_-, h_+] ≈ [7.92, 8.20]".
* **N4 (theory.md §3, "Non-uniqueness").** "Any height gives the wandering set {tau′ = 0}, and
  conversely": a wandering set gives a height only on the union of its translates. This is
  harmless.
* **N5 (integers_W.py).** The test `if per * 1 == per` is vacuous. "All of them fail W at their
  period" is checked only through S_per ≠ 0, which is automatic. The claim is true anyway by
  Thm 3(c), and `referee2_check.py` row 4 checks it on 4 and 44.

## Files

* `/home/riv/Code/collatz/census/round8/sixadic/referee2_check.py`: independent check, with quick,
  `--full`, `--mutate` and `--mutate-ladder` modes.
* `/home/riv/Code/collatz/census/round8/sixadic/REFEREE2.md`: this report.
