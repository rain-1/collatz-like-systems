# Literature and novelty check: divergent A3 orbit over F_3 with negative mean drift (29 Nov 2026)

Scope: the theorem in `census/round6/a3_divergence/README.md` (refereed in `REFEREE.md`), written
up in `output/tex/a3_divergent_orbit.tex`, together with the related Q4b statement
(`output/tex/stopping_time_applications.tex`, Section "An explicit divergent orbit in negative
mean drift") and item U of `census/round5/funcfield/README.md`.

## 1. What is claimed

* Map A3 on F_3[t]: f -> f/t if f(0)=0; f -> (1+t^2)(f-1)/t if f(0)=1; f -> (f-2)/t + 1 if f(0)=2.
  Degree changes at large degree: -1, +1, -1, so the mean drift under uniformly distributed
  constant terms is -1/3 per step. In Matthews-Leigh language (d = t, multipliers
  m_0 = 1, m_1 = 1+t^2, m_2 = 1), the multipliers satisfy |m_0 m_1 m_2| = 3^2 < |d|^{|d|} = 3^3,
  the "contracting" regime.
* Theorem: the orbit of f = 1+t+t^2+2t^4+2t^5+2t^7 has deg T^n(f) -> infinity; precisely
  deg T^{6n}(f) = 6 D_n + 7 with D_n nondecreasing, D_n >= sqrt(2n/3) - 2.
* Proof: entirely self-contained and elementary. A six-step renormalisation
  T^6(f_K) = f_{Theta(K)} on the family f_K = c + K(t^6) q (uses (1+t^2)^3 = 1+t^6 in
  characteristic 3); Theta never lowers deg K; between raising steps Theta acts by
  N(K) = ((1+s)K - k_0)/s, whose iterates are truncations of (1+1/s)^n K, and
  (1+s)^{3^m} = 1+s^{3^m} forces the raising branch to recur within 3^m - 1 steps.
  Remark: on the invariant family every T^6-orbit is either purely periodic or divergent.
* Q4b (over F_4, drift -1/4): divergence proved by transferring a binary orbit (census D1,
  multiplier 1+t^3 over F_2) into the invariant subring F_2[t].
* External theorems used: **none**. Only Frobenius ((a+b)^p = a^p + b^p), the binomial
  coefficient C(n, n-1) = n, and finite exact computations (checked by two independent scripts).
  There is no preprint or published result whose status matters for correctness.

An important qualification that the literature makes relevant: the "negative drift" is the
drift under the uniform (Haar) law of constant terms. Along the divergent orbit itself the
constant terms are not uniform: the block words are 111111 (degree +6), 121212 and 102101
(degree 0), so the orbit's own empirical drift is positive (about +1/3 degree per step:
D_n ~ n/3 means deg T^{6n} f ~ 2n). The theorem shows that the Haar-average heuristic does not
exclude divergent orbits; it does not exhibit an orbit that diverges while its own branch
frequencies are uniform. (The README and tex already say "under uniform constant terms"; the
point should be kept explicit.)

## 2. Searches run

All via a web search engine, mathematical terms only:

1. `polynomial analogue 3x+1 problem F_3[x] divergent trajectory`
2. `Matthews Leigh generalization Syracuse algorithm F_q[x] divergent trajectories`
3. `stopping time Collatz map F_2[x] arXiv`
4. `Matthews "Generalized 3x+1 mappings: Markov chains and ergodic theory" arXiv polynomial F_q[x]`
5. `"A generalization of the Syracuse algorithm in" GF(q)[x] Journal of Number Theory 1987 abstract`
6. `Collatz polynomial analogue odd characteristic F_p[x] cycles divergence arXiv`
7. `Behajaina Paran Collatz polynomials finite fields` (mathematical authorship lead from the brief)
8. `generalized Collatz map function field divergent orbit despite contracting average degree`
9. `"The Collatz problem in F_p[x] and F_p[[x]]" Finite Fields and their Applications`
10. `Collatz type map polynomials over F_3 divergent trajectory Frobenius renormalization proof`
11. `generalized Syracuse algorithm GF(q)[x] trajectories eventually periodic when product of multipliers less than norm of d`
12. `"3x+1" polynomials finite field "divergent" "negative" drift degree unbounded orbit mean decrease`
13. `OEIS polynomial analogue Collatz GF(3)[x] trajectory`
14. `Collatz conjecture function field analogue false counterexample positive characteristic Frobenius x^p` (extended mode)

