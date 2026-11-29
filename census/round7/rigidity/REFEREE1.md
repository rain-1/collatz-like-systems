# Referee report 1: round7/rigidity

**Referee check.** `python3 referee1_check.py`, written from scratch, shares no
code with the author's scripts. It exits 0 and takes about 25 s. It contains
negative and positive controls, so it can fail. During development it did fail,
on bugs in my own controls, which I then fixed.

**Author's checks.** `python3 check.py` exits 0. I also re-ran four rows of the
full census with the author's `small_automata.c`: base 2 with 4 states (msd and
lsd), base 4 with 3 states msd, and base 9 with 2 states msd. All four
reproduced the README's numbers exactly, with nontrivial = 0.

**Overall.** I re-derived every proof line by line and found no mathematical
error. The headline result holds as stated, modulo Konieczny's Theorem B: every
$2^x3^y$-automatic $G$-forward-closed set is a finite union of cycles or the
complement of one, so no such automaton separates 11 from 8. What needs fixing
is labelling and bookkeeping (below), not the mathematics.

## External theorem

I downloaded the LaTeX source of arXiv:2209.09588 myself, independently of the
author. The author's quotations match the source verbatim:

* Definition 1.1 (asymptotically $k$-automatic iff $|\mathcal N_k(f)/{\simeq}|<\infty$);
* the kernel $\mathcal N_k(f)=\{n\mapsto f(k^\alpha n+r): r<k^\alpha\}$;
* $\simeq$ means agreement off a set of natural density zero
  ($|\{n<N: f\ne g\}|/N\to0$);
* Theorem B ("$f$ $k$-automatic and asymptotically $l$-automatic,
  $k,l$ multiplicatively independent $\Rightarrow$ $f$ asymptotically equal to a
  periodic sequence").

The hypotheses are used correctly. For $y\ge1$, $f$ is $b$-automatic and
asymptotically 2-automatic. For $y=0$, $f$ is 2-automatic and asymptotically
3-automatic.

**Caveat the folder omits.** The arXiv page lists only v1 (20 Sep 2022) and no
journal reference. A web search found no journal version. Konieczny's later
paper "On asymptotically automatic sequences" (arXiv:2305.09885) appeared in
Acta Arithmetica (2024), but that is a different paper. As far as I can tell,
Theorem B has not been through peer review.

Other facts quoted from memory have correct statements:

* Cobham (1969);
* Büchi–Bruyère: $b$-recognisable iff definable in $\langle\mathbb N,+,V_b\rangle$,
  which gives automaticity of $R(S)$, $R^{-1}(S)$ and $D$ because the graph of $R$
  is Presburger definable;
* msd/lsd equivalence, insensitivity to high zeros, and $b$ versus $b^j$;
* the kernel criterion.

## Tests against known cycles and known separators

* **Known cycles.** The four cycles are $G$-cycles. All 16 unions, and their
  complements, are $G$-invariant on $[0,2\cdot10^4)$. The periodic points below
  $2\cdot10^4$ with period at most 400 are exactly these 20 numbers (R7).
* **Neighbour maps.** No lemma forbids a known separator.
  * swT9_15: I recomputed the separator from the rule in `swT9_15_s8.md`. It is
    closed on $n<2\cdot10^5$, its entry set has density exactly $5/36$, and the
    map is not a 3:2 map.
  * shiftT $J$: it fails Definition 1 ($c_0=2\ge2^1$), and 2 has no preimage.
  * perm12: its slopes are not $2^a/3$.

  Theorem D needs (W), which fails for these maps, so it says nothing about them.
* **Lemmas 7 and 8 against these maps.** Lemmas 7 and 8 do apply to swT9_15 and
  to $J$, because Lemma 7 uses only the asymptotic branch ratios $2/3$ and $4/3$.
  They predict that every infinite automatic forward-closed set for those maps
  has positive upper density. The known separators have densities $21/36$ and 1,
  so there is no conflict. The folder should add this remark to "Why this does
  not prove too much". As written, §8 suggests that every neighbour escapes every
  lemma, which is not quite the situation.
* **No separator is claimed for $T$ itself.** There was nothing to attack with an
  inclusion check. Direct iteration of the orbit of 8 (60,000 steps, 4,812 bits)
  fills 200 of 200 bins of $\log_b n \bmod 1$ for $b=2,3,6$. That agrees with
  Lemma 7.

## Search pipeline

My numpy enumerator is an independent re-encoding. Its classifier asks whether
the set differs from a constant by a finite union of known cycles. It reproduced
the author's survivor counts for base 2 with 3 states exactly (2,796 msd and
3,664 lsd). It found no nontrivial survivor for $G$ in bases 2 (up to 3 states),
3 and 4 (2 states), or 5 (2 states, a base the theorem does not cover).

Positive controls, all found by the pipeline:

