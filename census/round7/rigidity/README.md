# Round 7, lens "rigidity": no automatic separator in bases 2^x 3^y

**Headline (PROVED, using Konieczny's asymptotic Cobham theorem, whose
statement I checked in the arXiv source).** Let $b=2^x3^y$ with $x+y\ge1$ (for
example 2, 3, 4, 6, 8, 9, 12, 18, 24, 27, 36, ...). If a set $S$ of nonnegative
integers is recognised by a finite automaton reading base-$b$ digits (in either
order, any number of states) and $G(S)\subseteq S$ for Collatz's 1932
permutation $G$, then $S$ is a finite union of $G$-cycles or the complement of
one. So no such automaton separates $11=G(8)$ from 8. The orbit of 8 itself is
untouched: if it is infinite, its forward ray is a separator that just is not
automatic in these bases.

This builds directly on two earlier notes in the repository. They are the
"codex" work the user pointed to.

* `output/pdf/binary_invariant_classification.pdf` proved the case $b=2$.
* `output/tex/smooth_base_invariants.tex` proved for $b=2^x3^y$ that $S$ or its
  complement has density zero. It left open whether the thin side is finite (its
  Remark "Why exactness is missing") and did not write out $b=3^y$.

The new ingredients here close that gap:

* Lemma 7: in base $2^x3^y$ the limiting significands of any infinite forward-
  or backward-closed set have Lebesgue measure at least $1/(y(x+2y))$ (or $1/x$
  when $y=0$). Both slopes $2/3,4/3$ act on $\log_b$ as multiples of the single
  irrational rotation by $\log_b 2$, after multiplying angles by $y$.
* Lemma 8: an automatic set whose limiting significands have positive measure
  has positive upper density, via a Lebesgue density point and a "full" state.

I also proved that the density-zero step (Theorem D) holds in **every** base.
The whole argument runs for a class of maps ("3:2 maps") that also contains the
census maps perm_swap and perm_b.

## Results

| id | statement | status | file |
|---|---|---|---|
| Main Theorem | $R$ a 3:2 map, $b=2^x3^y$, $S$ $b$-automatic with $R(S)\subseteq S$ $\Rightarrow$ $S=(P\setminus F_2)\cup F_1$ with $P$ an $R$-invariant union of classes mod $m$, $\gcd(m,6)=1$, and $F_1,F_2$ finite unions of cycles | PROVED (uses Konieczny Thm B) | rigidity_theorem.md §0–5 |
| Corollary 1 | for $G$ and for perm_b: $S$ is a finite union of cycles or its complement; no $2^x3^y$-automatic separator for any seed (8 for $G$, 7 for perm_b); no ultimately periodic separator (F3) | PROVED | §0, Lemma 6 |
| Corollary 2 | perm_swap: $P$ is constant mod $m$ when $5\nmid m$; for $5\mid m\le400$ the only blocks are $5\mathbb Z/m$ and its complement | PROVED / EVIDENCE | Lemma 6, check 4 |
| Theorem D | for every base $b\ge2$, the entry set $D=\{n\notin S:R(n)\in S\}$ of an automatic forward-closed set has density zero, i.e. $1_S\circ R\simeq1_S$ | PROVED | §2 |
| Lemma 7 | angle lemma, base $2^x3^y$ | PROVED (new) | §5 |
| Lemma 8 | regular sets with positive-measure significand closure have positive upper density | PROVED (new) | §5 |
| Proposition F | if $D$ is finite, the Main Theorem's conclusion holds and $D=\emptyset$, using only classical Cobham (no Konieczny, no Lemma 7) | PROVED | §6 |
| small-automaton census | every forward-closed DFA set on $[1,N]$ found is a union of the four known cycles or its complement (base 2 up to 4 states, base 3 up to 4 msd, base 4 up to 3, bases 6 and 9 up to 2) | EVIDENCE | small_automata.c |
| neighbour maps | each map with a known separator violates a named hypothesis (table in §8) | PROVED (finite facts) | check_neighbours.py |
| other bases (5, 10, 15, 30, ...) | no automatic separator | OPEN | §7 |

## How the proof goes (one paragraph)

Let $f=1_S$. (1) Lemma 1: the entry set $D$ is a wandering set, and it is
automatic (the graph of $G$ is Presburger definable). (2) Lemma 2: 3-adic
cylinders map onto 2-adic classes, $G^k(3^kq+r)=2^eq+\beta$, and the weights
$2^{-e}$ are conserved under refinement (W). Lemmas 3a–3c: an automatic set of
positive density fills a cylinder evenly in log density. So positive density of
$D$ would give infinitely many disjoint images $G^K(D)$ with log density bounded
below, a contradiction (Theorem D). (3) Thus $f\circ G\simeq f$. The backward
cylinders turn the $b$-kernel into a finite-mod-$\simeq$ 2-kernel (Lemma 4).
Konieczny's Theorem B then gives $f\simeq p$ periodic with $p\circ G=p$, and
Lemma 6 makes $p$ constant. (4) The thin side $S\triangle P$ is automatic, of
density zero, and closed under $G$ or $G^{-1}$. Lemma 7 says that if it were
infinite its significands would fill positive measure, and Lemma 8 would then
give positive density. So it is finite, hence a union of cycles (Lemma 0).

## Checks (all exit 0 and can fail)

* `python3 check.py`: runs everything below, quick mode (about 10 s).
* `check_cylinders.py`: Definition 1 for $G$, perm_swap and perm_b. Forward and
  backward cylinders to depth 9 by the proof's induction, cross-checked by
  iteration. The weights identity (W) with exact fractions. Residue-graph blocks
  for $m\le400$. Known cycles: invariance of their unions, empty entry set, and
  the exact kernel identity. Angle identities to 60 digits.
