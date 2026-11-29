# Referee report 1 on `census/round8/word`

Referee: independent pass, 29 Nov 2026. I did not edit the author's files and did not commit.
My check script is `referee1_check.py`, written from scratch; it imports nothing from the
author's scripts. I also wrote an independent GMP orbit generator, `reforb.c`, kept in the
session scratchpad. All runs used `ulimit -v 4000000; nice`, one at a time.

## Summary

The folder does **not** claim to decide the orbit of 8, and it does not decide it. The headline
result, **if 8 is periodic then its period L >= 18,749,325** (R3), holds up:

* I re-derived the phase-closure lemma (R2) line by line.
* An independent orbit computation reproduces R1 exactly.
* An independent rigorous interval scan gets the same threshold, M* = 2,749,325, and the same
  count of 86 non-excluded M.

I found no error in any PROVED result that affects the conclusions. The fixes needed are about
wording and scope:

* R10, as literally stated, overreaches.
* One formula in §1 is off by one.
* One displayed constant in R9 does not give the stated bound.
* The γ± are called "limits".
* `out/closure.txt` is stale.

## What I ran

1. **The folder's quick checks.** `check_all.py` with the numpy venv: ALL CHECKS PASS (4.5
   min). `closure.py` re-run on its own prints shadow periods [183, 16689, 24663], 73,283 tests,
   30,912 non-silent, 0 failures, threshold 2,749,325 and 86 non-excluded. This matches the
   README. The committed `out/closure.txt` is **stale**: it shows "183, 183, 24663" from an
   older code version. Regenerate it.
2. **Independent orbit (R1).** I wrote my own generator, `reforb.c`. Its forward step uses
   `mpz_tdiv_q_ui`; its backward step uses an explicit predecessor with `divexact`. It keys each
   value by (bit length, x mod 2^61-1), a different key from the author's low 64 bits, and
   sorts the keys with qsort.
   * For x_{-8e6}..x_{8e6} (16,000,001 keys) it finds **0 collisions**.
   * The letter files are byte-identical to `data/s8.fwd` and `data/s8.bwd`, and the endpoints
     are byte-identical to `data/s8.end` (checked with `cmp`).
   * The failure path works: on the 44-cycle with N = 10 it reports the expected 9 collisions.
3. **`referee1_check.py`** (exit 0 = all pass; it has failed for real during development).
   * It has its own rigorous log2: interval bounds from repeated squaring with floor and ceil,
     200 fractional bits, and no Decimal.
   * It has its own T on rationals, its own sibling-cycle enumeration and its own shadow
     construction.
   * Final run: `REFEREE CHECK: ALL PASS`, both on my orbit files and on the author's
     `data/s8.*`.

## The phase-closure lemma (R2): line-by-line

* **Step identity.** 3y' = 2^a y + s, with (a, s) = (1, 0), (2, -1), (2, +1) for residues 0, 1, 2.
  I checked each branch. So log2 y' = log2 y + a - log2 3 + η, where η = log2(1 + s/(4y)) on
  rises. Summing gives D(M) = E + Ση with E an integer, so dist(D, Z) <= Σ|η|. Correct.
* **Lower bounds on heights.**
  * A fall multiplies by 2/3, and a rise gives (4y ± 1)/3 >= y when y >= 1. So y_q >= (2/3)^q y_0,
    which uses that every earlier height is >= 1.
  * In every branch y' + 1 <= (4/3)(y + 1); on rises this is an equality. So
    y_q + 1 >= (3/4)^{M-q}(y_M + 1).
  * Then log2(y_q + 1) is at least the larger of the two lines. Because c1 + c2 = 1, the
    smallest value of that maximum over real q is exactly V: the crossing is at
    q* = log2 y_0 - log2(y_M + 1) + c2 M.
  * Hence y_q >= 2^V - 1 >= 2^{V-1} when V >= 1. Correct.
* **Bound on each η.** For s = -1, |η| = log2(1 + 1/(4y - 1)) <= 1/((4y - 1) ln 2). For s = +1,
  |η| <= 1/(4y ln 2). Both are <= 1/(3y ln 2) <= (2/(3 ln 2)) 2^{-V} = 0.9618 · 2^{-V}. There are
  M terms, q = 0..M-1. Correct.
