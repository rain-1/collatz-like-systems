# Referee report: round8/existence (independent pass on the revised folder)

This report replaces the earlier `REFEREE1.md`, as the task instructed. That earlier file was a
complete first report, and the README's section "Revision after REFEREE1" answers it. So that it
is not lost (the folder is untracked in git), I copied it unchanged to `REFEREE1_prev.md`, and
its check script to `referee1_check_prev.py`, before I overwrote anything. I did not read or
reuse that report or that script for this pass.

**Overall.** I re-derived every proof in `THEORY.md` line by line. No claim decides the orbit of
8, and no claim proves an infinite orbit for T or for any sibling. The README says this plainly.
Every statement labelled PROVED holds as stated, given the external theorems it names
(Konieczny's Theorem B through round 7, Mahler's S-unit theorem, the refereed swT9
connectivity theorem, and the four-bit, 65-window and smooth-rise theorems of
`perm_1932_s8.md`). The labels and the stated bounds are honest. I found **no GAP and no
WRONG**, only the minor fixes listed at the end. **needs_repair: no.**

## Checks run (all under `ulimit -v 4000000; nice`, one heavy job at a time)

* `python3 check_existence.py` (quick): exit 0. Its output matches `check_quick.out` line for
  line (the file adds an `EXIT 0` line). Note that the **quick** mode also rewrites
  `scratch/chk_*`, not only `--full` as the README says.
* `python3 check_revision.py` (quick): exit 0, and its output is identical to `check_revision.out`.
  I did **not** run `check_revision.py --full`. Its section R5 loads all twelve 80 MB files, then
  concatenates them and runs `np.unique`, which peaks at about 3 GB, too close to the 4 GB limit.
  My bucketed check below replaces it.
* My own check, `referee1_check.py`, written from scratch. It shares no code with the author's
  scripts or with `../../checks/*`. Each section has a mutation that must be caught.
  `python3 referee1_check.py` (quick, about 4 min) and `--full` (about 4 min) both exit 0 and
  print "REFEREE CHECK PASSED". At the first attempt, one of its own controls failed (the M1
  mutation at J = 8, where the bound 4^J is larger than N·m_J), which shows the script can fail;
  I moved that control to J = 4.
* An independent GMP iterator (`refwin.c` in my scratchpad). It uses `mpz_tdiv_q_ui`, and it
  reduces with `mpz_mod` by an mpz modulus. It streams the author's `.bin` files and compares every
  entry:
  * `w_8_1.bin`: all 10^7+1 hashes agree, with final height 815,066 bits.
  * `w_80_-1.bin`: all 10^7+1 agree, with final height 848,758 bits.

  Both heights equal the values in `runs/log_1e7.txt`. With a wrong direction, the control
  mismatches at entry 1.

## Verdicts

### Theorem 1(a), oddness: CONFIRMED
I re-derived the three cases. The check covers |n| < 10^5. The cycles of −4 and −44 are the
negatives of those of 4 and 44.

### Theorem 1(b), the 12 maps are f + D·T((x−f)/D): CONFIRMED
* I re-derived e_s = (3c_s − 2^{a_s}s)/(3 − 2^{a_s}). The step
  R(x) = (f + D y_c) + λ(x − f − D y_c) = f + D·T(y) is correct, because 3 ∤ D makes
  f + D y_c the R-centre in the class of x.
* My script enumerates Definition 1 afresh and finds 12 maps. All have symmetric centres, the
  values of D occur 6, 4 and 2 times, and the identity holds on [0, 3000). Using the wrong scale
  is detected.
* The credit to `perm_swap_s8.md` and `perm_b_s7.md` is now stated.
* Part (c) is correct. One small addition: an infinite R-orbit is unbounded, so the "same
  question" also covers negative or small lattice points, via oddness.

### Census list (six of the eight reduce to T; perm_d and swT9 do not): CONFIRMED
* I typed the rules again from `open_collatz_systems.txt` and checked them for n < 20,000:
  perm_b = T(x+1) − 1, perm_swap = T_5, perm_c ∘ perm_swap = id, flipT = T(x+3) − 3 and
  perm_1932inv = T^{-1}.
* Non-reduction of perm_d and swT9 is labelled "checked" (finite f and D), and that label is
  honest. It could be PROVED in one line, as fix (2) below explains.

