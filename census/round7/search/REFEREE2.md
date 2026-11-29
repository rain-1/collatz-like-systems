# Referee report 2: round7/search (second pass, after the REFEREE1 repairs)

Referee script: `referee2_check.py`. I wrote it from scratch. It has its own T and T^{-1}, its
own branch derivation for every map, its own exact inclusion checker, and its own SAT encoding.
That encoding uses Minisat22, has no symmetry breaking, and indexes nodes by integer value
rather than by trie. The script also has its own Moore minimiser and its own D4 test, which
uses a different method from both the author's and REFEREE1's. It imports the author's code in
only two places, and in both it tests that code:

* §B compares `exact.violation` verdicts with mine.
* §P runs the author's `nmin` on maps that are known to have separators.

It exits 1 on any failure. Run it with `./.venv/bin/python referee2_check.py`.

Runs:

* **Sections A to R: 3500 passed, 0 failed, exit 0.** This took about 23 minutes; §C, base 2
  MSB, took most of it.
* **Section X** was added during this pass (the mixed form of Lemma N). I ran it on its own,
  with the definitions from §A and §B: **330 checks passed, 0 failed.**
* The author's `check.py`: **all 42755 checks passed**, exit 0. That count matches the README.
  `check.py` also runs `check_d4_wander.py` and `check_lemmaN_bounds.py`, and both pass.

I did not edit any of the author's files.

**The script can fail.** Three mutants show this:

1. In §B, a carry-ignoring mutant of my checker disagrees with brute force on 80 of 500 random
   DFAs, and the test asserts that it is caught.
2. In §X, an inflation step that forgets to copy acceptance produced 43 failures.
3. REFEREE1's race test failed in the same way.

## Status of the REFEREE1 items

| REFEREE1 item | resolved? |
|---|---|
| 1. Lemma N(c) restated to "a DFA with at most k states", inflation step added | Yes. The proof is correct for MSB. For LSB and the mixed form it needs one more sentence, given below. I checked the mixed case directly (§X). |
| 2. Lemma N(b): linear bounds for every base, order and mixed form | Yes. The README now proves N + 2 (MSB), bN/(b−1) + 2 (LSB) and N + 2M (mixed). I re-derived all three. `check_lemmaN_bounds.py` and my §L and §X check them. |
| 3. Claim 12: D4 wanders exactly for j ≤ 11 | Yes. `check_d4_wander.py` was added and passes. My §W confirms it by a third, independent method (below). |
| 4. Wording: "mostly orbit points", "off the orbit", the RACE note in maps.py, the carry bound | Yes, all four. The orbit split is now 10/20 for k ≤ 27 and 9/15 for k ≤ 19, which I recomputed. The window sizes are stated. `maps.py` RACE now says {v2 < v3} is the divergence certificate. §2 now proves the carry bound max(initial carry, multiplier). |

All four repairs were made honestly. No claim was quietly upgraded.

## Verdicts

| # | claim | verdict |
|---|---|---|
| 1 | `exact.violation` decides T(S) ⊆ S exactly | CONFIRMED |
| 2 | the pipeline finds the known separators | CONFIRMED |
| 3 | periodic controls are UNSAT and saturate at max(cycle) | CONFIRMED |
| 4 | bounds table | CONFIRMED (conditional label accurate) |
| 5 | Lemma A | CONFIRMED |
| 6 | Lemma N (a), (b), (c) | CONFIRMED_WITH_FIX (one sentence for the inflation count in LSB and mixed form) |
| 7 | N_min growth and jump statistics | CONFIRMED (EVIDENCE) |
| 8 | Conjecture C1 | CONFIRMED as OPEN; the stated consequences are correct |
| 9 | cores and ablation | CONFIRMED_WITH_FIX (wording: "30–60%" holds only for k ≥ 5) |
| 10 | labels only, J_min | CONFIRMED (EVIDENCE) |
| 11 | seed-free search | CONFIRMED (same caveats as claim 4) |
| 12 | wandering sets; D4 exact for j ≤ 11, fails at j = 12 | CONFIRMED |
| 13 | unions of cycles closed | CONFIRMED |

No separator for T is claimed anywhere, so there was no candidate to attack by inclusion
checking or by iteration. I checked that `summarize.py` reports found=0 for every run file.

## 1. Exact checker (claim 1)

**Re-derivation.**

