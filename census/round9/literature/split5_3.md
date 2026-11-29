# Literature and novelty check: the split map 5n+3 / n+3 (split5_3)

Map: $T(n)=n/2$ for even $n$; $T(n)=5n+3$ for $n\equiv1\pmod4$; $T(n)=n+3$ for $n\equiv3\pmod4$.

Sources in the repository that were read for this check:
`census/round2/rewriting/split5_3_s27.md` (the whole table of contents, lines 1-700 in full and the
later sections in part), `census/round3/deep/split5_3_deep.md` (summary table and sections 1-2),
`output/pdf/split5_3_results.pdf` (sections 1-2, 4-7, 9-11), and the list of referee reports in
`census/round5/split5_3_target/`.

**Verdict: PARTLY_KNOWN.** The methods are classical, and each one has a 3x+1 prototype. Every
statement about this particular map that was checked has no prior statement in the searches listed
in section 5. One group of results, the cutoffs for rigid or near-critical schedules proved with
Evertse's quantitative p-adic subspace inequality, uses a technique I found nowhere in the Collatz
literature. The searches support only "no prior statement found"; they do not establish novelty.

## 1. What is claimed (short inventory)

| # | Claim in the repo | External input |
|---|---|---|
| R1 | Descent-tree exceptional set; the 2-adic point -3 never closes; Cantor set of non-closing points | none |
| R2 | $\#\{n\le X: T^k(n)\ge n\ \forall k\}=O(X^{\log_2(3/2)})$, refined to $O(X^H/(\log X)^{3/2})$ with $H=H_2(1-2/\log_2 5)=0.58068\ldots$; exact asymptotic $A_m=\Theta(2^{Hm}/m^{3/2})$ for prefix survivors; the 2-adic survivor set has Hausdorff dimension exactly $H$ | Sparre Andersen identity |
| R3 | Every start $<2^{66}$ reaches one of five cycles (minima 1, 3, 5, 61, 125) | computation |
| R4 | Occupation lemma: a nonperiodic orbit has $O((3/2)^j)$ visits below $2^j$; hence $1\le x_t/(x_0P_t)<1.000073$ and the dichotomy $P_t\to0$ / $P_t\to\infty$ | none |
| R5 | Exact prefix criterion: GLOBAL holds iff every $y\ge4$ has finite weighted coefficient stopping time; first multiplier crossing = first actual descent for $y\ge2^{64}$ through $3\cdot10^9$ runs | rational approximation to $\log_2 5$ |
| R6 | Any further cycle has $>6.18\cdot10^{10}$ steps and $\ge201$ expanding runs | Matveev; continued fractions |
| R7 | Run map $G$; for fixed $S,d$ only finitely many $y$ with $y$ and $G^d(y)$ both $S$-smooth; exact list of the 25 5-smooth adjacent pairs | Evertse-Schlickewei-Schmidt; von Kanel-Matschke Table 1 |
| R8 | Bounded-depth two-sided merger obstruction; ancestors for $4^K-3$ families | none |
| R9 | Count law $N_m(b)=2^mP(b)(1+o(1))$ for almost all octaves up to $b\le m+(c_*-\eta)\log_2 m$, with $c_*=0.4599\ldots$ | Erdős-Turán (Montgomery-Vaughan F.4) |
| R10 | Survivors cannot have half their bits in boundedly many short-period intervals | Evertse 1984 Thm 2 (14); Matveev |
| R11 | Chain of multiplier minima on an escaping orbit (links with $a=\lfloor e/\alpha\rfloor+1$ expansions, sharp strip $[L_e,U_e]$); logarithmic cutoffs $\ell\le(1+o(1))\log_2 y$ for single-departure / bounded-phase schedules; free-label separation $\log_2|y-z|\ge TL-o(e)$; $e=O(y^{1-\sigma})$ | Evertse 1984 Thm 2 (14); Matveev |
| R12 | Sharp-interval Fourier obstruction (absolute Fourier sums blow up) | Sanders, quantitative idempotent theorem |
| R13 | Automaticity / arithmetic progressions of merging classes | Cobham |

Open (stated as open in the repo): GLOBAL eventual periodicity; finiteness of cycles; the target
$N_m(\lceil12m/5\rceil)\le2$ for infinitely many $m$.

## 2. Closest prior work

