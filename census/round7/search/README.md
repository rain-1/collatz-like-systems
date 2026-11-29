# Round 7, lens "search": looking for an automatic separator for the orbit of 8

T is Collatz's 1932 permutation: 3q -> 2q, 3q+1 -> 4q+1, 3q+2 -> 4q+3. A
**separator** is a set S with T(S) ⊆ S, 11 = T(8) ∈ S and 8 ∉ S. One exists if and
only if the orbit of 8 is infinite. This folder searches for separators recognised
by small finite automata, checks that the search works, and looks at what the
UNSAT results actually show.

**Headline.** No separator was found. In every base and digit order I tried
(bases 2, 3, 4, 6, 12, plus base 5 as an extra), no separator has at most 17 to 27
states; the exact bound for each case is in the table below. The UNSAT proofs are
cheap and **local**. Implications x ⇒ T(x) for x ≤ N_min(k) already kill every
k-state automaton, and N_min stays small: N_min(≤27) = 513 in base 2 reading the
most significant digit first. I prove (Lemma N) that this local behaviour is
equally consistent with an infinite orbit and with a huge cycle through 8. So the
search cannot say anything about the fate of 8, and I do not claim that it does. Its
real content is a reformulation, N_min(k) < ∞ for every k, of "no automatic
separator". That reformulation is decidable for each single k, and the data
suggest it holds with a polynomial bound (Conjecture C1). The sibling lens
`../rigidity/` claims a full proof that no separator is automatic in any base
2^x 3^y. My searches agree with that claim but do not check its proof.

## Results

| # | claim | status | where |
|---|---|---|---|
| 1 | `exact.violation` decides exactly whether a DFA set S (base b, MSB or LSB, or the mixed form "class mod M, then an MSB DFA on ⌊n/M⌋") satisfies T(S) ⊆ S, and returns a witness x otherwise | PROVED (argument §2) + tested against brute force and the round-2 `autolib` | exact.py, check §2 |
| 2 | The pipeline FINDS separators for perm12_s7 (2 forms), F1, F2, F3, F4, race_s21 (2 forms), swT2_8_s8 (mix, M = 2304) and fx10 (entry seed, recovers the trap {10,20,21,42,53,55} mod 64). Each one is verified three ways | PROVED (finite checks) | check §3 |
| 3 | Controls where the seed is periodic (permswap with seed 8, an 11-cycle; T with seed 44, the 12-cycle) return UNSAT at every k ≤ 6 in three base/order pairs; their N_min saturates at max(cycle) (27 and 111) | PROVED (finite) | check §4, §9; logs/nmin_swap_*, nmin_T44_* |
| 4 | No separator for T with ≤ K states, with K given per base and order in the table below | PROVED, if CaDiCaL is correct and the BFS symmetry breaking is sound (§3) | runs/, logs/nmin_T_*, summary.txt |
| 5 | Lemma A: S is forward invariant iff on every orbit S is an up-set in time. A separator meets the orbit of 8 exactly in {T^j(8) : j ≥ 1} | PROVED (§4) | — |
| 6 | Lemma N: (a) if 8 is periodic, N_min(k) ≤ max(cycle) for all k. (b) if the orbit of 8 is infinite, N_min(≤k) → ∞, with an explicit linear lower bound in every base, order and mixed form (e.g. N_min(≤k) ≥ k − 1 for k ≥ 13 in MSB order). (c) N_min(k) < ∞ iff no separator has a DFA with **at most** k states (corrected after REFEREE1) | PROVED (§4) | check §9 (finite parts), check_lemmaN_bounds.py |
| 7 | N_min(≤k) grows slowly, at most about 4.7·k² for 8 ≤ k in the range searched (513 at k = 27 for base 2 MSB, 1071 at k = 18 for base 12 MSB). In base 2 MSB, 10 of the 20 jump values for k ≤ 27 are T^j(8) with |j| ≤ 3000 (15, 27, 30, 45, 55, 57, 129 = T^12(8), 243 = T^-17(8), 273 = T^-19(8), 511 = T^24(8)); for k ≤ 19 it is 9 of 15. The other 10, including the headline 513, are not within ±3000 steps of 8 (3 is on the cycle (2 3)) | EVIDENCE | logs/nmin_T_* |
| 8 | Conjecture C1: for every base 2^x 3^y and both orders, N_min(≤k) ≤ C·k^c for some constants | OPEN (evidence §5) | — |
| 9 | What kills small automata is mostly not the orbit of 8. Irreducible UNSAT cores at N_min use the orbit of 8 (about 30–60% of the core), the known cycles, and implications at points that are not within ±4000 steps of 8 (they lie on the orbits through 14, 40, 64, 80, 82, whose fate, and whether they meet the orbit of 8, is unknown). Keeping only the orbit labels (300 forward, 300 backward points) and dropping every implication makes the instance 10–50 times harder than keeping only the implications on [1, 3000] | EVIDENCE | logs/core_classes_*, logs/ablate_* |
| 10 | Labels only (300 forward points accepted, 300 backward points rejected, no invariance): UNSAT up to k = 15 (base 2 MSB) and k = 13 (base 3 LSB). The least J that defeats k states behaves like that of random controls with the same bit lengths | EVIDENCE | logs/jmin_*, logs/ablate_* |
| 11 | Seed-free search: no forward-invariant S with ≤ 11 states (base 2 MSB) or ≤ 9 states (base 3 LSB) has an entry point z ≤ 200 | PROVED (same caveats as 4) | logs/rigid_* |
| 12 | Wandering sets (F2), with the extra condition "D meets each dyadic block [2^m, 2^{m+1}), 3 ≤ m ≤ 10": the minimal automata are digit-restricted sparse sets (§6). The best base-2 example, "every 1 is followed by at least three 0s", wanders exactly for j ≤ 11 and fails at j = 12 because 32 = T^-12(8) is in it | PROVED (finite) / EVIDENCE (minimality) | logs/wander_*, check §8, check_d4_wander.py (added after REFEREE1) |
| 13 | Unions of the four known cycles, and their complements, are accepted as forward invariant by the exact checker. A broken cycle is rejected | PROVED (finite) | check §10 |

