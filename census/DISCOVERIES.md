# What rounds 3 to 9 found (30 November 2026)

This is the summary of the results of rounds 3 to 9 of the census work, sorted by how new the
literature check of round 9 found them.

**Status of everything here.** Agent-written and agent-refereed; no human mathematician has read
any of it. "New" means only that the searches recorded in `round9/literature/` found no prior
statement; several older sources were read through surveys or reviews, and each report says which.
**No open census question was settled, and the orbit of 8 under the 1932 permutation is still
open.**

The 1932 permutation is T(3q) = 2q, T(3q+1) = 4q+1, T(3q+2) = 4q+3.

## 1. Looks new

| Result | Statement | Where |
|---|---|---|
| No finite-automaton separator | A set that is automatic in a base 2^x 3^y and forward-closed under T is a finite union of cycles or the complement of one. So no proof that 8 never returns can take the form of a digit pattern recognised by a finite automaton in these bases. Rests on Konieczny's asymptotic Cobham theorem (Acta Arith. 211 (2023) 323-343). | `round7/rigidity/`, `round7/search/`; paper `output/pdf/automatic_invariant_sets_1932.pdf` |
| Count law past the digit horizon | For 3x+1, the number of starts below X not yet dropped after b halvings matches the in-horizon prediction at depths up to log2 X + 0.475 log2 log2 X, for almost every octave, with a power saving. General version for unit-multiplier table maps with constant h/2. Earlier results control typical orbits, not this rare survivor set. | `round5/microrange/`, `round5/fourier/`, `round6/countlaw_wide/`; paper `output/pdf/count_law_beyond_horizon.pdf` |
| Sibling-average theorems | Exact formulas for the number of cycles of a given period of the maps T_D, averaged over denominators D. Almost all D have no new cycle of length up to about 1.04 ln D ln ln D. At least 61% of D have a cycle of length in [23, 200], so "almost all siblings have no long cycles" is false. No literature check was run on these. | `round9/sibling_average/` |

## 2. Partly new

| Result | What is new | What was known | Where |
|---|---|---|---|
| Cycles of T with at most 112 runs are (1), (2 3), (4 5 7 9 6) and the 12-cycle through 44 | The range of 10 to 56 local minima, and explicit constants with no search threshold | Simons (Acta Arith. 131, 2008, Lemma 23): all cycles with at most 9 local minima. Atkin (1966): no other cycle of period below 200 | `round8/cycle_equation/` (95 runs), `round9/r112/` (112 runs, finished 30 Nov) |
| A provably divergent orbit for the map A3 over F_3 | Divergence at negative mean drift, and any example over F_3 | Matthews-Leigh (1987): divergent polynomial trajectories over F_2 at zero or positive drift | `round6/a3_divergence/`; paper `output/pdf/a3_divergent_orbit.pdf` |
| split5_3 (even n/2; 1 mod 4 to 5n+3; 3 mod 4 to n+3) | The map-specific theorems: the chain theorem (an escaping orbit forces at least 31 permanent survivors per 10 octaves), sharp survivor asymptotics, the two-ends count law, the S-unit cutoffs. Mostly Codex's work, refereed here | Every technique has a 3x+1 prototype (Terras, Lagarias 1985, Simons-de Weger, Evertse) | `round2/rewriting/split5_3_s27.md`, `round5/split5_3_target/` |
| Polynomial analogue of T over F_2: the orbit of t^3 is infinite | The statement for a permutation analogue | The proof device (closed forms with runs of doubling length) is Matthews-Leigh's | `round7/poly1932/` |

## 3. Structural results (novelty mostly not checked)

- **Trichotomy for unit-multiplier table maps** (`round3/dichotomy/`, `round4/lundberg/`,
  `round6/decide_wide/`). Every such map is of one of three types: (a) all residue cycles contract,
  and a descent certificate exists; (b) isolated expanding cycles, still provable; (c) free
  re-entry, and no certificate of this kind exists. The tail exponent and the run exponent agree
  exactly for types (a) and (b) and differ strictly for (c). All 227 open table maps in the census
  are type (c).
- **Two closed routes** (`round6/`). The isolated-cycle method cannot occur for prime-modulus Markov
  tables or the mod-4 tables, which is where most open census maps live. And every map with free
  re-entry has exponentially many non-descending residue words, so no such map has only rigid
  survivors.
- **Chain structure for any contracting unit-multiplier map** (`round6/chain_wide/`). A
  hypothetical escaping orbit visits at most X^theta values below X and forces at least A(B)
  survivors in every B octaves.
- **Congruence loss for T** (`round8/reset_reachability/`). T^n(u + 2^M 3^(n+j) t) = T^n(u) +
  2^(E+M) 3^j t, so congruence information about a start is lost across transitions and no finite
  modulus decides a "decrease, increase, decrease" pattern.
- **Six-adic picture of T** (`round8/sixadic/`). T extends to a homeomorphism of Z_3 x Z_2
  conjugate to the full 3-shift. The wandering set has measure 0.0498, and 8 lies in it exactly
  when all its one-sided periodic shadows stay below 8.
- **The polynomial analogue of the count law is false** (`round5/funcfield/`): Frobenius gives
  about X^h periodic points. Any proof of the count law for integers must use something specific
  to integers.

## 4. A conjecture with good evidence

Conjecture E_0 (`round4/lead/CONJECTURE.md`): integers are generic beyond their own digits. The
count of starts below X surviving b halvings is about X P(b) for b up to K log X, with critical
constant 1/(1 - h): 19.98 for 3x+1, 2.385 for split5_3, 3.98 for K7. The data fits. For 3x+1 it
implies the Collatz conjecture, so it is as hard.

## 5. What is missing

For both the orbit of 8 and split5_3 the gap is the same: control of S-unit sums whose number of
terms grows with the exponents. Linear forms in logarithms and the S-unit theorem handle a bounded
number of terms; nothing known handles a growing number.

## 6. Computations worth keeping

- T: all cycles with at most 112 runs (1.41e12 candidate minima, exact arithmetic, checksummed).
- The orbit of 8 does not return within 1.5e8 steps in either direction; a cycle through 8 has
  period at least 694,080,015 (Codex, `results/perm_1932_ledger.md`).
- Decision procedure run on all 540 census table maps and about 54 million tables in 18 families
  (`round6/decide_wide/`).