Verification codes: **READ_SOURCE** (I read the relevant part of the paper itself), **READ_ABSTRACT**
(abstract or publisher record only), **FROM_SEARCH_SNIPPET** (search-engine summary or a secondary
annotation only).

### 2.1 Lagarias, *The 3x+1 problem and its generalizations*, Amer. Math. Monthly 92 (1985) 3-23. READ_SOURCE (journal pp. 8-9, 12-13, 16-18 rendered from the JSTOR scan at the URL the repo already cites)
URL: https://web.williams.edu/Mathematics/sjmiller/public_html/355Sp24/addcomments/Lagarias_3x%2B1AndItsGeneralizations.pdf
- Theorem B (parity vectors of length $k$ correspond bijectively to residues mod $2^k$). Theorem C
  (Terras): coefficient stopping time and admissible vectors. **Theorem D:** the density of
  integers with stopping time $>k$ is at most $2^{-\eta k}$, with $\eta=1-H(\theta)\approx0.05004$ and
  $\theta=1/\log_2 3$. **Theorem F:** $|\pi^*(x)-x|\le c_1x^{1-\eta}$, so at most $O(x^{0.95})$ integers up
  to $x$ have infinite stopping time. On p. 16 Lagarias applies Theorem F to the set $U_D$ of
  non-descending elements of a divergent trajectory: they "cannot go to infinity too slowly".
  Theorem L concerns the map $Q_\infty$, the inverse parity series.
- Overlap: R2 is the split-map analogue of Theorems D and F. The entropy exponent has the same
  form: $H_2(1/\log_2 3)$ for 3x+1 and $H_2(1-2/\log_2 5)$ here. R4 is analogous to the use of
  Theorem F on p. 16. R5 builds on Terras's coefficient stopping time. In "The ordinary-integer
  obstruction" the repo cites Bernstein-Lagarias for the 2-adic inverse series; the series is
  Lagarias's $Q_\infty$ (Theorem L).
- New relative to this source: the exact asymptotic $\Theta(2^{Hm}/m^{3/2})$ (via Sparre Andersen)
  and the exact dimension of the 2-adic set. The occupation lemma counts all visits below $X$ on
  one orbit, not only the non-descending elements. Its proof needs the weighted second moment of
  the slope to be $3/4<1$. For the 3x+1 map the same second moment is $\tfrac12(\tfrac14+\tfrac94)=\tfrac54>1$,
  so the argument has no direct 3x+1 counterpart. This is why the dichotomy
  $P_t\to\infty$ on divergent orbits is provable here and open for 3x+1.

### 2.2 Terras, *A stopping time problem on the positive integers*, Acta Arith. 30 (1976) 241-252. FROM_SEARCH_SNIPPET (content checked only through Lagarias 1985, Theorem C)
The parity-vector/residue bijection and the coefficient stopping time. The repo uses the split-map
version throughout (R2, R5, R9) and cites Terras correctly.

### 2.3 Rozier and Terracol, *Paradoxical behavior in Collatz sequences*, Discrete Math. 349 (2026) 115167, arXiv:2502.00948. READ_SOURCE (v5: abstract, Thm 1.3, Thm 3.2, Cor 3.3, Thm 4.2, Cor 4.3-4.4, Sect. 6)
URL: https://arxiv.org/abs/2502.00948
- They define "paradoxical" sequences, where the coefficient is below one but the value is at least
  the start. Theorem 3.2: if $n\ge2$ has infinite stopping time, infinitely many paradoxical
  sequences start at integers $2^kn$. Corollary 3.3: finitely many paradoxical sequences would imply
  the Collatz conjecture. Theorem 4.2 and Corollary 4.3 give an Eliahou-type constraint on the ones-ratio
  from the harmonic mean of the odd terms. Theorem 1.3 is computational: exactly 593 paradoxical
  sequences start at $\le4614$, and no others start below $2.8\cdot10^{19}$. Section 6 gives a heuristic
  finiteness argument using Rhin's bound.
- Overlap: R5 is the split-map analogue. "The first crossing of the multiplier equals the first descent
  for $y\ge2^{64}$ through $3\cdot10^9$ runs" says that no paradoxical segment of that length exists
  above $2^{64}$, proved with the same Eliahou/continued-fraction mechanism. The repo's exact
  prefix criterion (GLOBAL iff every $y$ has finite coefficient stopping time) also matches their
  Section 3 in spirit. The repo cites this paper in `round5/microrange/actual_counts.md` but not in
  the split5_3 files.