* **Remark.** The hypothesis V >= 1 is not even needed: if V < 1 then M 2^{-V} > 1/2 >= dist.
  The table form of R2, which omits the hypothesis, is therefore also true.
* **Tests.** I tested every proof step separately, not just the conclusion:
  * the height bound, the identity D - E = Ση (with exact interval logs), and Σ|η| <= M 2^{-V};
  * on every segment, of every length up to 6L, of (1), (2 3), (4 5 7 9 6) and the 12-cycle
    through 44;
  * on 75 positive rational cycles of the sibling maps on (1/D)Z for D = 5..49, using all
    segments up to length 2L;
  * on a shadow of 8 that I built myself (period 5354, follows 300 branches, min 8.0058).

  That makes 3,240 applicable segments with 0 failures. The smallest slack is
  (M 2^{-V})/Σ|η| = 2.22, well above the proof constant 1.04. A mutation that drops the factor
  M fails on 32 segments, so the test can fail.
* **Application to 8.** If 8 has period L, R1 gives L > 2N, so the middle part has
  M = L - 2N >= 1 steps from x_N to x_{L-N} = x_{-N}. Every height is >= 8, because 1..7 lie on
  the cycles (1), (2 3) and (4 5 7 9 6). The lemma applies. Correct.
* **Does it prove too much? No.**
  * Full scans with small windows on the cycles through 4 and 44 never exclude the true middle
    length. For 4 with N = 1, nothing is excluded. For 44 with N = 2 and N = 5, the true M = 8
    and M = 2 are left open while other values are excluded.
  * On two-sided rational shadows of 8 (following 300/300 and 600/400 branches of 8, periods
    4954 and 7431), the R3-style scan stops being able to exclude after 36 to 130 steps. The lemma
    is silent at the true middle length, as it must be, because the cycle dips to height about 10.
  * Negative integers mirror the positive ones (R8, checked for |n| <= 2·10^5), and the lemma
    needs heights >= 1, so they give nothing new.
  * Consistency: V(M) = 0 exactly at M0 = log2 X_f/c1 + log2 X_b/c2 = 2,749,432.8, which is the
    cost of a dip to height 1. The threshold sits 108 steps below it, at V(M*) = 26.17. This
    matches the README's picture: past M* the middle may dip.

## R3: independent rigorous scan

My scan uses interval endpoints for log2 X_f, log2 X_b and log2 3 at 2^-200 width. It takes the
lower bound for V, uses log2 X_b in place of log2(X_b + 1) on the safe side, and takes the lower
bound for the distance. It finds:

* first non-excluded M = **2,749,325**;
* **86** non-excluded M while V >= 3;
* V(0) = 667,511.068, in agreement with the README.

The smallest distance over the excluded range is **1.652e-8**. The README and `closure_indep.py`
give 1.66e-8 / 1.661e-8. `closure_indep.py` takes log2 X from a double of size ~6.5·10^5, whose
ulp is about 1.2·10^-10, so its distance is only accurate to about 2·10^-10. Its 1e-9 margin
covers this, so the conclusion is unaffected; the quoted digits are slightly off.

## Verdicts

