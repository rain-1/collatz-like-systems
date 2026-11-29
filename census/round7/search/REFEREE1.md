# Referee report 1: round7/search (automatic separators for the orbit of 8)

Referee check script: `referee1_check.py`. I wrote it from scratch. It has its own T, its own
affine branch derivation, its own exact inclusion checker, its own SAT encoding (Glucose4, no
symmetry breaking), its own L_N minimiser and its own D4 wandering test. Run it with
`./.venv/bin/python referee1_check.py`. It exits 1 on any failure, and the race test below
shows that it can fail. Final run: **1868 checks passed, 0 failed** (about 4 minutes). I also
ran the author's `check.py`: **all 42753 checks passed**, exit 0. I did not edit any of the
author's files.

## Summary

No separator for T is claimed, so there was no candidate to attack. I attacked the machinery
instead, and everything that can be checked at small sizes reproduces exactly.

* The independent encoding has no symmetry breaking and uses a different solver. It gives
  exactly the logged N_min(≤k) in eight cases (base 2 MSB k ≤ 9, base 3 LSB k ≤ 8, base 2 LSB
  k ≤ 8, base 3 MSB k ≤ 7, base 6 MSB k ≤ 5, base 12 LSB k ≤ 4, base 5 LSB k ≤ 5, mix M = 36
  k ≤ 4).
* It refinds every validation separator: perm12, F1–F4, race, fx10 (the trap
  {10,20,21,42,53,55} mod 64 exactly) and swT2_8 (732 classes mod 2304). Its own exact checker
  and direct iteration confirm each one.

The lemmas are correct. Two statements need repair:

1. Lemma N(c) is stated in a form that its proof does not give.
2. Claim 12 is labelled PROVED (finite) for j ≤ 11, but nothing in the folder checked beyond
   j = 5 or 6. I have now checked it, and it is true.

The labels and bounds are otherwise honest.

## Verdicts

| # | claim | verdict |
|---|---|---|
| 1 | exact inclusion test `exact.violation` | CONFIRMED |
| 2 | pipeline finds the known separators | CONFIRMED (one wording note) |
| 3 | periodic controls UNSAT, saturation at max(cycle) | CONFIRMED |
| 4 | bounds table (no separator with ≤ K states) | CONFIRMED (conditional label is accurate) |
| 5 | Lemma A | CONFIRMED |
| 6 | Lemma N | CONFIRMED_WITH_FIX, part (c) restated; part (b) "any base" sentence needs its one-line proof |
| 7 | N_min growth ≤ 4.7 k², jumps at orbit points | CONFIRMED_WITH_FIX (wording: "mostly", "off the orbit") |
| 8 | Conjecture C1 | CONFIRMED as labelled (OPEN); the consequences drawn from it are correct |
| 9 | cores and ablation | CONFIRMED as EVIDENCE (wording caveat on "other orbits") |
| 10 | labels only, J_min | CONFIRMED as EVIDENCE |
| 11 | seed-free search | CONFIRMED (small k re-encoded; positive control SAT) |
| 12 | wandering sets, D4 exact for j ≤ 11 | CONFIRMED_WITH_FIX (the folder lacked the check; the claim is true) |
| 13 | unions of cycles closed | CONFIRMED |

## 1. Exact inclusion test (claim 1)

**Re-derivation.** The branches of T are x = 3q + r → y = vq + s with (3,3,2,2), (3,1,4,1),
(3,2,4,3), q ≥ 0. My derivation (sampling T and checking 350 values of q, including q up to
10^25) gives the same list.

For the mixed form, put q = Mq' + t. Then x = (3M)q' + X0, so ⌊x/M⌋ = 3q' + ⌊X0/M⌋ and
x mod M = X0 mod M. The same holds for y. Reading q' least significant digit first, each image
digit is (u·e + c) mod b and the next carry is ⌊(u·e + c)/b⌋, so c' ≤ max(c, u). The carries
are therefore bounded and the product with the two least-significant-first acceptors is finite.
For MSB DFAs that acceptor is the reversed subset construction, started from the accepting set
and accepting when the start state lies in the subset. The padding convention makes the
trailing zero digits harmless. BFS over a finite graph is complete. This is correct.

The README's stated carry bound "max(u,v) + max(r,s)" is loose (the initial carry ⌊X0/M⌋ can be
larger), but any bound suffices.

