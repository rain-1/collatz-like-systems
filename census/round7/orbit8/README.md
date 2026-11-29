# The orbit of 8 under the 1932 permutation: an attempt, a normal form, and the state of play (29 Nov 2026)

**Outcome: NOT CLASSIFIED.** I found no proof that the orbit of 8 is infinite and no cycle.
Written outside the prover/referee loop; not refereed. `runs.py` reproduces the checks.

## Three-centre normal form (PROVED, direct computation; checked for 2 <= n < 200000)

T has three 3-adic fixed points, 0, 1 and -1, and near each it is a pure scaling:
T(n) = (2/3) n on multiples of 3, T(n) - 1 = (4/3)(n - 1) on n = 1 mod 3, and
T(n) + 1 = (4/3)(n + 1) on n = -1 mod 3. So for n outside {0, 1}, with c in {0, 1, -1} the
centre congruent to n mod 3, k = v_3(n - c) and n = c + 3^k m:

    T^k(n) = c + 2^{a k} m,     a = 1 for c = 0,  a = 2 for c = 1 or -1,

and the next centre is different. The inverse map (Conway's "amusical permutation") is the same
statement with 2-adic depth turned back into 3-adic depth. So an orbit is a sequence of runs
(c_i, k_i, m_i), and consecutive runs are linked by one equation

    2^{a_i k_i} m_i - 3^{k_{i+1}} m_{i+1} = c_{i+1} - c_i,   a number in {±1, ±2}.

The orbit of 8 starts (-1, 2, 1), (0, 1, 5), (1, 2, 1), (-1, 2, 2), (1, 1, 10), (-1, 1, 14),
(1, 3, 2), (0, 1, 43), ... Over its first 200000 runs the run lengths have frequencies 0.6662,
0.2228, 0.0742, 0.0248 for k = 1..4 (geometric law: 0.6667, 0.2222, 0.0741, 0.0247), each centre
is used one third of the time, and the longest run has k = 11.

## What the polynomial result says about the integer problem

In the polynomial analogue (`../poly1932`) the infinite orbit alternates between runs about two
centres whose lengths double, because (1+t)^{2^m} and (1+t+t^2)^{2^m} are sparse. In the link
equation above this would mean exponents k_i that grow geometrically with cofactors m_i that
stay bounded: 2^A m - 3^k m' = d with A, k large and m, m' small. For integers that is excluded
by lower bounds for linear forms in two logarithms (for fixed small m, m', d there are finitely
many solutions). So the polynomial mechanism provably has no integer counterpart: an integer
orbit cannot escape by long structured runs. It can only escape the way a typical orbit does,
by drift, with run lengths that look random. That is consistent with the data above.

## Why I could not go further

* The run coordinates make the problem look like a 3-adic "4n ± 1" map with multiplier
  4·2^{k-1}/3^k per run and positive drift. Proving that one given integer orbit of such a map
  is unbounded is the same kind of statement as proving that a given 5n+1 orbit diverges, which
  is open.
* The extra structure here is that T is a bijection, so "infinite" is equivalent to "not
  periodic". The cycle equation obtained by going once round a cycle through 8 has one term per
  run. For a bounded number r of runs it has finitely many solutions (two-logarithm bounds give
  bounded exponents; sketch, not written out), and the existing period bound in
  `../../results/perm_1932_s8.md` is of this kind. For the number of runs growing with the
  period nothing is known. This is the same "sum with a growing number of terms" obstacle as in
  the split5_3 work.
* Conway discussed exactly this question (the cycle of 8 under the amusical permutation) as his
  example of a statement that is very likely true and may not be provable at all
  ("On unsettleable arithmetical problems", Amer. Math. Monthly 2013; quoted from memory).

## What is proved about the orbit of 8 in this repo, in one place

* It is either a cycle through 8 or infinite in both directions (bijection).
* No union of residue classes separates its future from 8, at any modulus
  (`../../results/perm_1932_s8.md`).
* No finite automaton in base 2, 3, 4, 6, 9, 12, ... does either (`../rigidity`, modulo an
  arXiv preprint).
* No return within 1.5 million steps in either direction; both ends exceed 120000 bits.
* A cycle through 8 would need period at least of the order exp(number of drops), and its
  leading binary digits would have to deviate from the irrational frequency log2(4/3)
  (`../../results/perm_1932_s8.md`).