**Bounds (claim 4).** K is the largest k such that every size 1..k is UNSAT. "CEGAR"
is `sat.py`: N = 3000, 300 forward and 300 backward orbit labels, and a
counterexample loop that was never needed, because every instance was already
UNSAT in round 1. "N_min" is `nmin.py`: only 11 ∈ S, 8 ∉ S, and implications for
x ≤ N_min(k). Both encodings are valid, so the bound is the larger of the two.

| base | MSB first: K (method) | LSB first: K (method) |
|---|---|---|
| 2 | **27** (N_min; CEGAR 25) | **22** (N_min; CEGAR 19) |
| 3 | **23** (both) | **20** (both) |
| 4 | **21** (both) | **19** (N_min; CEGAR 18) |
| 6 | **21** (CEGAR; N_min 19) | **17** (both) |
| 12 | **20** (CEGAR; N_min 18) | **17** (CEGAR; N_min 16) |
| 5 (extra) | 20 (N_min) | 19 (N_min) |
| mixed, base 2 / base 3 on ⌊n/M⌋ | M = 36: **19** / **16** (N_min); M ∈ {6, 12, 18, 144}: 9 / 9 (CEGAR; base 3, M = 144: 8); M = 72: 8 / 9 | — |

No run returned FOUND for T (`summarize.py` prints `found=0` for every file).

## 1. The question as a finite search

The unknown is a DFA A with k states. Its language must be padding invariant
(MSB: δ(start, 0) = start; LSB: acc(p) = acc(δ(p, 0))), so that it defines a set of
positive integers. The forms are:

* `msb` and `lsb`: plain base-b DFAs, for b ∈ {2, 3, 4, 6, 12} (and 5).
* `mix` (the product form): n ∈ S iff the MSB DFA, started in a state z(n mod M)
  that the solver chooses, accepts the base-b digits of ⌊n/M⌋. With M = 2^i 3^j and
  b ∈ {2, 3}, this is "condition on n mod 2^i 3^j, refined by an automaton state of
  the remaining high digits". A union of classes mod M is the case k = 2.

The constraints, each of them necessary for every separator:
(i) T^j(8) ∈ S for 1 ≤ j ≤ J_f;
(ii) T^{-j}(8) ∉ S for 0 ≤ j < J_b;
(iii) x ∈ S ⇒ T(x) ∈ S for each x in a sample.
These become CNF: one-hot transitions, one state variable per trie node of each
sampled number, and one acceptance literal per number. SAT means a candidate. The
exact checker (§2) either certifies the candidate or returns x with x ∈ S,
T(x) ∉ S. The implications along x, T(x), T²(x), ... are then added (CEGAR).

