# Referee report 1: round8/existence

**Overall.** I re-derived every proof in `THEORY.md` line by line, and no claim decides the orbit
of 8 or proves an infinite orbit. The mathematics of Theorems 1, 2, M1, Lemma M2, Corollary M3,
Proposition 3 and Propositions 5a to 5c is correct. One headline statement is **wrong as
worded**: README outcome (1) and §"What distinguishes" say that *every* census sibling is T on a
lattice. The census also lists perm_d_s3 (CLS-046) and swT9_s8 (CLS-055), and neither is a 3:2
map or a translate of any T_D. Several labels and stated bounds also need fixes (listed below).
**needs_repair: yes.**

## Checks run

* `python3 check_existence.py` (quick) and `--full`: both exit 0, and their outputs match
  `check_quick.out` and `check_full.out` line for line. Note that `--full` rewrites
  `scratch/chk_*` in the author's folder. I ran it as instructed and changed no author file.
* `python3 referee1_check.py [--full]` was written from scratch and shares no code with the
  author (it imports nothing from `checks/`). Both modes exit 0. Quick takes about 17 s; full
  takes a few minutes on 12 processes. It can fail: when I swapped T's rising constants, sec1
  reported 11 failures. One of my own negative controls (wrong limit N m_{J-1}) failed at
  N = 4·10^4 because it was too weak there, so I moved it to N = 3·10^5.

What it does independently:
* It enumerates the 12 maps by brute force from Definition 1, not from a formula. It solves for
  their centres and checks R(x) = f + D·T((x-f)/D) with its own rational T, defined through the
  centres 0, ±1, for |x| ≤ 2500.
* It checks the Remark's permutation criterion against a direct bijectivity test on all 810
  permutations among 3·13³ constant choices (120 of them symmetric).
* It computes blocks by BFS for m < 500 prime to 6, on all 12 maps.
* It searches for Proposition 3 traps by a greatest-fixed-point computation over unions of
  classes, for M ≤ 72, on T, T_5, T_7 and the asymmetric map (0, 1, 11). The positive control
  is Simons' P(2,6,5,3), where it does find the trap.
* It tests the rational-period remark on 3000 random words.
* It computes m_J exactly by brute force for J ≤ 12, and |U_J(N)| through the backward
  characterisation, which it cross-checks against forward unions.
* It runs Python big-integer windows of ±2·10^6 steps hashed modulo the prime 2^64 − 59, a
  different hash from the author's 2^61 − 1.
* It recomputes the 19-smooth set, the 167 consecutive pairs and the 56 rises.
* It verifies the funnel premises: the chain 38 → … → 8, T^53(4055) = 8, B65(62) = B65(4055) =
  28, B65(129) = 26, T^4(20) = 8, a sample of the four-bit theorem, and the cycles (1), (2 3),
  (4 5 7 9 6) and the 12-cycle through 44.

## Attack on the known cycles, negatives, siblings and rational shadows

No claim proves an orbit infinite, so nothing can wrongly make 4 or 44 escape.
* Proposition 3 is consistent with the cycles. A cycle is forward closed but not increasing,
  and no finite set has the form P ∩ [N, ∞).
* Proposition 5b, applied to a = 4 or a = 44, correctly *produces* a separator (the cycle).
* Funnel 5c(ii) would be false for n = 44, because 62 lies on 44's cycle and 8 does not. The
  statement is restricted to n ∈ {14, 40, 64, 80, 82}, and the proof uses that restriction, so
  it is correct. I checked this control explicitly.
* On negative integers, T(−n) = −T(n) holds on Z and on rationals, and the orbit of −8 is the
  negative of the orbit of 8 for 3000 steps.
* The rational periodic shadows of 8 are consistent with Theorem 1(c), which preserves the
  denominator, and with the D | 3^L − 2^{L+R} remark, which I verified on random rational cycles.
  No integer-only argument (5c, M1) is applied to rationals anywhere in the folder.

## External statements

* **Simons, arXiv:2205.10582.** I fetched the paper myself. §1.1 reads "computational evidence
  (no proof) … 8, 14, 40, 64, 80, 82, ⋯ are minima of different divergent trajectories". §5.4
  defines P(2,6,5,3): 6n ↦ 3n, and the ten other classes mod 12 go onto the non-multiples of 3
  mod 15. The section states infinitely many divergent trajectories. The folder quotes both
  correctly. My trap search reproduces the mechanism, with the non-multiples of 6 as an
  increasing invariant set.
* **Konieczny, Theorem B.** It is used through round 7, where a referee checked the statement
  against the source. This is disclosed. The Main Theorem there, with F1 ⊆ N0∖P and F2 ⊆ P, does
  cover all 12 maps.