- New: for split5_3 both directions of the criterion are proved, because R4 is available. For 3x+1
  the corresponding implication is open.

### 2.4 Eliahou, *The 3x+1 problem: new lower bounds on nontrivial cycle lengths*, Discrete Math. 118 (1993) 45-56. FROM_SEARCH_SNIPPET (cited in Lagarias 2010 overview, arXiv:2111.02635, READ_SOURCE for the citation)
This is the continued-fraction method for cycle lengths: an upper bound on $L\log2-K\log3$ from a
lower bound on the cycle minimum, followed by best rational approximations. The repo's length
bound in R6 is a direct application to $\log_2 5$. The method is known, and the numbers are new for
this map.

### 2.5 Simons and de Weger, *Theoretical and computational bounds for m-cycles of the 3n+1 problem*, Acta Arith. 117 (2005) 51-70; Hercher, *There are no Collatz m-cycles with m ≤ 91*, J. Integer Seq. 26 (2023) Art. 23.3.5 (with corrigendum). READ_ABSTRACT / FROM_SEARCH_SNIPPET
URLs: https://doi.org/10.4064/aa117-1-3 ; https://cs.uwaterloo.ca/journals/JIS/VOL26/Hercher/hercher5.html
These papers exclude cycles with few local minima (m-cycles) by combining linear forms in
logarithms with a run-length recursion. The run-count bound in R6 ($\ge201$ expanding runs) is the
same method. The search summaries give Simons-de Weger's bound inconsistently (68, 75 and 76). The
Simons 2008 introduction, which I read, says $m\le75$.

### 2.6 Simons, *On the (non-)existence of m-cycles for generalized Syracuse sequences*, Acta Arith. 131 (2008) 217-254. READ_SOURCE (Sects. 1, 4, 6.4-6.5; free PDF from IMPAN)
URL: https://doi.org/10.4064/aa131-3-2
- Section 4 extends the m-cycle method to $px+q$ maps, including the uniform "5x+3" map (all odd
  $x\mapsto(5x+3)/2$). Its Lemmas 14 and 16 and table (43) list cycles for $5x+q$. Section 6 treats
  maps with conditions modulo $d$ and leaves Matthews's four-branch mod-4 example open. Remark
  6.5.2 cites Farkas's mod-4 variant: $x/2$ for $x\equiv0,2$; $(x+1)/2$ for $x\equiv1$; $(3x+1)/2$ for
  $x\equiv3\pmod4$.
- Overlap: this is the closest published framework for cycle bounds on maps of the split5_3 type,
  where branches are selected by $x\bmod4$ and the multipliers differ. It contains no result on
  split5_3 itself. Its "5x+3" map is a different map.

### 2.7 Farkas, *Variants of the 3N+1 problem and multiplicative semigroups*, in: Geometry, Spectral Theory, Groups and Dynamics, Contemp. Math. 387 (2005) 121-127; Simons, *On isomorphism between Farkas sequences and Collatz sequences* (preprint, 2008). FROM_SEARCH_SNIPPET (annotations in Lagarias, *Annotated bibliography II*, arXiv:math/0608208, entries 31 and 99, READ_SOURCE for the annotations only)
- Farkas proves that every trajectory of a mod-12 "split" variant reaches 1. According to the
  annotation, Simons's preprint defines the odd-to-odd families
  $F_1(a,b,c,d)(x)=(ax+b)/2$ for $x\equiv1\pmod4$ and $(cx+d)/2$ for $x\equiv3\pmod4$.
- Overlap: up to removing powers of 2, split5_3 on odd values has the $F_1$ shape with
  $(a,b,c,d)=(5,3,1,3)$. I could not obtain the Simons preprint and could not confirm that it was
  published. I found no result on this parameter choice. The repo's split family (`family.md`,
  `split5_3_deep.md`) should cite Farkas and Simons as the origin of the split-map shape.