## 2. Exact test of forward invariance (claim 1)

T is affine on the classes mod 3: x = u q + r -> y = v q + s, with
(u, r, v, s) = (3, 3, 2, 2), (3, 1, 4, 1), (3, 2, 4, 3). This list covers every x ≥ 1
(the class 0 is written as r = 3, q ≥ 0). For a mixed form, also split q by its
class mod M, so that x mod M and y mod M are fixed and ⌊x/M⌋, ⌊y/M⌋ are affine in
the new q. A violation is a q whose two affine images are accepted and rejected
respectively. Read q least significant digit first. The carries of the two
multiplications u·q + r and v·q + s stay bounded: if the carry is c and the multiplier is u, the next carry is
⌊(u·e + c)/b⌋ ≤ max(c, u), so every carry is at most max(initial carry, u). Each
image digit is fed into a least-significant-first acceptor of the language:

* for LSB order, the DFA itself;
* for MSB order, the subset automaton of the reversed DFA, started from the
  accepting set. A word is accepted iff the start state lies in the final subset.

The product of carries and acceptor states is finite. So a breadth-first search
either reaches a state with zero carries, a nonzero q and the pattern
"accepted / rejected", or exhausts the product. When it succeeds, the witness q
is rebuilt and checked directly (assertions in `violation`). This is the standard
proof that a regular set's image under a rational (here affine-on-classes) map
can be compared with a regular set. The check script compares the verdict with
brute force up to 3000 on 240 random DFAs (more than 50 of them violating), and
with the round-2 `autolib.closure_violation` on every T instance.

## 3. What an UNSAT result proves, and the caveats

Every constraint is necessary. So UNSAT at size k means that no padding-invariant
k-state DFA in BFS normal form recognises a separator. Symmetry breaking uses the
BFS normal form of Ulyantsev, Zakirzyanov and Shalyto (2015; quoted from memory:
every DFA whose states are all reachable has exactly one BFS numbering). The
minimal DFA of a set has all its states reachable, so running every k from 1
upward shows that no separator has a minimal DFA with ≤ K states. That counts the
smaller of the minimal DFAs of S and S ∪ {0}, since 0 is never constrained. In the
mixed form the BFS order starts from a virtual root whose edges are the class
starts.

Caveats:

1. The solver (CaDiCaL 1.5.3 through python-sat) produced no DRAT proofs, so every
   UNSAT result trusts the solver.
2. My implementation of the symmetry breaking was tested, not proved. Check §2b
   builds 150 random plain DFAs and 80 random mixed ones and confirms that each is
   still found with the breaking on. It also confirms that, on random labels, the
   least satisfiable k is the same with and without the breaking.

## 4. Two lemmas that say what the search can and cannot show

**Lemma A (PROVED).** S satisfies T(S) ⊆ S iff, for every orbit O of T, the set
S ∩ O is closed under T. Because T is a bijection, each orbit is a cycle or a
two-sided infinite chain ... T^{-1}(x), x, T(x), .... So S ∩ O is empty or all of
O when O is a cycle, and empty, all of O, or a ray {T^j(x_0) : j ≥ j_0} when O is a
chain. In particular, if S is a separator, then S ∩ Orb(8) = {T^j(8) : j ≥ 1}.
Indeed 11 ∈ S gives every T^j(8) with j ≥ 1. The complement of S is closed under
T^{-1} and contains 8, so it holds every T^{-j}(8). *Proof.* T(S) ⊆ S splits over
the T-invariant partition into orbits. A T-closed subset of a cycle is empty or
everything. A nonempty T-closed proper subset of a chain is the forward ray from
its least-time element; that element exists because the complement is closed
under T^{-1} and nonempty. ∎ So the on-orbit implications add nothing to the
labels (i) and (ii).

**Definition.** Fix a base and an order. N_min(k) is the least N such that no
k-state DFA (normal form) satisfies 11 ∈ L, 8 ∉ L and x ∈ L ⇒ T(x) ∈ L for every
1 ≤ x ≤ N. It is ∞ if there is no such N. Put N_min(≤k) = max over k' ≤ k.