* `check_neighbours.py`: for swT9_15 the known separator is closed, its entry set
  has density $5/36$, and dens $Q^K(D)$ decreases (0.139 → 0.039 by $K=6$). For
  $G$, dens $G^K(C)$ is constant on 3-adic classes. swT2_8, swT9 and perm12 are
  not 3:2 maps, and perm12's separator entry set has density $1/12$. shiftT $J$
  has a cofinite separator because 2 has no preimage. $F_t$ is 2-to-1.
* `check_small_automata.py [--quick]` with `small_automata.c`: exhaustive DFA
  enumeration. It first runs a self-test with $n\mapsto n+2$, which must report
  the odd numbers as a nontrivial survivor (exit 1), so the classifier can fail.

Full census, run during this work (all nontrivial = 0):

| base | states | order | window N | automata | survivors (all trivial) |
|---|---|---|---|---|---|
| 2 | 3 | msd / lsd | 4096 | 5,832 each | 2,796 / 3,664 |
| 2 | 4 | msd / lsd | 16384 | 1,048,576 each | 354,304 / 503,512 |
| 3 | 3 | msd / lsd | 6561 / 6561 | 157,464 each | 52,008 / 58,036 |
| 3 | 3 | msd | 19683 | 157,464 | 52,008 |
| 6 | 2 | msd / lsd | 7776 | 16,384 each | 8,324 / 8,332 |
| 4 | 3 | msd | 16384 | 4,251,528 | 1,194,444 |
| 9 | 2 | msd | 6561 | 1,048,576 | 525,316 |
| 3 | 4 | msd | 6561 | 268,435,456 | 50,124,736 |

The base-3 rows with 4 states took about 20 minutes. Base 12 with 2 states and
base 2 with 5 states were started but did not finish within 25 minutes, so they
are not reported.

## Honest limits

* **External theorem not re-proved.** Konieczny, *An asymptotic version of
  Cobham's theorem*, arXiv:2209.09588, Definition 1.1 and Theorem B. The
  statement is quoted verbatim from the PDF in rigidity_theorem.md §3. I did not
  check its proof. Proposition F avoids it, but only for finite entry sets.
* **Standard automata facts quoted from memory**: msd/lsd equivalence, kernel
  criterion, closure under Presburger-definable maps (Büchi–Bruyère), and
  classical Cobham (1969).
* **Nobody else has refereed this.** The proofs are written out in full. The
  checks confirm only the finite identities (cylinders, weights, residue blocks,
  angle algebra, neighbour facts) and give small-automaton evidence.
* **Scope.** Only bases whose prime factors are 2 and 3. Boolean combinations of
  sets automatic in different bases are not covered.

## What stayed open, and exactly where it stalls

1. **Bases with a prime $p\ge5$** (5, 10, 15, 30, ...). Theorem D still gives
   $1_S\circ G\simeq1_S$. The base change (Lemma 4) needs every $b$-kernel class
   mod $b^a$ to be produced by backward cylinders, which are classes mod
   $2^\ell$ composed with $3^i$ scaling. The factor $p^a$ is never produced, so
   no asymptotic automaticity in a second, independent base results, and
   Konieczny cannot be applied. Lemma 7 also fails there: $\log_b(2/3)$,
   $\log_b(4/3)$ and 1 are rationally independent, and a closed set needing only
   *one of two* independent rotations as successor can avoid an arc.
2. **perm_swap's periodic invariant sets for $5\mid m$** are classified only for
   $m\le400$ (EVIDENCE).
3. **swT9 (CLS-055) and the other open swap neighbours** are not 3:2 maps. The
   weights identity (W) fails for them (dens $Q^K(8\bmod27)$ is not constant),
   so this argument says nothing about automatic separators there.
4. **The orbit of 8.** Untouched, as it must be.

## Files

* `rigidity_theorem.md`: statements and complete proofs, the stall analysis
  (§7) and the neighbour table (§8).
* `check.py`, `check_cylinders.py`, `check_neighbours.py`,
  `check_small_automata.py`, `small_automata.c`.

## Revision after REFEREE1 (applied by the coordinating session, 29 Nov 2026)

The referee found no mathematical error. Its labelling corrections, which override any earlier
wording in this folder:

* The Main Theorem and Corollary 1 are **proved modulo Konieczny's Theorem B (arXiv:2209.09588),
  which is an arXiv preprint for which no journal version was located** [corrected 3 Dec 2026:
  the theorem is published, J. Konieczny, Acta Arithmetica 211 (2023) 323-343; see
  `../../round9/literature/rigidity.md`. The journal text itself was not accessible to the check;
  the statement was verified against the arXiv version]. Its statement was
  checked against the source; its proof was not checked by anyone here.
* perm_b is a conjugate of G (B = tau^{-1} G tau), so "no automatic separator for seed 7 of
  perm_b" is the same statement as for seed 8 of G, not an additional result.
* In the section 8 table, the swT2_8 separator count and the race_s21 row are not machine-checked;
  read their status as "finite facts, not all checked". Lemmas 7 and 8 do apply to swT9_15 and to
  J, and are consistent with them.
* In `check_neighbours.py` the reference "Lemma 3" should read "Lemma 1".

Second reading outside the loop: Lemma 7, Lemma 8 and the final assembly of the Main Theorem were
read line by line and hold. Theorem D and the bridge lemmas were not re-read beyond the referee's
check.
