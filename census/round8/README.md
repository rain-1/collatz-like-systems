# Round 8 (29 November 2026): a sustained attack on the orbit of 8

Collatz's 1932 permutation T(3q) = 2q, T(3q+1) = 4q+1, T(3q+2) = 4q+3. **The orbit of 8 is still
undecided.** Four lenses, each refereed (two of them twice); `../round8_results.json` holds the
claims and verdicts. Agent-written and agent-refereed; no human review. The referees' label fixes for
`existence` and `cycle_equation` are recorded at the end of those folders' READMEs. Later work by
another session raised the period bound for a cycle through 8 to 694,080,015
(`../results/perm_1932_ledger.md`).

## What is now proved

| Folder | Result | Status |
|---|---|---|
| `cycle_equation` | **All cycles with at most 95 runs are the known ones**: (1), (2 3), (4 5 7 9 6) and the 12-cycle through 44. Proof: a closing identity, a height-growth lemma, Matveev's bound (statement checked against a published source) and an exact enumeration of all 1.13e11 candidate minima | PROVED, refereed |
| `cycle_equation` | 8 does not return within 150 million steps in either direction (exact arithmetic). A cycle through 8 has period at least 301,143,193 and at least 193.7 million runs | PROVED, refereed |
| `cycle_equation` | Proposition D: identities of this kind cannot give much more than direct iteration | PROVED |
| `sixadic` | T on the 6-adic integers is a homeomorphism conjugate to the full 3-shift, and it is totally dissipative with an explicit wandering set W of measure 0.049779559 | PROVED, refereed twice |
| `sixadic` | 8 lies in W if and only if every one-sided periodic rational shadow of 8 lies below 8; this would imply escape. It holds for every window up to 10^7 steps, and no finite computation can certify it | PROVED equivalence; the condition is OPEN |
| `sixadic` | The minima of orbits have upper density at most 0.0498, so at most 0.0498 X distinct orbits meet [1, X] (observed 0.049765 up to 10^7). No new cycle of T has length up to 15600 | PROVED |
| `existence` | All 12 census "3:2 maps" are translates of T on (1/D)Z for D = 1, 5 or 7 (perm_swap is T on (1/5)Z; perm_b is T(x+1) - 1), so they pose one question: does T have a non-periodic rational point? | PROVED, refereed |
| `existence` | None of the three mechanisms that have produced provable infinite orbits elsewhere (a point with no predecessor, divisible moduli, characteristic 2) is available for these maps | PROVED |
| `existence` | If every integer were periodic, the cycles meeting [1, N] would have total length at least 0.0084 N log2 N - 2N. Not a contradiction by itself | PROVED |
| `existence` | The orbits of 8, 14, 40, 64, 80, 82 are pairwise disjoint and do not return within 10^7 steps each way | PROVED by computation |
| `word` | A phase-closure lemma gives period at least 18,749,325 by an argument other than iteration (superseded numerically by the 3e8 bound above) | PROVED, refereed twice |
| `word` | The branch word of 8 over 16 million letters matches independent random controls in every statistic tried; its leading-digit word is Sturmian with slope log2(4/3), as for any orbit | EVIDENCE |

## Where it stands

* No infinite orbit is proved for T or any sibling; no cycle beyond the four known ones exists
  with at most 95 runs or length up to 15600.
* The sharpest reformulation is the six-adic one: 8 escapes if all its periodic shadows lie
  below it. This is an infinite family of inequalities with no finite certificate.
* Next steps the lenses propose: extend the run classification to 112 runs (about 3 CPU-days);
  a subquadratic iteration to about 10^9 steps; a rigorous average over the sibling maps T_D of
  the count of integer periodic points; and a lower bound on the number of distinct orbits.
