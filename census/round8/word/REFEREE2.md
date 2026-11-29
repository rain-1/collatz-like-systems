# Referee report 2 on `census/round8/word` (second pass, after the REFEREE1 repair)

Referee: independent second pass, 29 Nov 2026. I did not edit the author's files and did not
commit. My check script is `referee2_check.py`. I wrote it from scratch, and it imports nothing from
the author's scripts or from `referee1_check.py`. Every program ran under
`ulimit -v 4000000; nice`, one at a time. Nothing under `data/` was regenerated.

## Summary

The folder does **not** decide the orbit of 8, and it does not claim to (R15 OPEN). Its main new
result still stands:

* **(R2) the phase-closure lemma.** I re-derived it line by line.
* **(R3) if 8 is periodic, then L >= 18,749,325.** My own rigorous scan reproduces it. The scan
  uses fixed-point atanh logarithms, which are neither Decimal nor REFEREE1's squaring method.

Every REFEREE1 item was resolved honestly. I found no GAP and nothing WRONG. A few nits remain
(listed below). None of them needs a repair.

## Audit of the REFEREE1 items

| REFEREE1 item | resolved? | how I checked |
|---|---|---|
| R10 overreach ("finitely many ... heights"; the counterexample "x_0 = 8") | yes | The old wording is withdrawn explicitly in §3.3 and in the table. It is restated for *finite-open* criteria. The proof (residues kept by the congruence, leading bits kept by one-sided approximation, open conditions kept by small ε) is correct. The quoted theorem matches `results/perm_1932_s8.md` ("Approximation on any fixed finite part of the orbit of 8") word for word: nonintegral, positive, periodic, cycle strictly above 8, denominator coprime to 6M, 0 < T^j y - T^j 8 < ε and congruence mod M for -B <= j <= F. It is labelled as quoted, not re-proved |
| "must use integrality at infinitely many times" | yes | Downgraded to a heuristic remark; used in no PROVED item |
| §1 off-by-one (bit length vs ⌊log2⌋) | yes | My exact-phase check of all 8·10^6 positions: 0 forward mismatches; backward fails only at j = 0. Exact P-bit recheck for j < 1300 |
| R9 constant 3.11 | yes | K = 3.099400. The bound k <= 1.96 + 0.1532 L holds for every L <= 2·10^5 (my loop; the author's goes to 10^5). The slope and intercept margins (1.955504 < 1.96, 0.1531780 < 0.1532) cover larger L. A run of 16 gives L >= 92 |
| γ± called "limits" | yes | Every occurrence now reads γ± := ε_{±N}, "not limits" (grep) |
| stale `out/closure.txt` | yes | It now shows [183, 16689, 24663], 73,283 tests, 30,912 non-silent, 0 failures, 2,749,325 and 86. A fresh `closure.py` run inside `check_all.py` agrees |
| min distance 1.66e-8 | yes | My scan gives 1.65222e-8 at M = 336,290, the same as both author scripts |
| "independently re-derived" for `closure_indep.py` | yes | Reworded to "second code path, same lemma and data" |
| R7 muddled sentence; A_i clash | yes | Withdrawn; the backward weights are renamed F_i |
| facts (N), (S), (P) | yes | Defined at the top with sources. (P) is marked as used only in remarks, which is true |
| §1 "nothing better among the 8M iterates" | yes | Restricted to j <= 8·10^6 - 29. My numpy sort finds no repeated 29-factor |
| "no finite or simpler description" | yes | Narrowed to letter-to-letter transducers |
| R13 4-bit mismatches not rechecked | now rechecked | Forward [1, 2, 3, 4] and backward [0, 1, 2, 88], over all j, by my own code |

## What I ran

1. **`check_all.py`** (numpy venv): ALL CHECKS PASS in 4 min 26 s. This covers windows,
   transducer, phases, check_words, closure, closure --mutate and closure_indep.
   * Side effect: it recompiles `gen` and `wordstats` and rewrites `data/s8.two` (deterministic
     content).
2. **`referee1_check.py`**: REFEREE CHECK: ALL PASS (20 s).
3. **`referee2_check.py`** (mine): `REFEREE2 CHECK: ALL PASS` (about 25 s).
   * `--mutate` drops the -c1c2 M term from V. The lemma tests then fail on 5,106 segments, and
     2,705 true periods of cycles or shadows would be "excluded". So the script can fail.
   * During development it also failed for real. A float-tolerance bug in my height check showed
     up on a 56-bit integer segment, and I fixed it by comparing in the log domain. A false alarm
     on meta tops that equal 1 + k/8 exactly came from small exact integers, and I restricted
     that check to values with more than 53 bits.

What `referee2_check.py` does:

* **[A] Map facts.**
  * T^{-1}T = TT^{-1} = id and T(-n) = -T(n) for |n| <= 10^5.
  * The cycles (1), (2 3), (4 5 7 9 6) and the 12-cycle through 44.
  * 1..7 lie on the three small cycles, so every point of the orbit of 8 is >= 8. This is the
    "heights >= 1" hypothesis the application needs.
* **[B] Every step of the proof of R2, checked separately.**
  * The steps: dist(D, Z) <= Σ|η|; y_q >= 2^V - 1 (checked as log2(y_q + 1) >= V); and
    Σ|η| <= M 2^{-V}.
  * Data: every segment of length up to 3L of the four integer cycles, and every segment of
    length up to 2L of 74 positive rational cycles of the sibling maps (words of length <= 7).
    For these I used my own fixed-point computation with a fixed denominator, all heights >= 1.
    I also used 300 random integer segments.
  * Result: 6,880 segments, 2,812 with V >= 1, 0 failures, minimum slack 2.217. REFEREE1 found
    2.22.
* **[C] The R3 argument itself, run on objects whose periods are known.**
  * All rotations and window splits of (1), (2 3), the 4-cycle and the 44-cycle.
  * A third of the sibling cycles.
  * Two shadows of 8 built by my own construction: a randomised real walk back to (8, 8.01),
    then the exact fixed point. They follow the first 300 and 900 branches of 8 from above, with
    all heights >= 8. Periods 4,769 and 4,585, denominators of about 7,500 bits.
  * "Data-like" splits with both windows inside the copied prefix.
  * Result: 19,266 tests, 4,596 not silent, **no true period excluded**. In particular the
    argument does not "prove" that 4 or 44 escapes. With symmetric windows N = 0..2 (cycle of 4)
    and N = 0..5 (cycle of 44), the true middle M = L - 2N is never excluded, although other M
    are.
* **[D] Small exact checks.**
  * Cylinder property for k <= 8, and the backward 2-adic version for E <= 12.
  * The transducer identity T^j(n) = T^j(n mod 3^j) + 2^{E_j}(n div 3^j).
  * Both expansions of R7, mod 3^3000 and mod 2^{F_3000}.
  * The R9 crossing, by brute force over p.
  * x >= 3^k - 1 for a maximal run of length k.
  * The drifts -0.0751875 and 0.0195500, R11, and the continued fraction of α.
* **[E] Orbit data.**
  * I recomputed x_0..x_150000 and x_-1..x_-150000 in Python. Letters, bit lengths and low 64
    bits agree with `data/`.
  * These 300,000 values are pairwise distinct under a different key (bit length, x mod 2^89-1).
  * I walked back 25,000 steps from x_N and forward 25,000 steps from x_-N, starting from
    `s8.end`. The results agree with the last letters and meta records in each direction.
  * I did **not** redo the full 8M-step distinctness. That rests on `windows.py` and on
    REFEREE1's independent GMP run (`reforb.c`), which was kept in a session scratchpad and is
    not in the repo.
* **[F] R3: my own rigorous scan.**
  * Method: P = 420-bit atanh logarithms, an error budget of 2^40 ulp per logarithm, and
    log2 X_b in place of log2(X_b + 1), which errs on the safe side.
  * Results: **M\* = 2,749,325**, **86** non-excluded M while V >= 3, **0 borderline** comparisons
    (none within 1e-6 of the threshold), and the minimum distance 1.65222e-8 at M = 336,290.
  * V(0) = 667,511.068, and V = 0 at M0 = 2,749,432.8. A shadow that copies ±N of 8 and dips to
    about 8 needs M >= 2,749,420 > M\*. So the excluded range is consistent with the shadows of
    8. The lemma does not exclude what a rational shadow does.
* **[G] R12/R13.**
  * γ+ = 0.0357887138340172210755060... and γ- = -0.01511731920366894378879..., recomputed from
    `s8.end` with my logarithms and E_N, F_N summed from the letters.
  * The rigorous tail bound falls below 2^-100 from j = 1194 forward and j = 1269 backward.
  * The meta "top" field matches my exact 60-bit tops for j < 3000. No top of a value with more
    than 53 bits equals a bin boundary, so double rounding cannot flip a prefix.
  * Over all 0..8·10^6 in each direction, with phases at 2^-64 resolution:
    * the forward 11-word is exactly mechanical, and the backward one differs only at j = 0, 1;
    * the ⌊log2⌋ formula holds everywhere except backward j = 0;
    * the 4-bit mismatches are as claimed.
  * The margins after j = 1300 are 4.57e-7 / 4.00e-9 forward and 6.74e-9 / 2.91e-9 backward.
* **[H] R14 sample.**
  * Letter counts both ways.
  * Forward p(11), p(12), p(13).
  * The unique missing 12-factor, 022110200022.
  * No repeated 29-factor, and the repeat of length exactly 28 at 5116188 / 6588673.
  * The backward repeat of length 31 at 112502 / 7717963.
  * The longest run, 16 letters of 2 at position 3936481, and the head of the run histogram.
  * ρ(10..13) = 11648, 354598, 354598, 568756, with no return of the 14-prefix.

## Line-by-line notes on the PROVED items

* **R2.**
  * The step identity 3y' = 2^a y + s, with (a, s) = (1, 0), (2, -1), (2, +1), gives
    D(M) = E + Ση with E an integer.
  * y' >= (2/3)y holds on every branch for y >= 1, and y' + 1 <= (4/3)(y + 1).
  * Over q ∈ [0, M], the minimum of max(log2 y_0 - c1 q, log2(y_M + 1) - c2(M - q)) is at
    least c2 log2 y_0 + c1 log2(y_M + 1) - c1c2 M. The crossing gives equality, and endpoint
    minima are larger.
  * The two lines bound y_q and y_q + 1 respectively, so y_q >= 2^V - 1 >= 2^{V-1}.
  * Each term: |η| <= 1/((4y - 1) ln 2) <= 1/(3y ln 2) <= (2/(3 ln 2)) 2^{-V}, and there are M
    terms.
  * Correct. As REFEREE1 noted, the hypothesis V >= 1 is not even needed.
* **R3.** R1 gives L >= 2N + 1, so the middle has M >= 1 steps from x_N to x_{L-N} = x_{-N}, with
  all heights >= 8. Correct.
* **R5–R8, R11.** Re-derived; correct.
  * For R6 I read "no finite letter-to-letter transducer computes Psi on the cylinders through 8"
    as "on the full cylinders r_j + 3^j Z_3". In that reading the residual functions after the
    prefixes of 8 are pairwise distinct, so no deterministic, or synchronous-rational causal,
    realisation has finitely many states.
  * On the single input 8 the statement would be equivalent to the open problem. The README does
    not claim that.
* **R9.**
  * x_p + 1 <= 9(4/3)^p and x_p <= 8(3/2)^{L-p}. The crossing constant is
    K = c1 log2 9 + 3c2 = 3.0994.
  * A maximal run of length k at x forces x >= 3^k - 1.
  * The drift is L log2 3 - E_L ≠ 0. A mechanical word of irrational slope is not periodic.
    ρ(k) <= L and p(n) <= L.
  * All correct.
* **R10.** Correct as restated, given the quoted theorem. The theorem is not re-proved in this
  folder; I re-proved neither it nor its source. My two shadows are instances of its qualitative
  content: they follow the letters, stay above 8 and approach from above.

## Verdicts

| claim | verdict | notes |
|---|---|---|
| R1 x_{-8e6}..x_{8e6} distinct, L > 1.6·10^7 | CONFIRMED | Sampled independently (prefix 150k each way with a new key; endpoints walked back 25k each way). The full run is REFEREE1's |
| R2 phase-closure lemma | CONFIRMED | Re-derived; every proof step tested on 6,880 segments; mutation detected |
| R3 L >= 18,749,325 | CONFIRMED | Own fixed-point atanh scan: M* = 2,749,325, 86, 0 borderline, min dist 1.65222e-8. The number is superseded if `../cycle_equation` Theorem C (L > 3·10^8, not checked by me) stands, as the README says honestly |
| R4 self-tests | CONFIRMED | Re-run; own independent tests on the 4- and 44-cycles, 74 sibling cycles and two own shadows: no true period excluded |
| R5 finiteness ⇔ word periodicity | CONFIRMED | |
| R6 transducer, zero input = T, infinitely many inequivalent states | CONFIRMED | Read on full cylinders (see note). Link to `round7/rigidity` honestly marked as modulo Konieczny's Theorem B |
| R7 3-adic / 2-adic expansions | CONFIRMED | Own check mod 3^3000 and 2^{F_3000} |
| R8 T(-n) = -T(n) | CONFIRMED | Negative integers give nothing new; the lemma needs heights >= 1 |
| R9 criteria and run bound | CONFIRMED | Constant fix verified; checked to L <= 2·10^5 |
| R10 finite-open criteria cannot certify escape | CONFIRMED | Quoted theorem checked against its exact source statement |
| R11 no log-plus-residue potential | CONFIRMED | |
| R12 γ±, tail < 2^-100 from 1194 / 1269 | CONFIRMED | Digits and thresholds reproduced |
| R13 mechanical 11-word, ⌊log2⌋ formula, 4-bit codings | CONFIRMED | All 8·10^6 positions each way, plus exact for j < 1300 |
| R14 word statistics (EVIDENCE as interpretation) | CONFIRMED (sample) | |
| R15 escape OPEN | CONFIRMED | |

## Nits (no repair needed)

* **§4.** "D(M) ≡ (γ- - γ+) - Lα (mod 1) up to the rounding inside the two windows". With
  γ± := ε_{±N} the congruence is exact: log2 x_{±N} = 3 ± (integer) ∓ N log2 3 + γ±. The qualifier
  can go.
* **R2 in the table.** "rationals >= 1" should say "points of a T-orbit of rationals (denominators
  prime to 3) with all heights >= 1", as in §4.
* **§4 / `closure.py`.** "A margin of 2^{40} units (2^{-260}) is kept" describes a lower cutoff on
  dist, not a subtracted margin. This is harmless: the actual fixed-point errors are below 2^-270
  and the smallest dist is 1.65·10^-8. The final comparison is a float comparison with margins
  1e-9 (log) and 1e-6 (V). My scan shows no case within 1e-6.
* **Abstract item 1.** "REFEREE1 reproduced the orbit with its own GMP generator". That generator
  is not in the repo, so a reader can only rely on the report.
* **Observation, not a fix.** The lemma turns 2N steps into about 2.34N. `../cycle_equation`
  Theorem B gets only +1.14·10^6 over F + B = 3·10^8, because it allows small heights through a
  harmonic sum. Applied to the Theorem C windows (12,262,810 and about 12,737,284 bits), this
  folder's lemma would put M0 near 5.2·10^7, so plausibly L ≳ 3.5·10^8. This is an estimate
  only; I did not scan it.

## needs_repair

**No.** Every claim is CONFIRMED, and the REFEREE1 repairs are complete and honest.