**Lemma N (PROVED).**
(a) If 8 lies on a cycle C, then N_min(k) ≤ max C for every k.
(b) If the orbit of 8 is infinite, then for every N ≥ 11 a separator-on-[1, N]
exists with at most N + 2 states in MSB order (any base b), at most bN/(b−1) + 2
states in LSB order, and at most N + 2M states in the mixed form with modulus M.
Hence N_min(≤k) > N as soon as k reaches that number; in MSB order N_min(≤k) ≥ k − 1
for all k ≥ 13. In every case N_min(≤k) → ∞.
(c) N_min(k) < ∞ iff no separator has a DFA (in the normal form of the search)
with **at most** k states. So "N_min(k) < ∞ for all k" is exactly "no automatic
separator in this base and order". (Corrected after REFEREE1: the first version
said "whose minimal DFA has k states", which the proof does not give.)

*Proof.*
(a) The implications for the elements of C, all of them ≤ max C, carry 11 ∈ L
around the cycle to 8 ∈ L.
(b) For N ≥ 11, let L_N = ({T^j(8) : j ≥ 1} ∩ [1, N]) ∪ (N, ∞). It contains 11. It
does not contain 8, because the orbit never returns. It is closed on [1, N]: if
x ≤ N is in L_N, then x = T^j(8) with j ≥ 1, and T(x) = T^{j+1}(8) is either > N or
in the orbit part of L_N. In MSB order its Myhill–Nerode classes are: one class
for each value 0..N of a word that is still ≤ N, one class for all words with
value > N, and nothing else. So its minimal DFA has m ≤ N + 2 states, N_min(m) > N,
and hence N_min(≤k) > N for every k ≥ N + 2. Take N = k − 2.
*LSB order, base b.* Read a word w of length ℓ and value v < b^ℓ. If b^ℓ ≤ N, the
residual of w depends only on (v, ℓ). If b^ℓ > N, every extension with a nonzero
digit has value > N and lies in L_N, and the all-zero extensions have value v; so
the residual is one of two languages, according to whether v ∈ L_N. The number of
classes is at most Σ_{ℓ : b^ℓ ≤ N} b^ℓ + 2 < bN/(b−1) + 2.
*Mixed form, modulus M.* For each c mod M the set {w : Mw + c ∈ L_N} is a finite
subset of [0, ⌊N/M⌋] together with everything above ⌊(N−c)/M⌋, so its MSB automaton
has at most ⌊N/M⌋ + 2 states; using disjoint copies, one per start state, gives at
most N + 2M states.
The minimal automata satisfy the padding conventions of the search (leading zeros
in MSB order and trailing zeros in LSB order do not change the value), so they are
admissible. `check_lemmaN_bounds.py` builds exactly these automata for several N,
bases and moduli and compares them with L_N on [1, 4N] and on random integers below
10^30, for F = the sampled orbit of 8 and for random F.
(c) If N_min(k) = ∞, the nonempty finite sets A_N of k-state normal-form DFAs that
satisfy the constraints up to N decrease in N. Their intersection is nonempty,
and any DFA in it recognises a separator, recognised by some k-state normal-form
DFA, which need not be minimal. Conversely, suppose a separator has a DFA with
m ≤ k states; take its minimal DFA, with m' ≤ m states, all reachable. *Inflation:*
since bm' > m', some state s has two incoming transitions, and one of them is not
an edge of the BFS spanning tree (for the MSB start state it can be chosen other
than the forced loop δ(0, 0) = 0). Add a copy s′ of s with the same outgoing
transitions and the same acceptance and redirect that edge to s′. All states stay
reachable, the language and the padding conventions are unchanged, and the DFA has
one more state. Repeating gives a separator DFA in normal form with exactly k
states, which satisfies every finite constraint set, so N_min(k) = ∞. ∎

So the search could only ever prove N_min(k) < ∞, one k at a time. Any value it
finds is consistent with a cycle through 8 that is longer than the 10^5 steps
simulated so far. Lemma N(a) is visible in the controls: seed 44 saturates at
N_min = 111 = max of the 12-cycle from k = 12 on, and permswap saturates at 27. For
the seed 8, N_min(≤k) keeps growing: 513 by k = 27. That is consistent with
infinity, and equally with a cycle through 8 whose largest element is far beyond
513. A periodic 8 forces such a cycle, since no return occurs within 10^5 steps.