### Remark 1, general 3:2 permutations of Z: CONFIRMED
* I re-derived the criterion: u and v prime to 6, with u + v ≡ 0 (mod 12). Exhaustive tests over
  |u|, |v| ≤ 13 match it exactly: a pair gives a permutation iff it meets the criterion.
* The example with centres {0, 1, 11} is a permutation.
* The argument against affine conjugacy is correct: a conjugacy preserves slopes, so it maps
  the falling centre to the falling centre, and affine maps preserve midpoints.
* The behaviour of these maps is labelled EVIDENCE.

### Theorem 2, blocks mod m: CONFIRMED
* ψ_{−D} ∘ ψ_D^{−1} is the translation by 2D/3, and its multiples are exactly gZ/m.
* ⟨2/3, 4/3⟩ = ⟨2, 3⟩.
* 2 generates (Z/5)*, and 3 generates (Z/7)*.
* Union-find agrees with the theorem for all 12 maps and every m < 260 prime to 6. As a control,
  perm_swap mod 5 has a block {1, 2, 3, 4}, so the claim "one block" would be false there.
* The novelty claim is correctly withdrawn for perm_swap (CLS-047, Theorem A).

### Corollary 2: CONFIRMED (mod Konieczny, as labelled)
* I checked it against the exact statement of the round 7 Main Theorem in
  `../../round7/rigidity/rigidity_theorem.md`. That theorem gives P as a union of blocks with
  R(P) = P, and F_1 ⊆ N_0 \ P, F_2 ⊆ P.
* The separator argument uses S ∩ F_2 = ∅, and it uses that R is a bijection of N_0 preserving
  N_0 \ P. Both are valid.

### Proposition 3: CONFIRMED
* Raising N keeps A nonempty and forward closed, because iterates increase.
* The induction R^i(x+Mt) = R^i(x) + (4/3)^i M t holds for i ≤ j, and at i = j the added term
  4^j M′ t meets every class mod 3. The case j = 0 is included.
* A greatest-fixed-point trap search finds no trap for T, T^{-1} or the asymmetric map with
  M ≤ 48 (≤ 36 for the asymmetric map). A toy map that does have a trap is found.

### Proposition 3′(a) perm_d, (b) swT9, (c) inverses: CONFIRMED
* (a) I verified (5x − r + 4)/8 = D(x) for odd x < 10^4, and the 2-adic induction is correct.
* (b) The use of `../../advance/swT9-connect/theorem.md` matches its exact statements.
  * G_K is defined by witnesses n ≥ 1.
  * Lemma 1 gives Q(x̃ + Ks) = Q(x̃) + α3^{b−1}Ls for all s ≥ 0, so every out-edge is realised
    by arbitrarily large n, as the proof needs.
  * I re-verified (F1) for n < 10^5: Q is affine on each class mod 27, with β in
    {0, ±1, −3, 2, 4}.
  * Multiples of 3 have β ∈ {0, −3}, so Q(n) < n on them.
* (c) The parity induction for R^{-1} is correct.
* The trap searches for perm_d (M ≤ 48) and for swT9 (M ∈ {27, 54, 81, 108, 135}) find nothing.
* The conclusion "the Simons mechanism is excluded for all eight" is correct, in the precise
  form of Proposition 3: a periodic set above a threshold that is forward closed and on which
  the map increases.

### Proposition P: CONFIRMED (mod Mahler, quoted from memory, as labelled)
* Normal form and the link (L): T^k(c + 3^k m) = c + 2^{ak} m, and the next centre differs
  from c because 3 ∤ m.
* The S-unit step is valid. With bounded m_i the tuples (μ_i, μ_{i+1}, d, a_i) form a finite
  set, the primes in S include those of d = D(c′ − c), and u determines k_i. So the k_i are
  bounded, the forward orbit is bounded, and therefore it is finite.
* My recollection of the quoted theorem agrees with the text (also from memory, not checked
  against the source): K. Mahler, *Zur Approximation algebraischer Zahlen I (Über den größten
  Primteiler binärer Formen)*, Math. Ann. 107 (1933), 691–730. That paper proves that the
  S-unit equation u + v = 1 has finitely many solutions over Q. The quotation is flagged, and
  that is correct.