### 2.8 Matthews, *Generalized 3x+1 mappings: Markov chains and ergodic theory*, in: The Ultimate Challenge (AMS 2010) 79-103. READ_SOURCE (Sects. 2-3 and 6 from http://www.numbertheory.org/pdfs/survey.pdf)
Theorem 2.1 is the forward iteration formula. Theorem 2.2 describes the cylinders of maps of
relatively prime type. Conjecture 3.1 (Matthews-Watts) predicts convergence or divergence from
$\prod m_i$ versus $d^d$, for relatively prime type only. Theorem 6.4 (Moller) gives the d-adic
expansion.
Note: as a modulus-4 generalized Collatz map, split5_3 has multipliers $(2,20,2,4)$ over $4$
($x/2=2x/4$, $5x+3=(20x+12)/4$, $x+3=(4x+12)/4$). It is therefore **not** of relatively prime type,
and Conjecture 3.1 does not apply. Applied naively it would predict divergence, since
$2\cdot20\cdot2\cdot4=320>4^4$. This misleads, because the residues are not uniformly occupied.
The repo's Haar-drift analysis is the correct heuristic. Moller (1978) and Heppner (1978) were not
read; see section 5.

### 2.9 Kontorovich and Lagarias, *Stochastic models for the 3x+1 and 5x+1 problems*, arXiv:0910.1944. READ_ABSTRACT
These are stochastic models in which 5x+1 diverges almost surely. They do not cover maps whose
multipliers depend on the branch. There is no overlap beyond heuristics.

### 2.10 Tao, *Almost all orbits of the Collatz map attain almost bounded values*, Forum Math. Pi 10 (2022) e12, arXiv:1909.03562. FROM_SEARCH_SNIPPET (from memory and search results; not re-read)
Tao proves Fourier decay of Syracuse random variables, which are 3-adic distributions of parity-word
offsets. R9 (the count law past the binary length) also uses Fourier analysis of offset
distributions in $\mathbb Z/2^k$ and $\mathbb Z/5^a$, averaged over multiplier exponents. Both treat
the offsets $C_w$ as random variables, but the statements differ (logarithmic density of almost
bounded orbits there; counts in a single octave here). I found no prior statement of an
"interval count beyond the binary length" for any Collatz-type map. The repo's own 3x+d
version is in `round5/microrange` and has not been checked in this report.

### 2.11 Verger-Gaugry, *Divergent trajectories in the 3x+1 problem and a S-units equation*, arXiv:2611.14569 (Nov 2026; listed journal ref. Unif. Distrib. Theory 21(1) (2026) 1-9). READ_ABSTRACT
This paper assumes a divergent 3x+1 trajectory and applies a finiteness theorem of Bennett-Billerey
on $S$-units ($x+y=w2^n$) to "wave-minima". It is the only other application of S-unit
finiteness to hypothetical divergent trajectories that I found. Overlap with R7 is conceptual:
both use S-unit finiteness along an orbit. The equations and conclusions differ. It appeared
after most of R7 was written, and the repo should cite it as related work.

### 2.12 Chang, *Exploring Collatz dynamics with human-LLM collaboration*, arXiv:2603.11066 (v6, Apr 2026). READ_ABSTRACT
This is not peer reviewed. It lists "S-unit equations" among 29 paradigms. A search summary says it
reports the subspace theorem "blocked" for its parity-structure equations. It gives a heuristic
Hausdorff dimension of about 0.68 for a 3x+1 candidate-divergent set. It contains no theorem
comparable to R10 or R11.

### 2.13 Brox, *Collatz cycles with few descents*, Acta Arith. 92 (2000) 181-188. FROM_SEARCH_SNIPPET
Brox proves that only finitely many 3x+1 cycles have fewer than $2\log|C|$ descents, using Baker-type bounds. This is
related to R6 and R11, where cycle and segment structure is bounded via linear forms in logarithms,
but Brox uses two-logarithm forms and not the subspace theorem.

### 2.14 Other items found, with no material overlap
- Vasilyev, *Up or down by half: a family of Collatz-type maps*, arXiv:2611.10311 (READ_ABSTRACT):
  maps $T_S$ with direction chosen by 2-adic valuation, random-walk drifts, and verification to $2^{34}$.
  It is a different family.
- Rozier, *Parity sequences of the 3x+1 map on the 2-adic integers and Euclidean embedding*,
  arXiv:1805.00133 (FROM_SEARCH_SNIPPET): Hausdorff dimension 1 for a different 2-adic set.
- Kontorovich and Sinai, (d,g,h)-maps, Bull. Braz. Math. Soc. 33 (2002) (annotation READ_SOURCE in the
  bibliography): their maps use one multiplier $g$ on all classes, so split5_3 is not covered.