| claim | verdict | notes |
|---|---|---|
| R1 distinctness of x_{-8e6}..x_{8e6}, L > 16,000,000 | CONFIRMED | Independent GMP run, different key, 0 collisions, data byte-identical. |
| R2 phase-closure lemma | CONFIRMED | Proof re-derived. Holds without the V >= 1 hypothesis. Constant 0.962. |
| R3 L >= 18,749,325 | CONFIRMED | Independent interval scan gives M* = 2,749,325 and 86 non-excluded. Fix the quoted min distance to 1.65e-8. |
| R4 self-tests (168 cycles, 4/44, shadows 183/16689/24663, mutation) | CONFIRMED | Re-run matches the README. `out/closure.txt` is stale ("183, 183, 24663"); regenerate it. |
| R5 finite ⇔ word (eventually) periodic ⇔ runs ⇔ backward word | CONFIRMED | Injectivity of Psi on Z_3 and of the backward coding on Z_2; constant words only for 0 and ±1. |
| R6 transducer form, zero input = T, infinitely many states | CONFIRMED | Re-derived; random tests pass. The link to round7/rigidity relies on Konieczny's Theorem B, which is quoted and was not checked here. |
| R7 3-adic and 2-adic expansions | CONFIRMED | Re-derived both unrollings; my own check mod 3^400 and 2^{A_400} passes. Nit: A_i means two different things in §2.1 and §2.2. The sentence "8 is periodic iff the two series have the same rational sum" is muddled, since the 3-adic series always sums to 8; reword or delete it. |
| R8 T(-n) = -T(n) | CONFIRMED | |
| R9 criteria (runs, drift, mechanical 11-word, ρ(k), p(n)) | CONFIRMED_WITH_FIX | The drift values -0.0751875 and 0.0195500 check out, as do ρ(10..13) = 11648, 354598, 354598, 568756 with no return for k = 14. Fix: the displayed 2^{3.11 + c1c2 L} gives only k <= 1.963 + 0.1532 L. The sharp crossing constant is 3.0994, which does give k <= 1.96 + 0.1532 L. State 3.10, or write 1.97. L >= 92 is unaffected. |
| R10 no finite criterion certifies escape | CONFIRMED_WITH_FIX | Read literally ("finitely many ... heights"), it is false: the criterion "x_0 = 8" depends on one height, and certifies escape iff 8 escapes. The approximation theorem (quoted correctly from `perm_1932_s8.md`: 0 < T^j y - T^j 8 < ε and congruence mod M on -B..F) supports only this restated form: no criterion whose validity proof applies to all positive rational orbits, and which depends only on finitely many letters, residues and leading bits and on heights through open conditions, can certify escape. "Must use integrality at infinitely many times" is heuristic, not proved: integrality at one time already gives it at all times. Relabel that sentence as a remark. |
| R11 no log-plus-residue potential is monotone | CONFIRMED | x ≡ 0 mod 3m gives T(x) = 2x/3 ≡ 0 mod m. |
| R12 γ+ and γ-, tail < 2^-100 from j = 1194 / 1269 | CONFIRMED_WITH_FIX | Digits and thresholds reproduced. Fix wording: γ± are ε_{±N} (constant to 2^-100 after j ≈ 1200). They are not "limits" (§4): if 8 is periodic, ε drifts linearly and has no limit. |
| R13 the 11-word is mechanical on 0..8e6; backward mismatches only at j = 0, 1 | CONFIRMED_WITH_FIX | Reproduced with exact arithmetic for j < 2000 and uint64 phases beyond. Margins: forward 4.6e-7, backward 6.7e-9 (j >= 2000). Fix (§1): "the binary length of x_j equals ⌊3 + γ+ + E_j - j log2 3⌋" is off by one at every j (8 has length 4, the formula gives 3). It should read ⌊log2 x_j⌋, i.e. bit length minus 1. With that fix it holds for all j <= 8e6. 4-bit mismatches were not re-checked. |
| R14 word statistics | CONFIRMED (sample) | Re-checked: letter counts both ways, forward p(11..13), the unique missing 12-factor 022110200022, longest repeat 28 at 5116188/6588673 (no repeat of length 29), longest run 16, run histogram head, 5,332,692 runs, and the ~15% probability remark. Labelled EVIDENCE as an interpretation, which is correct. |
| R15 escape of 8 OPEN | CONFIRMED | Honest. |

## Other honesty points (minor)

* Facts (N), (S) and (P) are used but never defined in this README. (P), "two-logarithm bounds
  exclude the structured mechanism", comes from `round7/orbit8`, which itself calls related
  points a sketch. It is used only in remarks; keep it out of anything labelled PROVED.
* §1: "nothing better holds among the forward 8M iterates" ignores pairs near the end of the
  computed word, where agreement modulo 3^29 cannot be read from the letters. It is a small
  overstatement.
* Abstract item 4: "has no finite or simpler description". "Simpler" is rhetoric. What is proved
  is the narrower statement that no finite letter-to-letter transducer computes Psi.
* "Re-derived independently" for `closure_indep.py`: it is an independent float recomputation
  from the same meta data and the same lemma, not an independent derivation. My scan above now
  provides a genuinely independent, rigorous one.

## needs_repair

Yes, but only for the textual fixes listed. Make these changes:

* restate R10;
* fix the §1 off-by-one;
* fix the R9 constant;
* drop "limits" for γ±;
* regenerate `out/closure.txt`;
* correct the min distance to 1.65e-8.

R1, R2 and R3, the folder's main new results, are confirmed as stated.