* **Lehmer's Table A.** I recomputed 167 consecutive 19-smooth pairs with largest
  (11,859,210, 11,859,211) up to that bound. Completeness beyond the bound is quoted. The counts
  agree with OEIS A002071/A002072 *as I recall them from memory*, and I did not consult the
  table. This is disclosed in README "Honest limits".
* **Fact (P)** ("two-logarithm bounds forbid long runs with bounded cofactors") is cited in the
  README and in the §3 table but **defined nowhere in the folder**. Its only source is the
  informal paragraph in `../../round7/orbit8/README.md`, which itself says "sketch, not written
  out" for the related cycle bound. The underlying fact is that 2^A m − 3^k m' = d has finitely
  many (A, k) for fixed m, m', d (an S-unit or Baker-type result). That is true, but it is a
  quoted theorem, not proved here.

## Verdicts

| claim | verdict | notes / fix |
|---|---|---|
| Thm 1a (T odd) | CONFIRMED | Hand-checked for all three classes; checked on Z and Q. |
| Thm 1b (12 maps = translates of T_1, T_5, T_7; 6/4/2) | CONFIRMED_WITH_FIX | The derivation of e_s and of R = f + D T((x−f)/D) is correct, and symmetry of the centres is a finite check (12 cases). Fix: credit `results/perm_swap_s8.md` (S(5y) = 5T(y)) and `results/perm_b_s7.md` (B = T(x+1)−1). These two identities are not new. |
| Thm 1c (denominator invariant) | CONFIRMED | gcd(2^a(p−rd)/3, d) = 1. |
| README outcome (1) / "All the census siblings reduce to T" | **WRONG (as worded)** | perm_d_s3 (2q→5q, 8q+r→5q+…) and swT9_s8 (T followed by a swap of classes 9 and 10 mod 18) are census siblings and are not T on any lattice; my check confirms swT9 ≠ f + D T((x−f)/D) for |f| ≤ 30, D ∈ {1,5,7,11,13,35}. Fix: say "every 3:2-type sibling (perm_1932, perm_1932inv, perm_b, perm_c, perm_swap, flipT)", and state that perm_d and swT9 are not covered by Thm 1, Prop 3 or Cor 2. |
| Remark 1 (general 3:2 permutations of Z; asymmetric ones exist, not affinely conjugate) | CONFIRMED | The criterion u, v prime to 6 with u + v ≡ 0 (mod 12) was verified exhaustively on 810 cases. The conjugacy argument is valid: an affine conjugacy sends the slope-2/3 branch to the slope-2/3 branch, so falling and rising centres keep their roles and midpoints are preserved. The behaviour is EVIDENCE, as labelled. |
| Thm 2 (blocks mod m) | CONFIRMED_WITH_FIX | The proof is correct: translation by 2D/3 gives the subgroup gZ/m, the group equals {λx+t}, and 2 and 3 are primitive roots mod 5 and mod 7. Fix: the claim that it "upgrades round 7 Cor 2 for perm_swap from EVIDENCE" is not new. `lhf/perm-swap-c/CLS-047.md`, Theorem A (refereed), already proves the closed unions of classes for every M. Cite it. The extension to the other 11 maps is fine. |
| Cor 2 (automatic forward-closed sets for all 12 maps; no separator) | CONFIRMED_WITH_FIX | Fix: state F1 ⊆ N0∖P and F2 ⊆ P, as in the round 7 Main Theorem. The first case of the proof ("R(x) ∈ F2, contradiction") needs F2 ∩ F1 = ∅. Mod K, as labelled. |
| README "Cor 2 and the exact-time connection theorem rule out every regular-language or congruence certificate for all 12 maps" | CONFIRMED_WITH_FIX | Overclaim. Cor 2 covers bases 2^x3^y only, not every regular language (for example base 5). The exact-time connection theorem is proved for T only, and for D = 5, 7 classes do not connect across f + DZ. Reword. |
| Prop 3 (no increasing forward-closed periodic set, any 3:2 permutation of Z) | CONFIRMED | The induction R^i(x+Mt) = R^i(x) + (4/3)^i M t up to i = j, followed by 4^j M' t running through all classes mod 3, is correct. Raising N keeps A nonempty and closed. My computer search over M ≤ 72 agrees and finds Simons' trap as a positive control. |
| §3 table "PROVED (each exclusion)" | GAP | Rows 1 and 2 are proved (bijection; Prop 3). Row 3 rests on "fact (P)", which is undefined in the folder, and "the mechanism is absent" is not a mathematical statement. The sentence "Every infinite orbit proved anywhere … uses one of three features" is a survey claim. Fix: state (P) precisely with a reference, label it quoted (S-unit or two-logarithm theorem), and label the table and the trichotomy as a remark or EVIDENCE, not PROVED. |
| Rational-period remark (D \| 3^L − 2^{L+R}; 7 forces even L; even denominators) | CONFIRMED | Verified on random rational cycles. The index argument is correct. |
| Thm M1 | CONFIRMED | Re-derived in full: branches are fixed mod 4^J, \|ε_j\| ≤ ½(3/2)^j, the max-difference bound is 2^{J−1}, and the cylinder weights ½, ¼, ¼ make the slopes iid. Independent counts for N up to 10^5 and J ≤ 9 lie within the bound (worst ratio 0.13). The README's "checked exactly for J ≤ 8" is correct. The checker uses the weaker tolerance 4^J + 2^J, which is harmless. |
| Lemma M2 | CONFIRMED | The tilted measure, optional stopping for the Q-martingale 1/M_j and Chebyshev all check out. The constants are 3μ/8 = 0.021236 and 1 − 1.5σ²/μ = −1.8279. The bound remains valid where 1 − 4σ²/(μ²J) < 0. The upper bound follows from Doob. Floats give m_100 = 6.689, m_200 = 11.687, m_400 = 21.645 (EVIDENCE). |
| Cor M3 | CONFIRMED_WITH_FIX | The arithmetic is correct. Fix (honesty of the stated bound): 0.0084 N log2 N − 2N is positive only for log2 N > 238, and it beats the trivial \|F_N\| ≥ N only for log2 N > 357 (N > 10^107). The README's "about 0.0084 N log2 N" must say this. |
| §4 stall paragraph (Haar × Lebesgue invariance, "no finite-pattern statistic can tell…") | CONFIRMED_WITH_FIX | The Jacobian computation is right (class mass 1/3 goes to mass 2^{−a}, height scaled by 2^a/3). The conclusion about "every count for a finite pattern" is heuristic and should be labelled so. "Heights at most C L^κ" should read "minimum at most …". |
| Prop 5a (±2·10^6 windows disjoint, no returns, \|k\| > 4·10^6) | CONFIRMED | Independently recomputed with a different implementation (Python) and a different hash. Final heights are 161,412 to 170,054 bits, identical to `runs/log.txt`. The deduction \|k\| > 4·10^6 (split k at its midpoint) is correct. |
| Prop 5b | CONFIRMED_WITH_FIX | The proof is correct mod K via round 7, Corollary 1. Fix: the README's "no automatic invariant separates any two of the six orbits" holds only if the seeds are aperiodic (if 8 were periodic, its cycle would separate it). THEORY states this correctly. The README should too. |
| Prop 5c (three funnels) | CONFIRMED | Each follows from the cited theorems of `perm_1932_s8.md`, because orbits are equivalence classes. The exclusion of 62 is needed (control n = 44) and is justified. The premises were verified. |
| Ledger of 56 rises | CONFIRMED | Recomputed: cycle 5, orbit of 8: 11, orbit of 14: 11, 40: 4, 64: 2, 80: 2, 82: 1, unassigned 20. The lists for 8, 14 and 40 match, and the orbit of 8 hits all lie within 69 steps. The orbit minima of the unassigned 20 within ±20000 steps include 136, 188, 242, 274, 280 and 352. |
| lens (1), (2), (3) OPEN | CONFIRMED | Labels are honest. Nothing claims to decide the orbit of 8. |

## Minor

* The docstring of `check_existence.py` says the quick mode takes "about a minute", while the
  README says about 15 s. Measured: about 15 s.
* `orbitwin.c` is correct: the forward and inverse branches match T and T^{-1}, and the small
  values are cross-checked against Python for 59 steps.

## Required repairs (summary)

1. Restrict README outcome (1) and §"What distinguishes" to the 3:2-type siblings, and name
   perm_d_s3 and swT9_s8 as not covered (WRONG as worded).
2. Define fact (P) with a reference, and relabel the §3 table's mechanism exclusions and the
   trichotomy as a remark or EVIDENCE (GAP).
3. State the range where Cor M3 is non-trivial (N > 2^357).
4. Cite the earlier proofs: CLS-047 Theorem A for perm_swap blocks, and perm_swap_s8 and
   perm_b_s7 for the conjugacies.
5. Reword the README's "every regular-language … certificate for all 12 maps" and the
   unconditional "no automatic invariant separates the six orbits". Add F1 ⊆ N0∖P and F2 ⊆ P to
   Cor 2.