## 5. What the UNSAT cores say (claims 7–10)

* **Thresholds.** In base 2 MSB, N_min(≤k) jumps 20 times for k ≤ 27. Ten jump
  values are T^j(8) with |j| ≤ 3000: 15, 27, 30, 45, 55, 57, 129, 243, 273, 511 are
  T^2, T^-3, T^-5, T^-6, T^9, T^-10, T^12, T^-17, T^-19 and T^24 of 8. The other ten
  (3, 40, 75, 142, 224, 258, 292, 353, 474, 513) are not within ±3000 steps of 8;
  3 is on the cycle (2 3), and for the rest it is unknown whether they lie on the
  orbit of 8. So the jumps are mostly at orbit points only for k ≤ 19 (9 of 15).
* **Cores** (deletion-minimal sets of implications inside [1, N_min], from
  `core_classes.py`). For base 2 MSB at k = 14 the core has 84 implications: 26 on
  the orbit of 8, 14 on the known cycles, and 44 at points not within ±4000 steps
  of 8 (on the orbits through 14, 40, 64 and 82; the tags in `core_classes.py` are
  minima over ±4000 steps, and whether these orbits meet the orbit of 8 is unknown). Base 3 LSB is similar (k = 12: 93 = 30 + 12 + 51). The share not within
  ±4000 steps of 8 grows with k. Ablation agrees. With every implication removed and only
  the 300 forward and 300 backward orbit labels kept (`labels` in `ablate.py`), base
  2 MSB k = 15 takes 332 s, against 7 s with only 11 ∈ S, 8 ∉ S and the implications
  on [1, 3000] (`imps`); base 3 LSB k = 13 takes 558 s against 30 s. (In `ablate.py`,
  "off the orbit" means "not within ±5000 steps of 8".)
* **Reading.** By Lemma A, the reason a k-state automaton fails is a combination
  of constraints: it must cut the orbit of 8 exactly between 8 and 11, cut every
  other orbit that meets [1, N] at a single time (or not at all), and keep each
  known cycle wholly in or wholly out. Small automata cannot do all of this
  together on [1, N_min]. No short certificate pattern of the form "x_j forward,
  z_j backward, confused below g(j) states" appeared. The cores spread over
  several unrelated orbits and grow roughly linearly with k (base 2 MSB: 1, 6, 8,
  13, 17, 27, 29, 36, 39, 48, 64, 77, 84 for k = 2..14).
* **Labels only.** The least J that defeats k states with the labels alone, for the
  orbit against random lists of the same bit lengths, is:

  | | J_min for k = 1..8 |
  |---|---|
  | base 2 MSB, orbit | 1, 3, 3, 6, 8, 12, 19, 21 |
  | base 2 MSB, random | 13, 15, 16 at k = 8 |
  | base 3 LSB, orbit | 1, 3, 6, 9, 11, 21, 23, 26 |
  | base 3 LSB, random | 21, 21, 28 at k = 8 |

  To an automaton, the orbit labels look like random labels. The orbit is
  slightly easier to separate in base 2 MSB, which fits the rotation structure of
  the leading binary digits in `results/perm_1932_s8.md`.

**Conjecture C1 (OPEN).** For each base b = 2^x 3^y and each order there are
constants C and c with N_min(≤k) ≤ C·k^c for all k. Evidence: in all fourteen
cases searched (six bases × two orders, and the two mixed forms with M = 36), the
ratio N_min(≤k)/k² is at most 4.7 for every k ≥ 8. The maximum is 4.68, at base 12
LSB with k = 15 (1053/225). For base 2 MSB at k = 27 the ratio is 0.70. Ratios at
very small k are larger (up to 11 at k = 2), which is meaningless. *Significance:* by Lemma N(c),
C1 implies that no automatic separator exists in base b. It would also give an
effective bound: a k-state separator could be ruled out by checking an explicit
interval. It says nothing about whether 8 is periodic, by Lemma N(a,b). C1 would
strengthen the rigidity theorem claimed in `../rigidity/`. I did not try to prove
it.

## 6. Wandering sets (task item 5)

An entry set D (F2) contains 8 and satisfies T^j(D) ∩ D = ∅ for j ≥ 1. D = {8} works
whenever the orbit is infinite, so without an extra condition the question is
the original problem in disguise. I added "D meets every block [2^m, 2^{m+1}),
3 ≤ m ≤ 10" and asked for wandering up to j ≤ J. `wander.py` checks this exactly,
using the cylinders T^j(r + 3^j h) = c + 2^e h (F1, re-verified in check §8).