* Branches: x = 3q + r ↦ vq + s, with (3,3,2,2), (3,1,4,1) and (3,2,4,3), for q ≥ 0. My
  `Map` derives these by sampling, verifies them at q = 10^9 + 7 and q = 10^20 + 3, and checks
  that the branches partition the integers ≥ 1.
* Mixed form: put q = Mq' + t. Then x = 3Mq' + X0, so ⌊x/M⌋ = 3q' + ⌊X0/M⌋ and
  x ≡ X0 (mod M). The same holds for y.
* Carry bound: (ue + c)/b ≤ (u(b−1) + c)/b ≤ max(u, c), so every carry is at most
  max(initial carry, u). The product of carries and acceptor states is therefore finite, and
  BFS over it is complete.
* MSB acceptor: the reversed subset automaton, started at the accepting set, with acceptance
  "start state ∈ subset". This is correct. Extra high-order zeros are harmless because
  δ(z, 0) = z.
* The author treats q' = 0 separately and requires nz in the BFS. This covers every q'.

**Tests.**

* On 500 random DFAs (MSB, LSB and mixed with M ∈ {2,3,4,6,9,12,36}; bases 2, 3, 4, 6; maps T
  and permswap), 257 were violating and 243 closed. Every "closed" verdict agrees with brute
  force to 4000, and every witness is genuine.
* The author's verdict agrees with mine **500/500**, including the mixed forms.
* Planted violations: S = [1, 2^L) and its complement, for L = 20, 40 and 75. They are found
  at x ≥ 2^{L−2}, beyond any brute-force range.

## 2. Validation finds (claims 2 and 3)

My CEGAR (my encoding plus my checker) finds separators for:

* perm12 at k = 2;
* F1 at k = 2;
* F3 at k = 3;
* F2 at k = 5;
* fx10 with the entry seed, mixed form M = 64, at k = 2. It finds exactly the trap
  {10,20,21,42,53,55} mod 64.

Each found separator is verified three ways:

* by my exact inclusion check;
* by brute force to 3·10^4;
* by 60 iterations from 200 random members below 10^40, and by 1500 steps of the seed's orbit.

The hand separator {1,5,9,11} mod 12 for perm12 passes to 10^5. Dropping class 11 is
rejected.

I transcribed perm12 from `round3/divergence/perm12_s7.md` and F_t from
`round2/downfrom5/shiftT_s8.md`, and checked both against those files.

**The author's pipeline does not report false UNSATs.** §P runs the author's `nmin`, with its
BFS symmetry breaking, on maps with known separators:

* perm12, base 12 MSB, k = 2..5;
* F1, base 2 MSB, k = 2..6;
* F3, base 6 LSB, k = 3..5.

None reports UNSAT up to N = 2500, and perm12 at k = 1 is UNSAT, as it must be. This tests
both the normal form and the inflation half of Lemma N(c). An impossibility encoding that
excluded known separators would fail here.

For the controls, my encoding reproduces N_min(≤k) exactly:

* T with seed 44, base 2 MSB, k ≤ 8: 0, 3, 18, 34, 43, 66, 99, 99. All are ≤ 111, the maximum
  of the 12-cycle.
* permswap, k ≤ 6: saturates at 27.

## 3. UNSAT results (claim 4)

**N_min sharpness under my encoding.** For each logged value V = N_min(≤k), I check two
things:

* SAT with the implications on [1, V−1], with the model itself verified;
* UNSAT once V is added.

This holds for every k in twelve cases:

* base 2 MSB, k ≤ 10;
* base 3 LSB, k ≤ 8;
* base 4 MSB, k ≤ 7;
* base 4 LSB, k ≤ 6;
* base 6 LSB, k ≤ 5;
* base 12 MSB, k ≤ 4;
* base 5 MSB, k ≤ 5;
* base 2 LSB, k ≤ 9;
* mixed M = 36 in bases 2 and 3, k ≤ 4;
* T44, k ≤ 8;
* permswap, k ≤ 6.

My encoding has no symmetry breaking, and a k-state DFA there can simulate any smaller one. So
this is a direct check that the author's BFS normal form excludes no automaton at these sizes.

**CEGAR instances re-encoded.** I used N = 3000, 300 forward labels and 301 backward labels,
on cases that REFEREE1 did not cover. All are UNSAT:

* base 2 LSB, k ≤ 6;
* base 3 MSB, k ≤ 6;
* base 4 LSB, k ≤ 5;
* base 6 MSB, k ≤ 4;
* mixed M = 12 in base 2, and M = 18 in base 3, k ≤ 3.