- Monks et al., sufficiency of arithmetic progressions, arXiv:1204.3904: already cited by the repo for R13.
- OEIS: searches for the cycles 61,308,154,77,388,194,97 / 125,628,314,157 / 5,28,14,7,10,5 and the
  trajectory 27,30,15,18,9,48 returned **no results** (checked 29 Nov 2026).

## 3. Boundary between known and new

**Known (methods, or the 3x+1 analogue):**
- The descent-tree / coefficient-stopping-time framework and the residue bijection (Terras; Lagarias Thm B, C).
- Exponential decay of the density of non-descending starts, with an entropy exponent, and the
  power-saving count of starts with infinite stopping time (Lagarias 1985 Thm D, F; Terras/Everett).
- The continued-fraction cycle-length method (Eliahou), the m-cycle / run-count method with linear forms in
  logarithms (Steiner, Simons-de Weger, Simons 2008, Hercher), the inverse 2-adic parity series (Lagarias $Q_\infty$;
  Bernstein-Lagarias), and paradoxical-sequence finiteness as a reduction (Rozier-Terracol).
- The split-map shape itself (Farkas 2005; Simons's $F_1(a,b,c,d)$ family, unverified preprint).
- The general tools: Sparre Andersen, Evertse's inequality, the ESS unit-equation theorem, Erdős-Turán,
  Sanders, and Cobham.

**No prior statement found (map-specific or technique-specific):**
- Every quantitative statement about split5_3: the five cycles and the $2^{66}$ verification; the
  cycle bounds ($>6.18\cdot10^{10}$ steps, $\ge201$ runs); the exponents 0.58496 and $H=0.580684$ with the
  exact $\Theta(2^{Hm}/m^{3/2})$ law and the exact 2-adic dimension; the 25 adjacent 5-smooth pairs.
- A proved occupation lemma and multiplier dichotomy for a Collatz-type map in the regime where the
  same statement is open for 3x+1 (made possible by the second moment $3/4<1$), and the
  resulting two-way prefix criterion.
- The use of **Evertse's 1984 Theorem 2 (quantitative p-adic subspace inequality)** to give lengths of
  rigid or near-critical parity schedules logarithmic in the starting value (R10, R11). I found no
  application of Evertse's inequality, or of the subspace theorem, to non-periodic Collatz-type
  trajectories. The closest items (2.11, 2.12) use S-unit finiteness only, or report the subspace theorem as blocked.
- R9, the octave count beyond the binary length with the constant $c_*=H/2+H_2/\log_2 5$, and the
  sharp-interval Fourier obstruction R12 via Sanders.

## 4. External theorems the results depend on

| Input | Exact reference | Status | How checked |
|---|---|---|---|
| Evertse, Theorem 2, eq. (14) | J.-H. Evertse, *On sums of S-units and linear recurrences*, Compositio Math. 53 (1984) 225-244, p. 228. https://www.numdam.org/item/CM_1984__53_2_225_0.pdf | Published | READ_SOURCE (p. 227-228 rendered). For $K=\mathbb Q$, $S=\{\infty,2,5\}$, $T=\{2\}$, integer $x_i$ with no vanishing nonempty subsum: $(\prod_k\prod_{v\in S}\|x_k\|_v)\prod_{v\in T}\|\sum x_k\|_v\ge C\prod_{v\in T}\max_k\|x_k\|_v\cdot\|x\|^{-\epsilon}$, where $C=C(\epsilon,S,K,n)$. The repo's restatement ($r(x)=|x||x|_2|x|_5$, $\max|x_i|_2$, $(\max|x_i|)^{-\epsilon}$) **matches**. The constant is **ineffective** (it comes from Schlickewei's p-adic subspace theorem), and the repo never says so. |
| Evertse-Schlickewei-Schmidt | *Linear equations in variables which lie in a multiplicative group*, Ann. of Math. 155 (2002) 807-836 | Published | Statement not re-read. Finiteness of nondegenerate solutions in a finite-rank group is standard. Older finiteness (Evertse 1984, van der Poorten-Schlickewei 1982) already suffices for R7. The bound on the number of solutions is effective, but their sizes are not, so R7 is ineffective except in the explicit $S=\{2,3,5\}$, $d=1$ case. |
| Matveev | E. M. Matveev, Izv. Math. 64 (2000) 1217-1269, doi:10.1070/IM2000v064n06ABEH000314 | Published (Crossref confirmed) | The constant $1.4\cdot30^{n+3}n^{4.5}D^2(1+\log D)(1+\log B)A_1\cdots A_n$ matches the standard real-case corollary (from memory; source not re-read). The repo's second "explicit real-field formulation" link, doi:10.1007/s00025-024-02156-w, is **Gómez, Gómez and Luca, "A Diophantine equation with powers of three consecutive k-Fibonacci numbers"**, Results Math. (2024) (Crossref). It can at most restate Matveev; paywalled, not read. |
| Sparre Andersen | *On the fluctuations of sums of random variables II*, Math. Scand. 2 (1954) 195-223, doi:10.7146/math.scand.a-10407 | Published | Not re-read. The combinatorial identity is standard. |
| von Kanel-Matschke | *Solving S-unit, Mordell, Thue, Thue-Mahler and generalized Ramanujan-Nagell equations via Shimura-Taniyama conjecture*, Mem. Amer. Math. Soc. 286 (2023) no. 1419; arXiv:1605.06079 | Published (search snippet) | Table 1 was not re-read. The 5-smooth case is also classical (Stormer; de Weger 1987) and the repo's checker recomputes it. |
| Sanders | *Bounds in Cohen's idempotent theorem*, J. Fourier Anal. Appl. 26 (2020) no. 2, paper 25, doi:10.1007/s00041-020-09732-y; arXiv:1610.07092 | Published | READ_ABSTRACT. It gives an integer-valued $f$ on a finite abelian $G$ with $\|f\|_{A(G)}\le M$ as $\sum_{i\le L}\pm1_{W_i}$ over cosets, with $L<\exp(M^{4+o(1)})$ independent of $G$. This matches the repo's use. |
| Erdős-Turán | Montgomery-Vaughan notes, Theorem F.4 (link in repo) | Textbook | Not checked. |
| Cobham | Cobham 1969 | Classical | Not checked. |
| Lagarias 1985 Theorem F | as in 2.1 | Published | READ_SOURCE. The repo's description ("growth of divergent trajectories") agrees with Lagarias's own reading on p. 16. Strictly, the theorem is a count of integers with infinite stopping time. |

## 5. Searches run

Web searches (mathematical terms only):
1. generalized Collatz map "5n+3" "n+3" mod 4
2. S-unit equation Collatz trajectories subspace theorem stopping time
3. Hausdorff dimension 2-adic set non-descending Collatz type map large deviations
4. Belaga Mignotte cycles generalized Collatz 3x+d linear forms in logarithms
5. Matthews generalized 3x+1 mappings survey relatively prime Markov chain divergent trajectories conjecture
6. "5x+1" problem 2-adic stopping time density Kontorovich Lagarias stochastic models divergent
7. Hausdorff dimension set of 2-adic integers infinite stopping time 3x+1 binary entropy
8. number of integers up to x whose Collatz trajectory never drops below starting value bound x^c entropy
9. Evertse "sums of S-units" Collatz OR "3x+1" parity vector application
10. Collatz trajectory parity sequence "subspace theorem" OR "S-unit" finiteness smooth numbers consecutive iterates
11. Hercher no Collatz m-cycles 91; Simons de Weger m-cycles; Simons 2008 generalized Syracuse sequences
12. Farkas variants of the 3N+1 conjecture and multiplicative semigroups; Simons Farkas sequences isomorphism
13. "Hausdorff dimension" 2-adic "never" stopping time Collatz entropy (extended mode)
14. Collatz stopping time distribution short intervals beyond 2^k equidistribution Fourier
15. Collatz-type map (x+1)/2 if x≡1 mod 4, (3x+1)/2 if x≡3 mod 4, multiplier 5
16. Brox Collatz cycles with few descents; von Kanel-Matschke S-unit Memoirs
Also: OEIS searches (section 2.14), and full-text greps of Lagarias's annotated bibliography II
(arXiv:math/0608208), the Lagarias 2010 overview (arXiv:2111.02635), Matthews's survey, Simons 2008, and
Rozier-Terracol v5.

**Leads not accessed or not verified:** Moller 1978 (Acta Arith. 34) and Heppner 1978 (Acta Arith. 34),
except through Matthews's Theorem 6.4. Rawsthorne 1985. Monks-Yazinski 2004 (title only; it is about
autoconjugacy, not dimension). Lagarias-Weiss 1992 (not read). The Simons preprint on Farkas
sequences (not found online). Eliahou 1993 (via citation only). Simons-de Weger 2005 (abstract
only). The leads in the task that I could not confirm: I found no "Brox" use of S-unit theorems,
no "Monks-Yazinski" Hausdorff-dimension result, and no "Rozier" paper on 2-adic dimension of
non-descending sets for Collatz-type maps (Rozier 1805.00133 is about a different set).
The annotated bibliographies cover the literature only through 2009. Later coverage depends on
arXiv and web searches, which may have missed journal-only papers.