Plus metadata queries to the OpenAlex and zbMATH Open APIs (by title / zbMATH number) and full
text downloads listed below.

## 3. Prior work found

| # | Reference | What it proves | Overlap with A3 result | How verified |
|---|---|---|---|---|
| 1 | K. R. Matthews, G. M. Leigh, *A generalization of the Syracuse algorithm in F_q[x]*, J. Number Theory 25 (1987), no. 3, 274-278. DOI [10.1016/0022-314X(87)90032-1](https://doi.org/10.1016/0022-314X(87)90032-1). zbMATH 0616.10010, MR 88f:11116. | Defines T(f) = (m_i f - r_i)/d on F_q[x] (d a polynomial, residues mod d, gcd(m_i, d)=1). zbMATH review (G. Lord): "The authors present two mappings T and corresponding polynomials which have divergent trajectories", where divergence is taken in the sense that the limiting frequency of residue classes mod d does not exist. Both examples are over GF(2) according to Lagarias and Matthews (below). | Same general framework (A3 is of this type with d = t, except that A3's offsets r_1 = 1+t^2, r_2 = 2-t are not the reduced residues the review mentions; the repo calls this a twist). The known examples are over F_2 and not in the contracting regime (see #2, #3). No odd-characteristic or contracting example is reported. | Full text **not accessed** (ScienceDirect returned 403). Read the zbMATH review text via the zbMATH API, the OpenAlex record, Lagarias's annotation (#4) and Matthews' own survey (#2). |
| 2 | K. R. Matthews, *Generalized 3x+1 mappings: Markov chains and ergodic theory*, in J. C. Lagarias (ed.), The Ultimate Challenge: The 3x+1 Problem, AMS 2010, pp. 79-103; revised version 4 July 2012 at http://www.numbertheory.org/PDFS/survey.pdf | Section 9 ("Other rings: finite fields"): Example 9.1 (Matthews-Leigh), over GF(2)[x], T(f)=f/x or ((x^2+1)f+1)/x, with \|m_0 m_1\| = \|d\|^{\|d\|} (the boundary, zero-drift case); the trajectory of 1+x+x^3 is proved divergent with T^{5(2^n-1)}(1+x+x^3) = (1 + x^{3·2^n+1} + x^{3·2^n+2})/(1+x+x^2); infinitely many cycles. Example 9.2 is HMYZ. Introduction: "The conjectural picture is not so clear with GF(q)[x]." | Closest prior statement of a provably divergent polynomial trajectory. It is in characteristic 2 and at zero drift, not negative drift, not over F_3. Matthews' remark anticipates that the integer heuristic (contracting maps have only eventually periodic orbits) may fail over GF(q)[x], but gives no contracting counterexample. | **Read the source** (PDF downloaded, Section 1 and Section 9 read). |
| 3 | L. H. Gallardo, O. Rahavandrainy, *A variant of Collatz's conjecture over binary polynomials*, arXiv:[2510.07530](https://arxiv.org/abs/2510.07530) (2025); Rev. Un. Mat. Argentina (2026), pp. 295-302, DOI [10.33044/revuma.5555](https://doi.org/10.33044/revuma.5555). | Convergence of a variant over F_2[x] with x(x+1) in place of x. Introduction cites Matthews [J. Number Theory 25 (1987)] for divergent trajectories "for many choices of K,D,R", with example T(A) = A/x or ((x+1)^3 A + 1)/x. | Only cites Matthews. The (x+1)^3 example is in characteristic 2 and has positive drift (+1 per two steps). | Read the arXiv HTML introduction and reference list; journal status from OpenAlex only. |
| 4 | J. C. Lagarias, *The 3x+1 problem: an annotated bibliography (1963-1999)*, arXiv:[math/0309224](https://arxiv.org/abs/math/0309224) (v13, 2011), entry 122; and *... II (2000-2009)*, arXiv:[math/0608208](https://arxiv.org/abs/math/0608208), entry 35. | Entry 122: Matthews-Leigh define analogous maps over finite fields, e.g. over GF(2); "It proves that divergent trajectories exist for certain such maps. These divergent trajectories have a regular behavior." II, entry 35: notes that iterations on polynomial rings over a finite field were first introduced by Matthews-Leigh, who exhibited a provably divergent trajectory. | Confirms the GF(2) nature of ML examples; no F_3 or contracting example. | **Read the source** (both PDFs downloaded, relevant entries read). |
| 5 | K. Hicks, G. L. Mullen, J. L. Yucas, R. Zavislak, *A polynomial analogue of the 3N+1 problem?*, Amer. Math. Monthly 115 (2008), no. 7, 615-622, DOI [10.1080/00029890.2008.11920572](https://doi.org/10.1080/00029890.2008.11920572). | Over GF(2)[x], f -> f/x or ((x+1)f+1)/x: every orbit reaches a constant within n^2+2n steps (n = deg f); a monic variant over any field. | Convergence result in the contracting direction; opposite conclusion to A3, different map (multiplier of degree 1, characteristic 2). | Lagarias's annotation (#4 II, entry 35) and Matthews' Example 9.2 read; OpenAlex metadata. Original not read. Title punctuation: Lagarias prints a trailing "?"; OpenAlex omits it. |
| 6 | B. Snapp, M. Tracy, *The Collatz problem and analogues*, J. Integer Sequences 11 (2008), **Article 08.4.7**, https://cs.uwaterloo.ca/journals/JIS/VOL11/Snapp/snapp.html | For T_P(f) = ((x+1)f - f(0))/x on Z_n[x]: all orbits reach a constant over Z_2[x] (Thm 2.1); for n != 2 there are nontrivial cycles (Thm 2.5), e.g. x^{p-1}+1 periodic over Z_p[x], p odd (Prop. 2.3). | Odd characteristic, but the map never raises degree; nothing on divergence. | Read the full PDF (theorem statements). |
| 7 | D. Nichols, *Analogues of the 3x+1 problem in polynomial rings of characteristic 2*, Experimental Math. 27 (2018), no. 1, 100-110 (online 2016), DOI [10.1080/10586458.2016.1227734](https://doi.org/10.1080/10586458.2016.1227734), arXiv:[1610.02545](https://arxiv.org/abs/1610.02545). | Over F_2[t], T(f) = f/t or (mf+1)/t: Terras-type theorem, P(finite stopping time) = 1 if deg m <= 2, and the root of z^d - 2z + 1 in (1/2,1) if d = deg m > 2; probability of a divergent trajectory zero for deg m <= 2 (Thm 2.6). Says existence of genuinely divergent trajectories "is still an open question for most of these polynomials". Reports Matthews-Leigh's m = t^2+1 and its extension to t^n+1, n even. No odd characteristic, no discussion of drift sign. | Characteristic 2 only. In that family negative drift means deg m = 1 (the HMYZ map, which converges), so negative-drift divergence cannot occur there; A3 needs the non-uniform multiplier available when q >= 3. Nichols' measure-zero statement for deg m <= 2 is consistent with (and not contradicted by) a measure-zero divergent family. | Read the ar5iv full text (definitions, theorems, open-question sentence, reference list). |
| 8 | A. Behajaina, E. Paran, *The Collatz problem in F_p[x] and F_p[[x]]*, Finite Fields Appl. 91 (2023), 102265, DOI [10.1016/j.ffa.2023.102265](https://doi.org/10.1016/j.ffa.2023.102265); and *The Collatz map analogue in polynomial rings and in completions*, Discrete Math. 348 (2025, vol. 348 no. 1), 114273, DOI [10.1016/j.disc.2024.114273](https://doi.org/10.1016/j.disc.2024.114273), arXiv:[2312.00390](https://arxiv.org/abs/2312.00390). | For T(f) = (x+1)f - f(0) if f(0) != 0, f/x otherwise: every polynomial over F_p (and over any ring of positive characteristic) is eventually periodic; cycle lengths and counts; power series case. | Odd characteristic, but a non-degree-raising Snapp-Tracy-type map; eventual periodicity, the opposite phenomenon. No divergence or other multipliers. | Read the arXiv 2312.00390 HTML (definition, Theorem 1.1, description of the FFA paper); FFA paper itself only via that description and OpenAlex metadata. |
| 9 | G. Alon, A. Behajaina, E. Paran, *On the stopping time of the Collatz map in F_2[x]*, Finite Fields Appl. 99 (2024), 102473, DOI [10.1016/j.ffa.2024.102473](https://doi.org/10.1016/j.ffa.2024.102473), arXiv:[2401.03210](https://arxiv.org/abs/2401.03210); M. Inselmann, *On the average stopping time of the Collatz map in F_2[x]*, arXiv:[2401.12781](https://arxiv.org/abs/2401.12781). | Stopping-time bounds O(deg^{1.5}) and average stopping time for the HMYZ map. | No overlap (convergent map, characteristic 2). | Search snippets and OpenAlex metadata only. |
| 10 | S. Kionke, *A geometric approach to divergent points of higher dimensional Collatz mappings*, Monatsh. Math. 182 (2017), 851-863, DOI [10.1007/s00605-016-0947-4](https://doi.org/10.1007/s00605-016-0947-4), arXiv:[1511.05893](https://arxiv.org/abs/1511.05893). | Generalized Collatz maps on free abelian groups of rank >= 2: cones of divergent points, density lower bounds; examples (per a search snippet) where finite stopping time has density 1 yet divergent points have positive density; behaviour over rings of algebraic integers differs from the integer conjecture. | Conceptual neighbour ("divergence despite average contraction" in a non-integer ring), but a different ring, mechanism and kind of map. | Abstract read; the density-1 example only from a search snippet. |

Not found / not accessed: the Matthews-Leigh 1987 full text (paywalled; only its review); the
HMYZ and Behajaina-Paran FFA full texts. No OEIS entry for an F_3[x] Collatz-type trajectory
was found.

## 4. Verdict: PARTLY_KNOWN (framework and phenomenon-type known; the specific result appears new)

Known before:

* The framework: Collatz/Syracuse-type maps (m_i f - r_i)/d on F_q[x] (Matthews-Leigh 1987).
* The existence of *provably divergent* trajectories for such maps (Matthews-Leigh 1987, two
  GF(2)[x] examples: multiplier x^2+1, the zero-drift boundary case |m_0 m_1| = |d|^{|d|}, and,
  as cited by Gallardo-Rahavandrainy, (x+1)^3, the positive-drift case), with a self-similar
  closed form along a subsequence of 2^n-type times. The repo's renormalisation-plus-Frobenius
  method is the same kind of argument (regular, self-similar divergent trajectories).
* Matthews' explicit warning that "the conjectural picture is not so clear with GF(q)[x]".
* Odd-characteristic analogues exist (Snapp-Tracy, Behajaina-Paran), but for maps that do not
  raise degree; they prove cycles / eventual periodicity, not divergence.

Not found in any source searched (so: no prior statement found):

* A provably divergent trajectory for a polynomial Collatz-type map in the strictly
  contracting regime (sum of multiplier degrees < q, i.e. negative mean drift under uniform
  constant terms), in any characteristic. In particular nothing over F_3[t].
* The specific map A3, its seed, the six-step renormalisation T^6(f_K) = f_{Theta(K)}, the
  recurrence argument via (1+s)^{3^m} = 1+s^{3^m}, the sqrt(2n/3) rate, or the
  periodic-or-divergent dichotomy on the invariant family.
* For Q4b over F_4: a divergent orbit at mean drift -1/4. But this one is weaker as a
  "negative drift" example: the orbit lies in the invariant subring F_2[t], on which the map
  has drift +1/2 under uniform constant terms (branches -1, +2). Its novelty rests on census
  D1 (multiplier 1+t^3 over F_2), which is not in Matthews-Leigh as reported (they treat
  x^2+1 and the t^n+1, n even, extension per Nichols; and (x+1)^3); Nichols calls divergence
  open for most deg m >= 3. D1's novelty is therefore plausible but rests on the
  inaccessible ML full text.

Boundary: "polynomial Collatz maps can have provably divergent orbits" is known since 1987;
"they can do so in the strictly negative (Haar) drift regime, shown by an explicit F_3 example"
appears new. Since the proof is short and the phenomenon is anticipated in spirit by Matthews,
this is a note-length contribution, not a major result.

## 5. Status of external theorems

None are used. The proof relies only on characteristic-3 Frobenius identities, a binomial
coefficient, and exact finite computations (two independent scripts, exit 0). Nothing depends
on an unpublished preprint.

## 6. Corrections the repo should make

1. `census/round3/polynomial/README.md` (line ~81) and `census/round3/polynomial/snapptracy.md`
   (line ~9): Snapp-Tracy is **Article 08.4.7**, not 08.4.4 (verified on the JIS page and in
   Lagarias II, entry 107).
2. Nichols: cite as Experimental Math. **27 (2018), no. 1, 100-110** (online 2016), not
   "Exp. Math. (2016)" (`census/round3/polynomial/README.md`).
3. Matthews-Leigh: give the full reference J. Number Theory 25 (1987), no. 3, 274-278,
   DOI 10.1016/0022-314X(87)90032-1 (`census/round5/funcfield/README.md` quotes it "from
   memory"; the citation is correct but should be marked verified). Note that the review
   defines "divergent" there as non-existence of residue-class limiting frequencies; Matthews'
   survey Example 9.1 does give degree divergence.
4. `output/tex/a3_divergent_orbit.tex`, Remark "related systems", says "we have not surveyed
   that literature and make no claim about which of the statements here are new". Replace with
   a precise sentence: provably divergent trajectories of polynomial Collatz-type maps go back
   to Matthews-Leigh (1987), in characteristic 2 and at zero or positive drift (Matthews 2010,
   Section 9); we found no prior example in the negative-drift regime or over F_3. Add
   references #1, #2 and, for context, #5-#8.
5. `output/tex/stopping_time_applications.tex`, Sources: the only prior work cited is Nichols.
   Add Matthews-Leigh 1987 and Matthews 2010, Section 9. Also state that the Q4b orbit lies in
   the F_2[t] subring where the drift is +1/2, so the "negative mean drift" headline applies to
   the F_4 Haar average only.
6. `census/round3/polynomial/README.md`: Gallardo-Rahavandrainy is now published (Rev. Un.
   Mat. Argentina, 2026, pp. 295-302, DOI 10.33044/revuma.5555); Alon-Behajaina-Paran is
   Finite Fields Appl. 99 (2024) 102473; Behajaina-Paran is FFA 91 (2023) 102265 and
   Discrete Math. 348 (2025) 114273. Its statement "the Matthews-Leigh paper and Matthews'
   later surveys were not accessible" can be updated: the survey is freely available at
   numbertheory.org and has been read (Section 9).
7. Wording in `census/round6/a3_divergence/README.md` Remarks ("Negative mean drift therefore
   does not prevent divergence"): keep, but add "mean drift under uniform constant terms; the
   divergent orbit's own branch frequencies are non-uniform and give positive drift". Also
   mention that Matthews (2010) already observed the GF(q)[x] picture is unclear.
8. The tex abstract claim "The argument has no counterpart for integer maps" is an opinion,
   appropriately hedged in the body; no literature contradicts it.

No result the repo calls open was found solved, and no misattribution of the A3 theorem was
found.

## 7. Sources downloaded

* Matthews survey PDF: http://www.numbertheory.org/PDFS/survey.pdf (revised 2012).
* Lagarias bibliographies: https://arxiv.org/pdf/math/0309224, https://arxiv.org/pdf/math/0608208
* Snapp-Tracy: https://cs.uwaterloo.ca/journals/JIS/VOL11/Snapp/snapp.pdf
* Nichols: https://ar5iv.arxiv.org/html/1610.02545
* Behajaina-Paran: https://arxiv.org/html/2312.00390v2
* Gallardo-Rahavandrainy: https://arxiv.org/html/2510.07530v1
* zbMATH review of Matthews-Leigh: zbMATH Open API, document 0616.10010; MaRDI item
  https://portal.mardi4nfdi.de/wiki/Item:Q1821137