* **Tests on the known cycles:**
  * the cycles of 4, 44, −4, −44 and 2 satisfy (N) and (L) with bounded cofactors, and the
    statement concludes nothing about them, so it does not "prove" that 4 or 44 escapes;
  * a mutation of a is caught on the orbit of 8 (20,000 steps).
* **Rational periodic shadows of 8:** for the branch words of 8 of length L = 1..40, 53, 77,
  106 and 183:
  * the unique rational fixed point of the composite map is exactly periodic and follows the
    word;
  * it satisfies D | 3^L − 2^{L+R};
  * whenever 7 | D, the period L is even;
  * (N) and (L) hold on it.

  The only integer shadows are L = 1 and L = 2, which give x = −1, a known fixed point. The
  shadows of the cycles of 4 and 44 are 4 and 44. Nothing in Proposition P, or in the
  periodicity remark, distinguishes these from 8.

### §3 survey table and trichotomy: CONFIRMED as EVIDENCE
It is labelled a survey Remark, and that label is correct. Rows 1 and 2 rest on proved
statements, and row 3 only in its bounded-cofactor form.

### Periodicity remark ((3/2)^L ≡ 2^R mod D): CONFIRMED
* I re-derived x(3^L − 2^{L+R}) = c_w, and the index statement: the quotient ⟨2,3⟩/⟨2⟩ is
  cyclic and generated by 3.
* The witness L = ord(3/2)·ord(2), R = ord(2) is valid.
* The shadow tests above confirm the divisibility.

### Theorem M1: CONFIRMED
* The backward branches are fixed mod 4^J.
* |ε_j| ≤ ½(3/2)^j, and M_j|ε_j| ≤ 2^{j−1}.
* The class weights are ½ (even) and ¼, ¼ (odd), and they are independent: conditional on a
  branch, T^{-1}(y) mod 4^{J−1} is uniform.
* I computed the exact m_J for J ≤ 10 by enumeration with Fractions (m_10 = 1.902976).
* For N = 5,000 and 20,000 with J ≤ 8, the error |U| − N·m_J is at most 1.7. The mutation
  N·m_{J−1} is rejected at J = 4.
* Remark: for J ≥ 7 at these N, the bound 4^J is larger than N·m_J, so the numerical check is
  informative only for small J.

### Lemma M2: CONFIRMED
* Q(4/3) = 2/3 and E_Q[1/X] = 1.
* The overshoot bound M_τ < (4/3)λ holds.
* The Chebyshev step is correct, and the bound stays valid even when 1 − 4σ²/(μ²J) < 0.
* 1 + (3/8)μJ − (3/2)σ²/μ = 0.021237J − 1.828, which gives the stated 0.0212J − 1.83.
* The numerical value m_100 = 6.689 is reproduced by an independent Lindley recursion.

### Corollary M3: CONFIRMED
* 0.0212(L/2.5 − 1) − 1.83 ≥ 0.0084L − 1.86 for all L.
* 4^J ≤ N^{0.8} and 2^{J−1} ≤ N^{0.4}.
* The stated range is correct: the bound is positive only for log₂N > 238.1 and beats N only for
  log₂N > 357.1.

### Haar × Lebesgue invariance ("proved") and the §4 stall: CONFIRMED
The scalings are 1/3 → 1/2 with ×2/3, and 1/3 → 1/4 with ×4/3, so the product is 1 on each
piece. The conclusion drawn from it is correctly labelled a heuristic.

### Proposition 5a (±2·10^6) and 5a′ (±10^7): CONFIRMED
* The splitting argument k = j_1 + j_2 is correct, including the self-return case.
* An empty hash intersection is a valid proof, because hashing errs on one side only.
* Independent checks:
  * all 12 windows agree with my Python iterator on their first 200,000 hashes;
  * two full windows (8 forward, 80 backward) agree entry by entry with my own GMP iterator,
    with the stated final heights;
  * a bucketed, streamed distinctness test (16 buckets by the top hash bits, at most about
    0.5 GB in memory) finds **120,000,006 distinct values** over all twelve 10^7-step windows,
    each seed counted once.
* The 2·10^6 heights (161,412 to 170,054 bits) match `runs/log.txt`.