**Table honesty.** Every cell of the bounds table matches `logs/summary.txt`, together with the
`nmin_T_*` logs for the N_min column.

**Symmetry breaking.** The README cites Ulyantsev, Zakirzyanov and Shalyto (2015) and says
openly that it quotes from memory. I also recall it as "BFS-based symmetry breaking predicates
for DFA identification", LATA 2015, but I have not checked it either. The only fact used is
elementary: a DFA whose states are all reachable has exactly one BFS numbering once the symbol
order is fixed. Tests support it, both mine (above) and the author's §2b.

**Remaining trust.** For k ≥ 11 the results trust CaDiCaL and the author's encoding. No DRAT
proofs were produced. The README states this. The label "PROVED, if CaDiCaL is correct and
the BFS symmetry breaking is sound" is accurate.

## 4. Lemma A (claim 5)

T is a bijection of Z_{>0}. The branch images are the even numbers ≥ 2, the class 1 (mod 4)
and the class 3 (mod 4), and §A re-checks T∘T^{-1} = T^{-1}∘T = id on [1, 3·10^5]. So every
orbit is a cycle or a two-sided chain.

Suppose T(S) ⊆ S. The complement of S within an orbit is closed under T^{-1}, so S ∩ O is an
up-set in time. On a cycle it is therefore ∅ or O. On a chain it is ∅, O, or a ray with a
least time; the least time exists because the up-set is nonempty and bounded below. Both
directions hold, and the corollary S ∩ Orb(8) = {T^j(8) : j ≥ 1} follows.

**Against known separators.** For perm12, a bijection with separator U = {1,5,9,11} mod 12:

* U meets every cycle below 3000 entirely or not at all;
* U contains 2000 forward iterates of 7;
* U excludes 7 and the backward iterates of 7.

This is exactly the shape that Lemma A predicts, so the lemma does not forbid a known
separator. On T, all 15 unions of the four cycles and their complements (30 sets) are closed.
Every 5-cycle or 12-cycle with one point removed is rejected. The complement of {8} fails
exactly at 12 ↦ 8. **CONFIRMED.**

## 5. Lemma N (claim 6)

**(a)** 8 ∈ C implies 11 = T(8) ∈ C. The implications at the points of C, all of them
≤ max C, force 8 ∈ L, which is a contradiction. This is correct. It is visible in T44, which
saturates at 111, and in permswap, which saturates at 27.

**(b)** L_N is closed on [1, N], contains 11 and excludes 8 when the orbit is infinite. I
re-derived the three counts.

* **MSB.** The residuals are the values 0..N plus one class of value > N, so there are at most
  N + 2 classes.
* **LSB.** The residual of a word is determined by (v, ℓ) while b^ℓ ≤ N. Beyond that it is one
  of two residuals, according to v ∈ L_N. That gives Σ b^ℓ + 2 < bN/(b−1) + 2.
* **Mixed form.** Each class c has at most ⌊N/M⌋ + 2 states, so the total is at most N + 2M.

The step "N = k − 2 gives N_min(≤k) ≥ k − 1 for k ≥ 13" needs N ≥ 11, and k ≥ 13 gives it.

**Checks.** §L computes the minimal DFA of L_N and of L_N ∪ {0}, with F equal to the orbit of
8 cut at N:

* base 2 MSB, N ≤ 520;
* base 3 MSB, N ≤ 300;
* base 3 LSB, N ≤ 280;
* base 2 LSB, N ≤ 250;
* base 12 MSB, N ≤ 400.

Every size is within the stated bound. The logs are consistent with all of them: whenever
m(L_N) ≤ k, the log has N_min(≤k) > N. For example, m(L_520) = 50 in base 2 MSB, which fits
N_min(≤27) = 513. §X builds the mixed-form automaton for five pairs (N, M). Each is within
N + 2M states, satisfies the start-loop convention, and agrees with L_N on [1, 4N] and on 300
random integers below 10^25.

**(c)** Compactness: the sets A_N are finite, nonempty and decreasing, so their intersection
is nonempty, and any DFA in the intersection recognises a separator. This is correct.