| J | base 2 MSB, minimal automaton | base 3 LSB, minimal automaton |
|---|---|---|
| 1 | 3 states: even numbers with no "11" in binary (D1) | 2 states: no ternary digit 1 (Cantor integers) |
| 2–3 | 5 states: D2 (contains 8 mod 16 and more) | 4 states |
| 4–6 | 5 states: D4 = "every 1 is followed by ≥ 3 zeros" | J = 4: 4 states; J = 5, 6: 5 states, sparse (8, 26, 62, 71, 170, ...) |

All of these sets are sparse: they restrict digits and have density zero. That
fits Theorem D of `../rigidity/` (the entry set of an automatic forward-closed set
has density zero). D4 wanders for j ≤ 11 and fails at j = 12 (exact check:
`check_d4_wander.py`, cylinders for all residues mod 3^j, j ≤ 12, each decided by a
complete carry-product search; none meet D4 at both ends for j ≤ 11, twelve do at
j = 12, one of them ending at 8). The reason is that
32 ∈ D4 and T^12(32) = 8 (brute force over D4 ∩ [1, 2^22]: the first collisions are
at j = 12, 41, 65, ...). The failure comes from the backward orbit of 8, the same
phenomenon as Lemma A.

## 7. Honest limits; where it stalled

* No separator was found, and none was expected: `../rigidity/` claims a proof for
  all bases 2^x 3^y. I did not referee that proof. In base 5 (outside its scope)
  my bounds are 20 (MSB) and 19 (LSB).
* The searches stall because the solver time grows by a factor of about 1.5–2.5
  per state. At the end the CEGAR runs took 500–800 s per k, and the N_min runs
  were cheaper. Pushing a base from k to k + 5 costs 10–100 times more time and
  proves nothing new in kind (Lemma N).
* Step (4) of the task asked for a human-readable family x_j, z_j that every small
  automaton must confuse. **I did not find one.** The cores are not of that shape.
  They mix the orbit of 8 with cycles and other orbits, and the labels-only
  problem behaves like random data. The precise statement that came out is
  Lemma N together with Conjecture C1. C1 is open because I have no handle on why
  small automata fail on a polynomial interval. A proof would probably need an
  effective form of the Cobham and Konieczny argument in `../rigidity/`.
* The mixed form was run only to k = 9 for most M (k = 19 / 16 for M = 36 through
  N_min). fx10 with its original seed 7 is UNSAT for the mixed form with M = 64 and
  k ≤ 6 (runs/fx10_s7_mix64.jsonl). That is correct and not a failure of
  validation: its separator is the trap plus a finite piece of the orbit of 7,
  which needs more states. With the entry seed T^11(7), the pipeline finds the trap
  itself.
* `ablate.py` ran with a timer that CaDiCaL rejects, so the logged ablation
  stopped at k = 16 (base 2) and k = 13 (base 3). The script now runs without a
  limit.

## Files

* `maps.py`: T, its inverse, the controls (permswap, T with seed 44), F1–F4, and
  the round-3 maps perm12_s7, fx10_64 (two seeds), swT2_8_s8 and race_s21.
* `exact.py`: automata (`Auto`) and the exact invariance test `violation`.
* `sat.py`: CNF builder, BFS symmetry breaking, CEGAR driver (`runs/*.jsonl`).
* `nmin.py`: N_min(k) (`logs/nmin_*.out`). `summarize.py`: contiguous bounds
  (`logs/summary.txt`).
* `rigid.py`: seed-free search. `wander.py`: wandering sets. `labels.py`,
  `jmin.py`: labels-only separation. `ablate.py`: ablation. `cores.py`,
  `core_classes.py`: UNSAT cores (`cores_out/`, `logs/core_classes_*`).
