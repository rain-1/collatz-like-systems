# Referee report 1: round8/cycle_equation (29 Nov 2026)

This is an independent pass. Any earlier REFEREE1.md was ignored. The previous `referee1_check.py` was
overwritten with a new script written from scratch, which imports nothing from the author's Python
modules. I did not edit any of the author's files and committed nothing.

**Overall verdict.** The folder does not claim to decide the orbit of 8, and nothing in it does.
Every PROVED item survived a line-by-line re-derivation and independent recomputation. Theorems A, A1,
A3, B and C are correct. A2, C and D need small fixes to labels, wording or reproducibility. Nothing is
GAP or WRONG.

## Checks run

* `check_theoremA.py`: exit 0, about 1 s.
* `check_rem2.py`: exit 0, 400 samples, 0 bad.
* `diophantine.py orbit/fwd_150M.raw orbit/bwd_150M.raw`: exit 0, L'_min = 1,143,193.
* `tests/test_theoremB.py`: exit 0. It covers 717 cycles and 527,132 splits with 0 violations.
* `tests/theorem_vs_brute.py`: exit 0, 0 violations.
* All 16 pairs `tests/c_D.txt` and `tests/b_D.txt` are identical as sets.
* `referee1_check.py` (mine): exit 0. It ran with the default brute-force bound 10^7 in 19 s and with 3·10^8 in 2 min 20 s.
  It contains 5 mutation tests, and all of them are detected.
* I compiled `enum_cycles.c` with `tables.h` myself. `tables.h` is byte-identical to `tables_95.h`. I reran three
  chunks of the r <= 95 enumeration: [2, 10^9+2), [57·10^9+2, 58·10^9+2) and the last chunk
  [112·10^9+2, NMAX+1). All three outputs, including the RANGE and HIST lines, are **byte-identical** to `runs/r95/`.
* I compiled `fastorbit.c` myself and used its single-step mode (`naivefwd` / `naivebwd`). This path is independent of the block
  formulas. Forward to step 10,000,039 and backward to step 10,000,015, it reproduces the logged block-mode
  checkpoints: bit length and low 64 bits, 815073/af191d57… and 847921/f66dd50f…. My own Python iteration
  reproduces the first checkpoints, 1,000,039 forward and 1,000,008 backward.

All runs used `ulimit -v 4000000; nice`, one at a time, each under 4 minutes. I did not redo any long run, the 150M-step orbit
in particular.

## Verdicts