**Independent test.** My checker treats q' = 0 as the all-zero path and has no separate zero
case or nz flag, so it is coded differently.

* On 400 random DFAs (MSB, LSB and mixed, bases 2, 3, 4, 6; maps T and permswap), every
  verdict of "closed" agrees with brute force to 4000. Of these, 139 were violating and 261
  closed, and every witness is genuine.
* **The folder's own check.py compares mixed forms with nothing except the validation finds.**
  I added R2b: on 300 random mixed DFAs (M ∈ {2,3,4,6,9,12,36}) the author's
  `exact.violation` agrees with my checker 300/300.

## 2. Validation finds (claim 2)

My own CEGAR loop (my encoding plus my checker) finds separators:

| map | k found |
|---|---|
| perm12, base 12 MSB | 2 |
| F1, base 2 MSB | 2 |
| F2, base 3 LSB | 5 |
| F3, base 6 LSB | 3 |
| F4, base 2 MSB | 6 |
| race, base 6 LSB | 4 |
| fx10 entry seed, mix M = 64 | 2 (exactly the trap {10,20,21,42,53,55}) |
| swT2_8, mix M = 2304 | 2 (732 classes, matching round 3) |

Each found separator is then verified three ways: by my exact inclusion check, by brute force
to 5·10^4, and by iterating 60 steps from random members below 10^40. The orbit of the seed
also stays in S for 1500 steps.

The known hand-written separators were verified the same way, to 10^5:

* perm12: {1,5,9,11} mod 12.
* fx10: the trap mod 64, with seed T^11(7).

Perturbing each of them (dropping a class) is detected as a violation.

*Wording note.* In `maps.py` the RACE note says "base 6, 2 states: {v2 < v3}". That set is
round 3's **divergence certificate**. It contains 21, so it is not a separator in this folder's
sense (11 ∈ S, seed ∉ S). My first draft of the referee script tested it as a separator and
correctly FAILED on "seed labels", which shows the script can fail. The separator found for
race is a different 4-state set. Suggested fix: change the comment.

## 3. Controls (claim 3)

* permswap: the cycle through 8 has 11 elements, max 27, and contains 11.
* T with seed 44: the 12-cycle, max 111.

With my encoding, N_min(≤k) in base 2 MSB is:

* T44, k ≤ 8: 0,3,18,34,43,66,99,99, equal to the log and ≤ 111.
* permswap, k ≤ 6: 0,3,9,27,27,27, saturated at max = 27.

This matches Lemma N(a) and the logs.

## 4. Bounds (claim 4)

* The table agrees with `logs/summary.txt` in every cell. That includes the mixed-form rows
  (9/9; base 3 M = 144: 8; M = 72: 8/9) and base 5.
* "CEGAR N = 3000" is confirmed indirectly: every T run records impls = 3432 =
  |[1,3000] ∪ 300 forward ∪ 301 backward|, whereas N = 2000 would give 2448.
* Every T run has iters = 1 (307 records). The counterexample loop was never used, as stated.
* `found=0` everywhere.

Every constraint is necessary:

* labels: by Lemma A;
* implications: by definition;
* 11 ∈ S, 8 ∉ S.

So UNSAT soundly excludes the separator, given a correct solver and encoding. I re-encoded the
CEGAR instances (N = 3000, 300 + 300 labels) without symmetry breaking and solved them with
Glucose4. All are UNSAT for all k up to the stated limits:

| base / form | UNSAT for all k ≤ |
|---|---|
| 2 MSB | 7 |
| 3 LSB | 6 |
| 6 LSB | 4 |
| 12 MSB | 3 |
| 4 MSB | 5 |
| 3 mix, M = 36 | 3 |

**Symmetry breaking.** The README quotes the BFS normal form of Ulyantsev–Zakirzyanov–Shalyto
(2015) from memory. The paper, as I recall it, is "BFS-based symmetry breaking predicates for
DFA identification", LATA 2015, LNCS 8977; I have not checked the exact citation. The only fact
used is elementary, and I checked it directly. Fix the symbol order. A DFA whose states are all
reachable then has exactly one numbering in which the states appear in BFS order: the parent of
each state is its least-numbered predecessor, and children are ordered by parent and then by
least symbol. `_bfs` encodes exactly this: t, p (least parent), m (least symbol), parents
nondecreasing, and symbol order for equal parents. The mixed form uses a virtual root.

