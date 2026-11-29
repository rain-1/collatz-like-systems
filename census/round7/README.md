# Round 7 (28-29 November 2026): can a finite automaton prove that 8 escapes?

Collatz's 1932 permutation T(3q) = 2q, T(3q+1) = 4q+1, T(3q+2) = 4q+3. The orbit of 8 is
infinite if and only if there is a set S with T(S) inside S, 11 in S and 8 not in S. Earlier
work in `../results/perm_1932_s8.md` showed S cannot be a union of residue classes. This round
asked whether S can be recognised by a finite automaton reading digits.

**Answer: no, in every base whose only prime factors are 2 and 3** (2, 3, 4, 6, 8, 9, 12, ...),
for any number of states and either digit order. This is proved modulo one external theorem
from Konieczny's asymptotic Cobham theorem (published in Acta Arithmetica 211 (2023); the first
version of this file called it an unrefereed preprint, which was wrong). Bases with another prime factor are open. The orbit of 8 itself
is untouched. `../round7_results.json` holds all claims and verdicts. Agent-written and
agent-refereed; no human review.

| Folder | Result | Status |
|---|---|---|
| `rigidity` | Main Theorem: if S is automatic in base 2^x 3^y and T(S) is inside S, then S is a finite union of cycles or the complement of one. So no such automaton separates 11 from 8. The same holds for all "3:2 maps", including perm_swap | PROVED modulo Konieczny's Theorem B (arXiv:2209.09588; statement checked, proof not checked, no journal version located). One referee pass, no mathematical error found |
| `rigidity` | Theorem D: in EVERY base, the set of entry points of an automatic forward-closed set has density zero | PROVED |
| `rigidity` | Finite entry set: the Main Theorem's conclusion by classical Cobham alone | PROVED (Cobham quoted from memory) |
| `rigidity` | Every map with a known separator breaks a named hypothesis of the proof | finite facts, mostly checked |
| `search` | No separating automaton with up to 17 to 27 states (by base and digit order; bases 2, 3, 4, 6, 12 and also 5), nor in a mixed residue-plus-automaton form up to 19 states. The pipeline first rediscovered every known separator for the modified maps | SAT results, re-solved independently at small sizes; no proof certificates from the solver |
| `search` | Lemma N: the search can never decide the fate of 8; what it measures is, for each size k, a finite bound N_min(k) that is finite exactly when no k-state separator exists | PROVED; two referee passes |

## What this means

* The automaton route to proving that 8 escapes is closed in the natural bases. A separator, if
  it exists, is not a regular set of binary, ternary or base-6 strings.
* It rests on earlier notes in the repo for base 2 and on two new lemmas: an infinite set closed
  under T or its inverse has limiting leading digits of positive measure in base 2^x 3^y, and an
  automatic set with that property has positive density.
* Still open: bases with a prime factor 5 or more (the search covered base 5 up to 20 states and
  found nothing); Boolean combinations of sets automatic in different bases; an effective bound
  N_min(k) polynomial in k.