| claim | verdict | notes |
|---|---|---|
| Lemma N (normal form) | CONFIRMED | Re-derived. Inside a run, c + 2^{aj}3^{k−j}m ≡ c mod 3. At j = k the centre changes in all three cases. Checked on 3000 random x < 2^300. |
| Lemma M | CONFIRMED | If T(n) > n, then n is not ≡ 0. If the predecessor had the same centre ±1, it would equal c + (3/4)(n−c) < n. So n starts a run. |
| Lemma Λ | CONFIRMED | The exact identity 2^E Π(N_j−c_j) = 3^L Π(N_j−c_{j−1}) was checked in integers on the 2-, 4- and 44-cycles. |Λ| <= 2r/(n−1) holds. Distinctness of the N_j is not actually needed. |
| Lemma G and Lb, Γ_r | CONFIRMED | Forward bound (z+1)3^k <= 4^k(x+1) and backward bound (x+1)2^{K} <= 3^K(z+1) were checked exactly. I recomputed Lb in my own fixed-point arithmetic with upward rounding: Lb(95,8) = 24,905,221 and Lb(112,8) = 343,270,320. |
| Matveev quotation | CONFIRMED | I fetched BMS (arXiv math/0403046) and compared verbatim. Theorem 9.4, real case: log|Λ| > −1.4·30^{n+3} n^{4.5} D^2 (1+log D)(1+log B) A_1⋯A_n, with B = max|b_i| and A_j >= max{D h(α_j), |log α_j|, 0.16}. This matches the README. The constant C = 5.86·10^8 is correct, and so are B <= 2L and |Λ| >= |e^Λ−1|/2 for |Λ| < 1/2. |
| Best approximation (Khinchin, "from memory") | CONFIRMED | This is the standard Lagrange theorem: ||Lθ|| >= ||q_kθ|| for L < q_{k+1}. The code handles the duplicate q = 1 entry (1/1 with distance 0.585, and 2/1) safely. The 1/1 entry only gives a smaller threshold with the trivial bound QK = 1. Fix (cosmetic): cite the exact theorem number after checking the book. |
| A1 (Lmax, N0 table) | CONFIRMED | I recomputed independently. θ comes from my own integer atanh series as a rigorous interval, and the continued fraction from the interval ends. My Matveev cutoff is 3.47·10^17, against the author's 3.50·10^17 with a 1% margin. Every N0(r) and limiting q_k in the table agrees: exactly for r <= 34, and within the stated rounding for 48–95. My NMAX = 112,868,648,266 equals the enumerated NMAX. |
| A (all cycles with <= 95 runs) | CONFIRMED | The enumerator logic was re-derived: drop and return are tested at run ends (heights are monotone inside runs), the run cap, and the prune `steps + rem < Llo(n)`. THR/QK soundness was checked against my own distances. 300 REM entries dominate my exact forward chain. All 113 chunks are contiguous over [2, NMAX+1). In every chunk, drop+full+prune+cycles = the number of n ≢ 0 mod 3, and HIST sums to it too. There are no overflows, and the cycles found are exactly 2, 4 and 44. Three chunks were reproduced byte for byte. Separately, my C brute force (step by step, no tables, no pruning) finds exactly minima 2, 4, 44 for min <= 3·10^8 and <= 95 runs. |
| A2 (siblings T_D) | CONFIRMED_WITH_FIX | Lemmas Λ, G and M and Matveev carry over with ±D (re-derived). My brute force and my own N0_D(<=10 runs) reproduce `tests/c_D.txt` for D = 5, 13, 23, 47: 4, 11, 19 and 4 cycles. The 11 and 19 match the README. **Fix:** the label "PROVED for each D" over-reads what was run. Say "A1 holds for every T_D (PROVED); the enumeration was run only for <= 10 runs and the 16 listed D (tested)". |
| A3 | CONFIRMED | 1..7 lie in the other cycles, so a cycle through 8 has minimum 8 and >= 96 runs. With L > 3·10^8, the least r with Lb(r,8) > 3·10^8 is 112, as stated. Nit: the table says "r >= about 6 log L" but the text says 6.5. The correct value is 1/0.1545 ≈ 6.47. |
| C (no return in 1.5·10^8 steps each way, L > 3·10^8, r >= 193,746,884) | CONFIRMED_WITH_FIX | `fastorbit.c` was re-derived. Forward block: T^i(3^J q + r) = 3^{J−i}2^{E_i}q + T^i(r). Backward block: low 62 bits determine up to 40 inverse steps, and v < 2^86 fits in 128 bits. Return detection uses T(x) >= 2x/3 and T^{-1}(x) >= x/2, so blocks above 2^40 or 2^48 cannot hit 8. Neither log has a RETURN line. The comparison argument is correct: a block of <= 40 steps changes the bit length by <= 40. Only one backward checkpoint interval comes within 100 bits of bits(x_F). The logged replay ends in exactly the logged state (12313937 bits, low64 9d9a1159ff6f26d5). Run count: fastorbit counts forward digits of x_0..x_{F−1} and backward digits of y_1..y_B. I verified this convention against my own iteration at 3000 steps. So 99,997,842 + 93,749,041 + 1 (junction d(12) = 0 ≠ d(8) = 2) = 193,746,884 is a valid count of digit changes in a segment of F+B < L points. **Fix (reproducibility):** the replay depends on `bwd_144000034.raw`, which was kept only in a session scratchpad. Store that single state (about 1.5 MB) in `orbit/`, or the comparison step of the proof cannot be re-run from the repo. |
| B (L >= 301,143,193) | CONFIRMED | Re-derived: β = L' log(4/3) − F' log 2 + S, with |log(1 ± 1/(4z))| <= 1/(4z−1). The L' path points are distinct positive integers, so the harmonic bound applies and F' >= 0. I read the GMP raw files myself (bit lengths 12,262,810 and 12,737,284, and the low 64 bits match the logs). My own β lower bound is 328,879.7368, and I get L'_min = 1,143,193 exactly. The direct sum Σ_{z<=L'} 1/(4z−1) = 3.759 is below the bound used (3.893). The "0.4%" description of the gain is honest. |
| D (closing identity alone cannot exclude) | CONFIRMED_WITH_FIX | The mathematical content is Weyl equidistribution of L(2−θ), with density 2δ. That is correct, and so is the sign of the identity: S = L log 3 − E log 2. **Fix:** label it PROVED only for the density statement. "Cannot by itself rule out a cycle through 8" is an informal interpretation, not a theorem. |
| G (sufficient inequality; data) | CONFIRMED (as OPEN/EVIDENCE) | κ < 1.443·10^8 suffices (3·10^8/log 8). The ratios L/log(min) are 2.89, 3.61 and 3.17. The T_241 cycle through 2168 has L = 260, so L/log A = 33.85. I did not recheck the other "values above 15". Nit: "A = D·min in lowest terms" should read "A = numerator of the reduced rational minimum". |