My encoding has no symmetry breaking and no reachability. A k-state DFA there can simulate any
smaller one, so it computes N_min(≤k), and it reproduces the cumulative logs exactly in all
eight cases above. This is direct evidence that the breaking excludes no automaton, at least
for small k.

**Limits.** Large-k results (k ≥ 10) rest only on CaDiCaL and the author's encoding, with no
DRAT proofs. The README says exactly this and labels claim 4 conditionally. **CONFIRMED.**

## 5. Lemma A

T is a bijection: re-checked on [1, 2·10^5] against my own inverse. Suppose T(S) ⊆ S and O is
an orbit. If y ∈ O \ S, then T^{-1}(y) ∉ S, so O \ S is closed under T^{-1} and S ∩ O is an
up-set in time. The up-sets of a cycle are ∅ and O. Those of a ℤ-chain are ∅, O and the forward
rays. The converse is clear. With 11 ∈ S and 8 ∉ S this gives S ∩ Orb(8) = {T^j(8): j ≥ 1}.

**Test against a known separator.** perm12 is a bijection with separator {1,5,9,11} mod 12.
That set contains the first 3000 forward iterates of 7, none of its backward iterates, and
meets each perm12 cycle found below 3000 entirely or not at all. Unions of the four T-cycles
and their complements pass, and every cycle with one point removed fails (§13). **CONFIRMED.**

## 6. Lemma N (claim 6)

**(a)** If 8 ∈ C with C a cycle, the implications at the points of C (all ≤ max C) carry 11
around to 8. This is correct, and visible in the controls.

**(b)** L_N = (forward orbit ∩ [1,N]) ∪ (N,∞) is closed on [1,N] and separates 8 from 11 when the
orbit is infinite. In MSB order a word of value v ≤ N has residual determined by v, and every
word of value > N has residual Σ*. So there are at most N + 2 classes, and N_min(m) > N for the
minimal size m. This is correct.

I computed the minimal DFAs of L_N (and of L_N ∪ {0}) for N up to just past each logged value,
in six base/order cases. Every one is consistent with the logs: whenever m(L_N) ≤ k, the log
has N_min(≤k) > N. This is a real cross-check that could have failed. For example, L_514 in
base 2 MSB needs 49 states, consistent with N_min(≤27) = 513.

*Fix.* The sentence "any base and order give a linear bound" has no proof in the text. One line
suffices for LSB: the classes are determined by (value, length) while b^length ≤ N, plus the
values below b^{L0} and one accepting sink, so there are ≤ b²N/(b−1) + 2 classes.

**(c) — statement to be corrected.** The README says "N_min(k) < ∞ iff there is no separator
whose minimal DFA has k states." The compactness proof gives a separator recognised by *some*
k-state normal-form DFA, which need not be minimal. Moreover the ⇐ direction fails whenever a
separator has a smaller minimal DFA, because DFAs can be inflated.

*Inflation.* Take a reachable m-state DFA. Some state s has ≥ 2 incoming transitions
(bm > m), and at least one of them is not in a BFS spanning tree; for the MSB start state it
can be taken different from the forced loop δ(0,0) = 0. Add a copy s′ of s with the same
outgoing transitions and the same acceptance, and redirect that edge to s′. All states stay
reachable, the language and the padding conventions are unchanged, and the DFA now has m + 1
states. So N_min(m) = ∞ implies N_min(k) = ∞ for all k ≥ m.

*Correct statement.* N_min(k) < ∞ iff no separator has a (minimal) DFA with **at most** k
states. The consequence actually used, "N_min(k) < ∞ for all k ⇔ no automatic separator in
this base and order", is unaffected, and so is the conclusion that sup_k N_min(≤k) = ∞ ⇔ the
orbit is infinite (from (a) and (b)).

**Verdict:** CONFIRMED_WITH_FIX.

## 7. Evidence claims 7–10

* **Ratio.** Recomputed over the fourteen files, the maximum of N_min(≤k)/k² for k ≥ 8 is
  4.68, at base 12 LSB with k = 15 (1053/225), exactly as stated. Headline values: 513 (base 2
  MSB, k = 27) and 1071 (base 12 MSB, k = 18).
* **Orbit positions.** All verified: 129 = T^12, 243 = T^-17, 273 = T^-19, 511 = T^24,
  681 = T^25, 15 = T^2, 27 = T^-3, 30 = T^-5, 45 = T^-6, 55 = T^9, 57 = T^-10. Also
  T^12(32) = 8 and T^53(4055) = 8. 8 does not return within 10^5 steps.
