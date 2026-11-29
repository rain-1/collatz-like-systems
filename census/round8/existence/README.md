# Round 8, lens "existence": can we prove that SOME orbit of the 1932 permutation is infinite?

**Outcome: no infinite orbit was proved, for T or for any sibling.** The orbit of 8 is not
decided. What is new:

1. Every 3:2-type sibling in the census (perm_1932, perm_1932inv, perm_b, perm_c, perm_swap,
   flipT) and every one of the 12 3:2 maps of round 7 is T itself, acting on the integers or on
   rationals with denominator 5 or 7. For these maps the lens is one question: does T have a
   non-periodic rational point? The two other census permutations, **perm_d_s3 and swT9_s8, are
   not of this form** and are treated separately (Proposition 3').
2. Two of the three mechanisms that have produced provably infinite orbits elsewhere are
   proved impossible for all eight census permutations: no preimage (they are bijections) and the
   Simons trap (Propositions 3 and 3'). The third, bounded-cofactor runs as in poly1932, is proved
   impossible for T on any lattice (1/D)Z, modulo Mahler's S-unit theorem (Proposition P). The
   claim that these three mechanisms are the only ones known is a survey remark (EVIDENCE).
3. A counting theorem: if every integer is periodic, the cycles through [1, N] contain at least
   0.0084 N log2 N − 2N integers in total. It is a real constraint but not a contradiction, and it
   says something only for N > 2^357 (it beats the trivial bound N only there).
4. Finite and conditional relations between the orbits of 8, 14, 40, 64, 80 and 82. After the
   revision the windows are 10^7 steps in each direction, so any relation b = T^k(a) between two
   of them, or a return of one of them, needs |k| > 2·10^7 (Proposition 5a').

Written by an agent; refereed once (`REFEREE1.md`); no human review. Proofs are in `THEORY.md`.
Exact checks: `python3 check_existence.py` (quick, about 15 s) and `--full` (2,000,000-step
windows, a few minutes; it rewrites `scratch/chk_*`), and `python3 check_revision.py` (about 1 s)
and `--full` (reads the 10^7-step windows in `scratch/w1e7/`). All exit 0; outputs are in
`check_quick.out`, `check_full.out`, `check_revision.out` and `check_revision_full.out`. Every
section has a mutation test that must fail.

## Results

| id | statement | status | where |
|---|---|---|---|
| Thm 1a | T is odd: T(-n) = -T(n). Negative integers give nothing new; -8 escapes iff 8 escapes | PROVED | THEORY §1; check A |
| Thm 1b | Each of the 12 3:2 maps equals x -> f + D T((x-f)/D) with D in {1, 5, 7} (6, 4 and 2 maps). So their orbits are T-orbits of rationals with denominator 1, 5 or 7. The cases perm_swap = T_5 and perm_b = T(x+1)-1 were already proved in `../../results/perm_swap_s8.md` and `../../results/perm_b_s7.md` | PROVED; identity checked for \|x\| <= 3000 | §1; check A |
| census list | Of the eight census permutations, six reduce to T (also flipT = T(x+3)-3, perm_c = T_5^{-1}, perm_1932inv = T^{-1}); perm_d and swT9 do not | PROVED (identities); non-reduction checked for \|f\| <= 30, D in {1,5,7,11,13,35} | §1; check R1 |
| Remark 1 | General 3:2 permutations of Z correspond to centre triples (f; f+u, f+v) with u, v prime to 6 and u+v = 0 mod 12. The symmetric ones are the T_D. Asymmetric ones (e.g. centres 0, 1, 11) exist, are not affinely conjugate to any T_D, and are not in the census | PROVED (elementary); behaviour EVIDENCE (`asym_survey.out`) | §1 |
| Thm 2 | For all 12 maps and every m prime to 6, the residue blocks mod m are the <2,3>-orbits mod gcd(D, m): one block, or the class f + DZ and its complement. For perm_swap this was already proved (`../../lhf/perm-swap-c/CLS-047.md`, Theorem A); new for the other maps | PROVED; union-find check for m < 400 | §2; check C |
| Cor 2 | For all 12 maps: every 2^x 3^y-automatic forward-closed set is (P \ F2) ∪ F1 with P in {∅, N_0, f + DZ, its complement}, F1 ⊆ N_0 \ P and F2 ⊆ P finite unions of cycles. No seed of any of the 12 maps has a 2^x 3^y-automatic separator | PROVED mod Konieczny Thm B (via round 7) | §2 |
| Prop 3 | For no 3:2 permutation of Z is there a nonempty set (union of classes mod M) ∩ [N, ∞) that is forward closed and on which the map increases (the Simons mechanism) | PROVED | §3 |
| Prop 3' | The same for perm_d (direct proof), swT9 (from the refereed strong connectivity theorem `../../advance/swT9-connect/theorem.md`) and the inverse of every 3:2 permutation (perm_1932inv, perm_c) | PROVED | §3; check R2 |
| Prop P | An orbit of T in (1/D)Z whose run cofactors m_i (normal form n = c + 3^k m) are bounded is finite. So the poly1932 mechanism is impossible over Z | PROVED mod Mahler's S-unit theorem (quoted from memory) | §3; check R4 |
| §3 table | The three mechanisms known to give provable infinite orbits (no preimage; Simons trap; bounded-cofactor runs in characteristic 2), and that these are all the known ones | Remark, EVIDENCE (survey). Exclusions: rows 1, 2 PROVED; row 3 PROVED mod Mahler, only in its bounded-cofactor form | §3 |
| Thm M1 | \|∪_{j<=J} T^j[1,N]\| = N m_J + O(4^J + 2^J), m_J = E max_{j<=J} M_j for the mean-one martingale of slopes 2/3, 4/3 | PROVED; checked exactly for J <= 8 | §4; check M |
| Lemma M2 | m_J >= 0.0212 J - 1.83 (optional stopping under the tilted measure plus Chebyshev). Numerically m_J ≈ 1 + 0.05 J | PROVED / numerics EVIDENCE | §4 |
| Cor M3 | If every positive integer is periodic, the cycles meeting [1,N] have total length >= 0.0084 N log2 N - 2N. The bound is positive only for N > 2^238 and exceeds N only for N > 2^357 | PROVED | §4; check R3 |
| Prop 5a | No two of the orbits of 8, 14, 40, 64, 80, 82 meet within ±2·10^6 steps; none returns | PROVED (finite) | §5; check W --full |
| Prop 5a' | The same within ±10^7 steps: any relation b = T^k(a) between two of the six, or a return T^k(a) = a, needs \|k\| > 2·10^7 | PROVED (finite) | §5; check R5 --full |
| Prop 5b | For a, b not on one forward orbit, a 2^x 3^y-automatic forward-closed set containing a but not b exists iff a or b is periodic. So if the six seeds are aperiodic (expected, not proved), no such set separates any two of their orbits; if one were periodic its cycle would separate it | PROVED mod Konieczny | §5 |
| Prop 5c | Three funnels into the orbit of 8. If the orbit of n in {14, 40, 64, 80, 82} has a 17-window missing the prefix 1110, a 65-window whose count of the prefix 11 is not 26 or 27, or a 5-smooth rise, then n is on the orbit of 8 | PROVED (from theorems in `../../results/perm_1932_s8.md`) | §5 |
| Ledger | Where the 56 rises with 19-smooth x·T(x) lie: 5 on the small cycles, then 11 on the orbits of 8 and 14 each, 4 on that of 40, 2 on 64, 2 on 80, 1 on 82, and 20 on none of the six windows | finite facts (checked) | §5; check W |
| lens (1) | an infinite orbit for any sibling | OPEN | §3 |
| lens (2) | a counting or parity proof that not all orbits are finite | OPEN; stall in §4 | §4 |
| lens (3) | any separation, e.g. "14 is not on the orbit of 8" | OPEN | §5 |

## What distinguishes the maps that yield from T (lens 1)

The 3:2-type census siblings reduce to T: negative integers via oddness, the 12 3:2 maps via
Theorem 1b onto lattices (1/D)Z, and flipT, perm_c and perm_1932inv by the identities above. The
asymmetric permutations of Z are new siblings outside the census. They have the same
obstructions (Proposition 3 covers them); the survey shows small cycles and many seeds with no
return, just like T. perm_d (a 2:5 map) and swT9 (T followed by a swap mod 18) are genuinely
different maps; for them only the first two obstructions are proved.

The three features that have made infinite orbits provable (a survey, EVIDENCE), with the
reason each is absent:

* **No preimage** (shiftT, F_t). All eight census permutations are bijections.
* **Divisible moduli** (Simons). Propositions 3 and 3' rule this out: the image of a rising
  class meets every class of the falling modulus (for T: a class mod 4 meets every class mod 3;
  for perm_d: a class mod 5 meets both classes mod 2; for swT9: strong connectivity).
* **Bounded-cofactor runs in characteristic 2** (poly1932). Proposition P rules out the integer
  analogue for T on every lattice (1/D)Z, using Mahler's theorem that u + v = 1 has finitely many
  solutions in S-units. It does not rule out other arguments that might use the Frobenius
  structure; that phrase is not a mathematical statement and is not claimed.

Beyond those, Corollary 2 rules out every 2^x 3^y-automatic certificate (not every regular
language: other bases such as 5 are not covered) for the 12 maps. The exact-time connection
theorem of `perm_1932_s8.md` rules out every congruence certificate for T itself; for D = 5, 7
the classes do not connect across f + DZ, and Theorem 2 describes exactly what is closed.

## Where each attempt stalled

* **Rational orbits (lens 1).** For a point p/D of period L with R rises, D must divide
  3^L - 2^{L+R}. This restricts L (for example, a denominator divisible by 7 forces an even period),
  but it never excludes every L. Rationals with even denominator flow into the bijective part in
  finitely many steps. Neither observation produces an infinite orbit.
* **perm_d and swT9 (lens 1).** The Simons trap is excluded (Prop 3'); no analogue of Proposition
  P was attempted for perm_d, and for swT9 the normal form (N) fails because the swap breaks the
  scaling about the centres.
* **Counting (lens 2).** Corollary M3 bounds the total length of cycles from below, and only for
  N > 2^357. A contradiction would need an upper bound of order o(N log N), and the only height
  and length relation known runs the other way: the minimum of a cycle of length L is at most
  C L^κ (only sketched, in `../../round7/orbit8/README.md`). Structurally, Haar × Lebesgue on
  Z_6 × R_{>0} is exactly T-invariant (proved). Heuristically this is the flux balance at every
  depth, so finite-pattern statistics should not tell an all-periodic world from an escaping one;
  this is a heuristic, not a theorem. The count-law machinery of rounds 5 and 6 does not apply: it
  needs contraction, and here both time directions drift upward.
* **Separations (lens 3).** Separating two orbits needs a T-invariant set containing one and not
  the other. By 5b such a set is never 2^x 3^y-automatic unless one orbit is a cycle. The
  smooth-rise ledger is an exact invariant of each orbit, but it is not computable from finite
  data. The funnels of 5c turn "n is on the orbit of 8" into "the orbit of n eventually shows one
  of three exceptional patterns". That is a reformulation, not a decision. Extending the windows
  to 10^7 steps (5a') only pushes the finite bound.

## Revision after REFEREE1

The referee confirmed the mathematics of Theorems 1, 2, M1, Lemma M2, Corollary M3, Proposition 3
and Propositions 5a to 5c, found one WRONG statement and one GAP, and asked for several fixes.
Each is handled as follows.

| referee item | verdict | what was done |
|---|---|---|
| README outcome (1), "all census siblings reduce to T" | WRONG as worded | **Withdrawn and corrected.** Restricted to the six 3:2-type census permutations. perm_d_s3 and swT9_s8 are named as not covered by Theorem 1, Theorem 2, Corollary 2 or Proposition 3. New Proposition 3' proves the Simons-trap exclusion for both. Check R1 verifies the six identities and the non-reduction of the other two |
| §3 table "PROVED (each exclusion)"; fact (P) undefined | GAP | The table and the trichotomy are relabelled a survey Remark (EVIDENCE). Fact (P) is now Proposition P, stated precisely and proved from Mahler's S-unit theorem (quoted from memory, reference given). It excludes only the bounded-cofactor mechanism; "the mechanism is absent" is removed as a mathematical claim. Check R4 verifies the normal form and the link identity it uses, with a mutation |
| Cor M3, "about 0.0084 N log2 N" | fix | The range is stated: positive only for N > 2^238, non-trivial (> N) only for N > 2^357. Check R3 |
| Thm 1b credit | fix | perm_swap_s8 (S(5y) = 5T(y)) and perm_b_s7 (B = T(x+1) - 1) are cited as the earlier proofs |
| Thm 2 "upgrades round 7 Cor 2 for perm_swap" | fix | Withdrawn as a novelty claim; CLS-047 Theorem A already proves it. Theorem 2 is new only for the other maps |
| Cor 2 statement | fix | F1 ⊆ N_0 \ P and F2 ⊆ P added; the proof now says where the disjointness is used |
| "rule out every regular-language or congruence certificate for all 12 maps" | overclaim | Reworded: 2^x 3^y-automatic only (Cor 2); congruence certificates for T only (exact-time connection), with the D = 5, 7 structure described by Theorem 2 |
| README "no automatic invariant separates any two of the six orbits" | fix | Made conditional on the seeds being aperiodic, as in THEORY |
| §4 stall paragraph | fix | The conclusion from Haar × Lebesgue invariance is labelled a heuristic. "Heights at most C L^κ" now reads "the minimum is at most C L^κ", and its sketch-only status is stated |
| check_existence.py docstring | minor | "about a minute" corrected to "about 15 s" |

Beyond the repairs, the windows were extended from 2·10^6 to 10^7 steps in each direction
(Proposition 5a'; `orbitwin.c` unchanged, compiled to `scratch/orbitwin_r2`, outputs in
`scratch/w1e7/`, final heights in `runs/log_1e7.txt`).

## Honest limits

* Cor 2 and 5b depend on Konieczny's Theorem B (arXiv:2209.09588), through round 7. Its statement
  was checked there; its proof was not checked by anyone here.
* Proposition P depends on Mahler's S-unit theorem (Math. Ann. 107, 1933), quoted from memory;
  the source was not consulted in this round.
* Proposition 3'(b) depends on the refereed swT9 strong connectivity theorem in
  `../../advance/swT9-connect/theorem.md`, whose proof was read but not re-derived here; check R2
  re-verifies its finite input (F1).
* Simons (arXiv:2205.10582) was read in the source for §5.4 (the P(2,6,5,3) mechanism) and §1.1
  (8, 14, 40, 64, 80, 82 as computational, unproved minima of divergent trajectories). The Kohl
  rcwa literature was searched only briefly, and no theorem giving infinite cycles for T-like
  permutations was found. Novelty of Theorems 1b, 2 and M1 to M3 was not checked against the
  literature. The survey Remark of §3 is only as complete as that search.
* Lehmer's Table A completeness for 19-smooth consecutive pairs is quoted as in
  `../../checks/perm_1932_smooth_rises.py`, not re-derived.
* The constants in Lemma M2 and Cor M3 are deliberately crude (Chebyshev), which is why Cor M3
  only bites for N > 2^357. The true slope of m_J appears to be about 0.05 per step (EVIDENCE).

## Files

* `THEORY.md`: statements and proofs (revised sections are marked "Revision after REFEREE1").
* `check_existence.py`: exact checks A (maps, conjugacies, oddness), C (blocks), M (Theorem M1
  and Lemma M2), W (windows, disjointness, smooth-rise ledger). Outputs in `check_quick.out` and
  `check_full.out`.
* `check_revision.py`: checks R1 (census list), R2 (Prop 3'), R3 (Cor M3 range), R4 (Prop P
  inputs), R5 (`--full`: the 10^7 windows). Outputs in `check_revision.out` and
  `check_revision_full.out`.
* `orbitwin.c`: GMP iterator of T and T^{-1} that writes value hashes and small values.
* `asym_survey.py` and `asym_survey.out`: EVIDENCE on asymmetric 3:2 permutations.
* `runs/`: small-value logs (`w_*.small`, every value below 2^40 with its time) of the 10^7-step
  windows (they replace the 2·10^6-step logs, of which they are extensions), `log.txt` (final
  heights at 2·10^6 steps) and `log_1e7.txt` (final heights at 10^7 steps: 815,066 to 848,758 bits).
* `scratch/`: working files; `scratch/w1e7/` holds the 10^7-step hash files (about 960 MB;
  regenerate with `nice scratch/orbitwin_r2 <seed> 10000000 <±1> scratch/w1e7/w_<seed>_<±1>`).
* `REFEREE1.md`, `referee1_check.py`: the referee's report and independent checks.

## Revision after REFEREE1 of 29 Nov (applied by the coordinating session)

The referee found no gap or error. Its wording corrections, which override earlier text:
* Outcome (1): six census permutations reduce to "T or its inverse" (perm_c and perm_1932inv are
  inverses), not to "T itself".
* That perm_d and swT9 do not reduce to T is only checked here; a one-line proof by slopes and
  affineness mod 3 exists but is not written out.
* Prop 5c: the funnels avoid the other windows for ±10^7 steps (the text said ±2·10^6).
* The numerical check of Theorem M1 is informative only for J <= 6, since 4^J reaches N m_J.
* `check_revision.py --full` needs about 3 GB in its R5 section; quick mode also rewrites
  `scratch/chk_*`.