## 6. Corrections the repo should make

1. **Prototype citations missing in the split5_3 files.** Cite Lagarias 1985 Theorems D and F (and
   Terras/Everett) next to the $O(X^{\log_2(3/2)})$ and $O(X^H)$ counts and the dimension theorem. The
   counts are analogues of $1-F(k)\le2^{-\eta k}$, $\eta=1-H(1/\log_2 3)$, and of
   $\#\{n\le x:\sigma(n)=\infty\}=O(x^{1-\eta})$. `split5_3_deep.md` says "Literature novelty not
   checked". Update it to cite these and to say that the 3x+1 value $H_2(\log2/\log3)=0.9500$ is
   Lagarias's $1-\eta$.
2. **Cite Rozier-Terracol (Discrete Math. 349 (2026) 115167)** in "When the first drop in the multiplier
   gives actual descent" and in "An exact prefix criterion". Their paradoxical sequences, Theorem 3.2
   and Corollary 3.3 are the 3x+1 analogues.
3. **Cite the cycle-method lineage** at "Restrictions on every further positive cycle": Eliahou (1993)
   for continued-fraction cycle lengths; Steiner (1977), Simons-de Weger (2005), Simons (2008) and
   Hercher (2023) for run-count (m-cycle) bounds. Simons 2008 already treats maps with mod-$d$ branch
   conditions.