### Proposition 5b: CONFIRMED (mod K)
I checked it against the exact statement of round 7, Corollary 1. Both directions are correct.
The complement of the cycle of b contains a, because b is not on the forward orbit of a.

### Proposition 5c (three funnels): CONFIRMED
* I checked it against the exact statements in `perm_1932_s8.md`: the four-bit theorem, the
  65-window Proposition and the smooth-rise theorem.
* Independent sample over every start n < 30,000:
  * the only starts off the three small cycles whose 17-window misses a prefix are
    38, 51, 34, 45, 30, 20, 27;
  * the only starts whose 65-window count of prefix 11 lies outside {26, 27} are
    1, 2, 3, 62, 4055.
* T^53(4055) = 8, and 4055 sits at time −53 in the backward window of 8. The chain
  38 → … → 8 is exact.
* 62 lies on the 44-cycle, and no element of that cycle occurs in any of the six 10^7 windows.
* The only 5-smooth rises are 1, 2, 4 and 20.

### Ledger of the 56 smooth rises: CONFIRMED
* I enumerated all 19-smooth numbers up to 4·10^11. This gives exactly 56 rising x ≤ 10^11 with
  x·T(x) 19-smooth; the largest is 158,389. Completeness beyond 10^11 rests on Lehmer, as quoted
  (not re-derived).
* The assignments to windows agree exactly, as read from `runs/w_*.small`:
  * 5 on the cycles (1, 2, 4, 5, 7);
  * the lists stated for 8, 14, 40, 64, 80 and 82;
  * 20 on none of the windows.
* All of 8's smooth rises lie within 69 steps.
* The minima of the 20 rises on no window, over ±20,000 steps, begin 136, 188, 242, 274, 280,
  352, as stated.

### OPEN items (lens 1, 2, 3): CONFIRMED as honestly labelled OPEN

## Fixes requested (minor; none changes a verdict)

1. **README outcome (1)** says the six 3:2-type census maps are "T itself". perm_1932inv and
   perm_c are T^{-1} and T_5^{-1}. They have the same orbits, but the wording should say "T or
   T^{-1}".
2. **Census-list row.** The non-reduction of perm_d and swT9 is only "checked" for |f| ≤ 30 and
   finitely many D. It can be PROVED in one line:
   * perm_d has slopes 5/2 and 5/8, while every f + D·T^{±1}((x−f)/D) has slopes in
     {2/3, 4/3, 3/2, 3/4};
   * swT9 is not affine on the classes mod 3 (it differs from T exactly on the preimages of 9
     and 10 mod 18), whereas every f + D·T((x−f)/D) is affine on each class mod 3, and every
     f + D·T^{-1}((x−f)/D) has slopes 3/2 and 3/4.
3. **Proposition 5c, last sentence.** "Avoids them for ±2·10^6 steps" can now be ±10^7, by 5a′
   and the window files. My check confirms that the chain 38 → … → 27, 4055, 20 and the 44-cycle
   are absent from the five other 10^7 windows.
4. **README "Exact checks".** The quick mode of `check_existence.py` also rewrites
   `scratch/chk_*`. `check_revision.py --full` needs about 3 GB of RAM, so state that, or bucket
   the computation as `referee1_check.py --full` does.
5. **Theorem M1 check.** At J = 8 and N = 6·10^4 the bound 4^J + 2^{J−1} is about N·m_8, so
   "checked for J ≤ 8" is weak there. Say that the check is informative for J ≤ 6, or use a
   larger N.
6. **References to the old report.** The README's "Revision after REFEREE1" answers the earlier
   report, which is now `REFEREE1_prev.md`. Point that section at the new file name.

## Files

* `referee1_check.py`: the referee's independent check. Run `python3 referee1_check.py`, or add
  `--full` for all 10^7 windows.
* `REFEREE1_prev.md` and `referee1_check_prev.py`: verbatim copies of the earlier referee report
  and its check script, kept because this report overwrote them.
* The independent GMP window checker is
  `/tmp/claude-1000/-home-riv-Code-collatz/95c8fd82-0789-4372-a143-03ba1a39b98f/scratchpad/refwin.c`
  (scratch only). Run it as `refwin <seed> 10000000 <±1> scratch/w1e7/w_<seed>_<±1>.bin`.