## Attacks on claims about the orbit of 8

No claim in the folder decides the orbit of 8 or proves an infinite orbit, and none of the arguments
could. I tested them anyway.

* **Known cycles.** The enumerator, my brute force, Lemma Λ and the Theorem-B inequality all hold on the
  2-, 4- and 44-cycles (the 44-cycle is 44 59 79 105 70 93 62 83 111 74 99 66). Theorem A *recovers* 4 and 44. It cannot show that they escape.
* **Negative integers.** T is odd (T(−x) = −T(x)). The negative cycles are exactly the mirrors of the positive ones: −1, (−2 −3), −4…, −44….
  Theorem A is correctly restricted to positive cycles. Lemma Λ uses N_j − c_j > 0, which on negatives
  holds only after the mirror map.
* **Rational periodic shadow.** I rebuilt the 183-periodic shadow of `results/perm_1932_s8.md` with exact
  rationals. It is a genuine 183-cycle with 100 runs and minimum 8 + 7.95·10^-10, and its denominator has 286 bits. It is a cycle of T_D
  with D = denominator. On it the Lemma Λ bound holds (|Λ| = 0.033 <= 28.6), the Lb_D bound holds, and the Theorem-B
  inequality with the true per-point error term holds on all 16,836 splits. As the README says, Theorem A for T_D
  is satisfied trivially there. Nothing in the folder would exclude a cycle that behaves like a shadow on the
  unknown segment, which agrees with the README's own conclusion (Proposition D, Section 5).

## Not checked

* The full 150M-step runs. I re-derived the code and verified the first 10^7 steps in both directions instead.
* The other 110 enumeration chunks. Their internal counts were checked, and three chunks were reproduced exactly.
* `smallwin.c` and the W8 windows. No theorem depends on them.
* The claim that "integrality of F' leaves the bound unchanged".
* The sensitivity statements in the tests ("31,904 violations", "5% slope").

## Required or suggested fixes (none change a theorem)

1. A2: split the label into PROVED for A1 on every T_D, and *tested* for the enumeration (<= 10 runs, 16 D).
2. C: commit the replay start state `bwd_144000034.raw`, or say clearly that this step can be reproduced only by
   re-running the backward iteration with SAVEDIR.
3. D: say that the PROVED part is the density statement, and that the rest is interpretation.
4. Nits: "6 log L" vs "6.5 log L"; the definition of A in Section 5; cite the Khinchin theorem numbers after checking the book.