* $5\mathbb N_0$ and its complement for SW in base 5;
* $\{1,5,9,11\} \bmod 12$ for perm12 in base 12, using last-digit automata;
* the odd numbers for $n\mapsto n+2$ (msd with 2 states, lsd with 3 states).

One point of care for anyone re-encoding: in canonical lsd order, a test on the
last digit needs 3 states, not 2.

## Verdicts

| claim | verdict | notes |
|---|---|---|
| Def. 1, Lemma 0, Lemma 1 | CONFIRMED | Lemma 1 disjointness: $R^i d=R^j d'$ gives $d=R^{j-i}d'\in S$, a contradiction. R1 finds exactly 12 3:2 maps, all bijective. |
| Lemma 2, (W) | CONFIRMED | Re-derived. R2 checks it by direct iteration (not the induction) for all 12 maps, $k\le7$. |
| Lemma 2′ | CONFIRMED | Bound $\rho<3^{i+1}$: $3(v-c)/2+s\le3^{i+1}-1$. R3 brute-forces the coarsest affine classes. |
| Lemmas 3a, 3b, 3c | CONFIRMED | 3c: the loop $v^{N-1}u$ acts as translation by $[u]-[v]$; the stationary law $\pi/M$ on the lift is correct, so $\Gamma$ is closed with mass at least $\pi(t)/M$ at each $(t,r)$. |
| Theorem D (every base) | CONFIRMED | CRT count $w^{k-k_0}$ and the scaling $\delta\mapsto\delta/a$ are correct, and the bound is uniform in $K$. |
| Facts (a), (b) | CONFIRMED | R6 checks the bounds for all 12 maps. |
| Lemma 4, Lemma 4′, Step 2 | CONFIRMED | No uniformity in $a$ is needed, since the kernel classes are counted one at a time. R4 checks the affine form with slope $b^a2^t$, $t<x+2y$, for $b\in\{3,6,12,18,24\}$, $J\le8$. |
| Konieczny quotation | CONFIRMED_WITH_FIX | Verbatim. **Fix:** state that the source is an arXiv preprint (v1 only, no journal version located), and label the Main Theorem "PROVED modulo an unrefereed preprint". |
| Lemma 6 | CONFIRMED | R5 brute-forces all subsets of $\mathbb Z/m$, $m\le14$, for all 12 maps: invariant least periods are coprime to 6; $G$ and $B$ give only constants; SW gives exactly $\{\emptyset,5\mathbb Z,\text{complement},\mathbb N_0\}$. |
| Lemma 7 | CONFIRMED | Algebra $y\log_b(2^a/3)\equiv(x+ay)u$; $u$ is irrational when $3\mid b$; the Weyl/portmanteau step and $\lambda(\Phi E)\le y\lambda(E)$ are correct. |
| Lemma 8 | CONFIRMED | Density point argument; the step "$0.v'$ in the open interval forces $v'$ to begin with $v$" is correct, and the $b^L$ strings $wvz_v$ are distinct. |
| Main Theorem | CONFIRMED_WITH_FIX | Proof complete given Theorem B. Same labelling fix as the Konieczny row. |
| Corollary 1 | CONFIRMED_WITH_FIX | Correct. **Fix:** say plainly that $B=\tau^{-1}G\tau$, so "open seed 7 of perm_b" is the same problem as seed 8 for $G$, not an additional result. |
| Corollary 2 (SW) | CONFIRMED | The PROVED / EVIDENCE split is honest. |
| Proposition F | CONFIRMED | Re-derived both cases. The exception sets and the bounds $(3/2)^k$, $(4/3)^J$ are correct. Classical Cobham is stated correctly. |
| Small-automaton census | CONFIRMED (EVIDENCE) | Four full rows reproduced exactly, an independent re-encoding agrees, and the positive controls are found. |
| §8 neighbour table | CONFIRMED_WITH_FIX | **Fix:** the swT2_8 separator ("732 classes mod 2304") and the whole race_s21 row are not checked by `check_neighbours.py`, although the README says "PROVED (finite facts) check_neighbours.py". Check them, or mark them as cited. The docstring of part E says "Lemma 3" where it means Lemma 1. Add the remark that Lemmas 7 and 8 do apply to swT9_15 and $J$, and are consistent with them. |
| Open items (§7) | CONFIRMED | The stall analysis for bases with a prime $p\ge5$ is accurate. Nothing about the orbit of 8 is overclaimed. |

## Required fixes

1. Mark Konieczny's Theorem B as an unrefereed arXiv preprint in the README
   headline, in the results table and in §3.
2. Corollary 1: note that the perm_b result is a conjugate of the $G$ result.
3. §8 and README: verify the swT2_8 and race_s21 entries in a script, or mark
   them as cited. Correct "Lemma 3" to "Lemma 1" in `check_neighbours.py`. Add
   the remark on Lemmas 7 and 8 for the non-3:2 neighbours.

None of these affects the mathematics.