* `check.py`: exits 0 only if all checks pass (42,755 assertions, about one minute
  on one core; `.venv/bin/python check.py`). Sections: 1 maps against the census
  step functions; 2 exact checker against brute force and autolib, and soundness
  of the symmetry breaking; 3 validation finds, each verified three ways (exact
  product check, brute force to 2·10^5 (6·10^4 when the map's modulus is ≥ 100) plus random x < 10^30, and autolib or a
  residue check); 4 periodic controls UNSAT; 5 small T bounds re-proved; 6 a core
  on the orbit; 7 the J_min row; 8 cylinders and wandering sets; 9 N_min values
  recomputed and sharp, T44 saturation, L_N of Lemma N; 10 unions of cycles.
* `check_d4_wander.py` (after REFEREE1): exact check that D4 wanders for j ≤ 11 and
  not at j = 12, plus the brute-force collision times; about 3 s. Called from check §8.
* `check_lemmaN_bounds.py` (after REFEREE1): builds the automata of the proof of
  Lemma N(b) and checks their languages and sizes; under a second. Called from check §9.
* `referee1_check.py`, `REFEREE1.md`: the referee's independent script and report.
* `.venv/`: python-sat environment (`./.venv/bin/python`).

## Revision after REFEREE1

The referee confirmed every claim and asked for four small repairs. All are made.

1. **Lemma N(c) was misstated (WRONG as written, now corrected).** It said
   "N_min(k) < ∞ iff there is no separator whose minimal DFA has k states". The
   compactness argument gives a separator with *some* k-state normal-form DFA, not
   a minimal one, and the converse fails as stated because DFAs can be inflated.
   The statement now reads "with a DFA of at most k states", and the proof includes
   the inflation step (copy a state, redirect a non-tree edge). The consequence
   used elsewhere, "N_min(k) < ∞ for all k iff no automatic separator in this base
   and order", and Conjecture C1's consequences are unchanged.
2. **Lemma N(b), "any base and order give a linear bound", had no proof (GAP, now
   closed).** §4 now proves the bounds N + 2 (MSB, any base), bN/(b−1) + 2 (LSB) and
   N + 2M (mixed form), and `check_lemmaN_bounds.py` builds exactly those automata
   and checks them.
3. **Claim 12 (D4 wanders exactly for j ≤ 11) was labelled PROVED (finite) but the
   folder checked only j ≤ 5 (GAP, now closed).** `check_d4_wander.py` checks every
   cylinder mod 3^j for j ≤ 12 with an exact, complete carry-product search that is
   independent of `wander.py` (cylinders by symbolic composition of the affine
   branches, a hand-written LSB reader of D4 compared with a regex and with the
   README's DFA). Result: no cylinder meets D4 at both ends for j = 1..11; twelve do
   at j = 12, one ending at 8. This agrees with the referee's check. A mutated
   reader ("at least two 0s") makes the script fail, so it can fail.
4. **Wording.**
   * Claim 7 and §5: the jump values of N_min(≤k) are orbit points (within ±3000
     steps) for 10 of 20 jumps up to k = 27 and 9 of 15 up to k = 19; the headline
     513 is not within ±3000 steps of 8. The old "mostly orbit points" is withdrawn
     for the full range.
   * "Off the orbit" and "other orbits" now read "not within ±3000 (±4000, ±5000)
     steps of 8", with the window used by each script. Whether these points lie
     on the orbit of 8 is unknown. This does not affect soundness: every
     implication is a necessary constraint whatever orbit it lies on.
   * The ablation sentence now names the two instances compared (`labels` against
     `imps`).
   * `maps.py`: the race_s21 note now says that {v2 < v3} is round 3's divergence
     certificate (it contains the seed 21), not a separator in this folder's sense.
   * The referee also noted that the carry bound "max(u, v) + max(r, s)" in §2 was
     wrong as a bound, because the initial carry ⌊X0/M⌋ can be larger; any finite
     bound suffices, and §2 now states and proves max(initial carry, multiplier).

No claim changed status except that claim 12's PROVED (finite) label is now backed
by a check in the folder.

## Revision after REFEREE2 (applied by the coordinating session, 29 Nov 2026)

REFEREE2 confirmed every result and asked for two wording completions, recorded here:

* Lemma N(c): the inflation step is written for most-significant-digit-first automata. It also
  holds for least-significant-first and for the mixed form: at least (b-1)m' transitions are
  neither tree edges nor forced start loops, and a copied state preserves those conventions
  (see REFEREE2.md, item 6).
* The statement that the orbit of 8 accounts for "about 30 to 60%" of an UNSAT core holds for
  k >= 5; it is 4/6 at k = 3 and 7/8 at k = 4.