For inflation, the README gives the argument only for MSB ("other than the forced loop
δ(0,0) = 0"). The general count is one line:

* With m' reachable states and z start states, there are bm' transitions.
* At most m' − z of them are tree edges (with a virtual root in the mixed form) and z are
  forced loops.
* So at least (b−1)m' ≥ 1 transitions can be redirected to a copy.
* The copy keeps acceptance and outgoing edges, so the LSB condition acc(p) = acc(δ(p,0)) is
  preserved.
* The copy is not a start state, so no new loop is forced.

§X tests this. Three successive inflations of 80 random mixed DFAs (M ∈ {2,3,4,6}) always
find an edge, and always preserve the language on [1, 4000] and the conventions. §L does the
same for 60 random MSB and LSB DFAs. *Fix:* add the sentence above, so that (c) is proved for
all three forms of the search, as stated. The statement is true and nothing downstream
changes. **CONFIRMED_WITH_FIX.**

## 6. Evidence claims 7–10 and C1

* **Claim 7.** Recomputed from the logs:
  * the maximum of N_min(≤k)/k² for k ≥ 8 is 4.68, at base 12 LSB with k = 15 (1053/225);
  * the headline values are 513 (base 2 MSB, k = 27) and 1071 (base 12 MSB, k = 18);
  * 10 of the 20 jumps are orbit points, with the exact indices 2, −3, −5, −6, 9, −10, 12,
    −17, −19 and 24;
  * for k ≤ 19 it is 9 of 15;
  * none of 14, 40, 64, 80 and 82 is within ±4000 steps of 8.

  All of this matches the README.
* **Claim 9.** The core sizes and orbit counts match `logs/core_classes_*`. *Wording:* "about
  30–60% of the core" is on the orbit of 8. That holds for k ≥ 5 (base 2 MSB 31–62%, base 3 LSB
  32–50%), but not at k = 3 and 4, where it is 4/6 and 7/8. *Fix:* add "for k ≥ 5". The
  ablation timings, 332 s against 7 s and 558 s against 30 s, are in the logs.
* **Claim 10.** EVIDENCE. Its random comparison rests on three seeds, as REFEREE1 noted, and
  the label is appropriate.
* **C1.** It is labelled OPEN. By the corrected N(c), C1 implies that no automatic separator
  exists in that base. It is silent on whether 8 is periodic, by N(a) and N(b). These
  consequences are correct, and the README does not overreach.

## 7. Claim 11 (seed-free search)

I re-encoded the instance (implications to 3000, plus a selector for an entry z ≤ 200). It is
UNSAT for k ≤ 5 in base 2 MSB, k ≤ 4 in base 3 LSB and k ≤ 4 in base 2 LSB. The positive
control, perm12 in base 12 MSB with k = 2, is SAT. The logged bounds are 11 and 9, and they
carry the same caveats as claim 4. **CONFIRMED.**

## 8. Claim 12 (D4)

I used a third method. It shares nothing with `check_d4_wander.py` (cylinders) or with
REFEREE1's checker:

* I build the exact LSB automaton of T^j(D4) by iterating a transducer for T^{-1} and
  minimising.
* Each image automaton is checked against brute force on [1, 6000).
* For each j, I decide whether D4 ∩ T^j(D4) is empty.

The result: the intersection is empty for j = 1..11. At j = 12 the image has 2,657,209 states
and the intersection contains 8 (with T^{-12}(8) = 32 ∈ D4). Brute force on D4 ∩ [1, 2^22]
gives first collision times 12, 41 and 65. The minimality statements for the other wandering
sets are labelled EVIDENCE, which is honest. **CONFIRMED.**

## 9. Claim 13

This is covered in §4 above. **CONFIRMED.**

## 10. Honesty of labels and bounds

* The headline says that no separator was found, that the bounds are conditional on the
  solver, and that the search cannot decide the fate of 8. All three are correct.
* The headline phrase "in every base and digit order ... 17 to 27 states" refers to the plain
  forms. The mixed forms reach only 8–9 states (19/16 for M = 36), and the table shows this.
  The headline could say "plain forms" explicitly. This is a nit.
* The sibling `../rigidity/` is cited and explicitly not refereed. The external citation is
  flagged as quoted from memory. The ablation timer bug is disclosed.

## Required repairs (small; none affects a result)

1. **Lemma N(c), inflation.** Add the general count: at least (b−1)m' transitions are neither
   tree edges nor forced start loops, and a copy preserves the LSB and mixed conventions. This
   makes the proof cover all three forms of the search.
2. **Claim 9 and §5.** "About 30–60% of the core" should say "for k ≥ 5".
3. *Optional nit:* in the headline, say "plain base-b forms" next to "17 to 27 states".