* *Wording.* Among the 20 distinct jump values in base 2 MSB up to k = 27, only 10 lie within
  |j| ≤ 3000 of 8. The headline 513 does not, nor do 292, 353, 474, 40, 75, 142, 224 and 258.
  "Mostly orbit points" holds for k ≤ 19, not over the whole range.
* *Wording.* "Off the orbit", and the "orbits through 14, 40, 64, 80, 82" in claim 9, can only
  mean "not among T^j(8) for |j| ≤ 3000 (resp. 4000)". Whether these numbers lie on the orbit
  of 8 is not known. The tags in `core_classes.py` are minima over ±4000 steps. This does not
  affect soundness, because every implication is a necessary constraint whatever orbit it lies
  on, but the text should say so.
* **Claims 9 and 10.** The numbers match the logs: core sizes; 331.7 s vs 7.1 s, and 558 s vs
  30 s; J_min rows for the orbit and the three random controls. The row for base 2 MSB is also
  re-verified by check.py §7. At k = 8 in base 2 MSB the orbit's J_min is 21 against 13–16 for
  three random controls, so "looks like random labels" rests on three seeds; it is labelled
  EVIDENCE, which is appropriate.

## 8. Claim 11 (seed-free search)

I re-encoded the instance (implications to 3000, a selector for some entry z ≤ 200) and
solved it with Glucose4: UNSAT for k ≤ 4 in base 2 MSB and k ≤ 3 in base 3 LSB, matching the
logs. As a positive control, the same encoding for perm12 in base 12 MSB with k = 2 is SAT.
The logs reach k = 11 (base 2) and k = 9 (base 3), as stated. **CONFIRMED.**

## 9. Claim 12 (wandering sets)

The README says D4 "wanders exactly for j ≤ 11 and fails at j = 12", labelled PROVED
(finite). The folder's evidence is check.py §8, which tests D4 only to J = 5, and the logs,
which reach J = 6. **The j ≤ 11 exactness was not checked anywhere in the folder.**

I checked it exactly:

* For each j ≤ 12, every residue r mod 3^j gives a cylinder T^j(r + 3^j h) = c + 2^e h.
* For each cylinder, a pruned carry-product BFS against a hand-built LSB reader of D4 decides
  whether some h ≥ 0 puts both points in D4. That reader is checked against the regex
  (10{3,})+ and against the README's DFA on [1, 2^16).
* Result: there are no such cylinders for j = 1..11, and 12 for j = 12 (including 32 → 8).
* Brute force on D4 ∩ [1, 2^22] gives first collision times 12, 41, 65, as stated.

The claim is therefore **true**. *Fix:* add this exact check (it takes seconds) or cite it, so
that the PROVED label is backed by the folder. **Verdict:** CONFIRMED_WITH_FIX.

## 10. Claim 13

All 15 unions of the four cycles and their complements, in bases 2 and 3, are closed under my
checker. Removing any one point of the 5-cycle or of the 12-cycle is detected. The complement
of {8} fails exactly at T^{-1}(8) = 12. **CONFIRMED.**

## 11. Honesty of labels and bounds

* The headline does not overreach. It says the search cannot decide the fate of 8, and Lemma N
  supports this: a periodic 8 bounds N_min by max C, and an infinite orbit makes it unbounded,
  so finite data are consistent with both.
* C1 is labelled OPEN, and its stated consequences are right:
  * it implies no automatic separator, by the corrected N(c);
  * it gives an effective interval check;
  * it says nothing about periodicity.
* The rigidity sibling is cited but explicitly not refereed.
* Caveats on the solver and the symmetry breaking are stated.
* The ablation timer bug is disclosed.

## Required repairs (all small)

1. Lemma N(c): replace "whose minimal DFA has k states" with "with a DFA of at most k
   states", and add the inflation remark.
2. Lemma N(b): add the one-line linear bound for other bases and orders, or drop the
   parenthesis.
3. Claim 12: add the exact j ≤ 11 check for D4 to check.py, or point to one.
4. Wording: "mostly orbit points" should hold only for k ≤ 19 (or give the count). "Off the
   orbit" and "other orbits" should read "not within ±3000 (resp. ±4000) steps of 8". In
   `maps.py` the RACE note should say that {v2 < v3} is the divergence certificate, not a
   separator.