4. **Cite the origin of the split-map shape**: Farkas (2005) and Simons's $F_1(a,b,c,d)$ family (as
   annotated in Lagarias's bibliography II, entry 99). Add this to `family.md` and `split5_3_deep.md`.
5. **Replace the secondary Matveev link.** doi:10.1007/s00025-024-02156-w is a k-Fibonacci
   Diophantine paper, not a reference statement of Matveev's theorem. Use Bugeaud-Mignotte-Siksek,
   Ann. of Math. 163 (2006), Theorem 9.4, as the repo already does in
   `round5/microrange/actual_counts.md`.
6. **State ineffectivity.** Every conclusion that uses Evertse's Theorem 2 (R10, R11: "for all
   sufficiently large $y$", "$\ell<(1+\eta)\log_2 y$", separation bounds) holds with an
   **ineffective** threshold, because the constant in (14) comes from the p-adic subspace theorem.
   The smooth-pair finiteness R7 is ineffective in the size of the solutions, except in the explicit
   $\{2,3,5\}$, $d=1$ case. Say this in the .md and in Section 9 of the PDF.
7. **Bernstein-Lagarias citation.** The inverse parity series ("the ordinary-integer obstruction") is
   Lagarias's $Q_\infty$ (1985, Theorem L). Bernstein-Lagarias (1996) is about the conjugacy map. Cite both.
8. **Add related work for R7**: Verger-Gaugry (arXiv:2611.14569) also applies S-unit finiteness
   (Bennett-Billerey) to a hypothetical divergent trajectory.
9. Optional remark: as a modulus-4 generalized Collatz map, split5_3 is not of relatively prime type,
   so the Matthews-Watts Conjecture 3.1 does not apply. Its naive product test ($320>256$) would
   predict divergence.

No result the repo calls open was found solved in the literature. No result the repo claims as its
own was found already stated for this map.

## 7. Worth a paper?

Plausibly yes, as a paper on one explicit Collatz-type map (for example in Acta Arith., J. Integer
Seq., or Experimental Math.). The case for it:
(a) several statements that are open for 3x+1 are proved here: the occupation lemma, the multiplier
dichotomy and the two-way prefix criterion;
(b) the sharp $\Theta(2^{Hm}/m^{3/2})$ survivor law and the exact 2-adic dimension;
(c) the cycle bounds;
(d) the Evertse-based logarithmic cutoffs for rigid schedules, a technique I found nowhere else.
The case against it: global eventual periodicity stays open, the cycle bounds are a routine use of
known machinery, and the strongest new technique gives only ineffective results.
