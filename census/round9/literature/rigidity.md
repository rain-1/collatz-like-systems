# Literature and novelty check: round7/rigidity

Result checked: "No finite-automaton separator: automatic forward-invariant sets of the 1932
permutation are trivial in bases 2^x 3^y" (`census/round7/rigidity/`, with the earlier notes
`output/pdf/binary_invariant_classification.pdf` (base 2) and
`output/tex/smooth_base_invariants.tex` (bases 2^x 3^y, density-zero dichotomy)).

Date of check: 29 Nov 2026. Only mathematical terms were searched.

## 1. What the repository claims

* G is Collatz's 1932 permutation, G(3q)=2q, G(3q+1)=4q+1, G(3q+2)=4q+3. This is OEIS
  A006369 and the "original Collatz function" of Klamkin (1963) as described in Lagarias's
  annotated bibliography (entry Keller 1999 quotes exactly this formula).
* **Main Theorem.** For a "3:2 map" R (contains G, perm_swap, perm_b) and b = 2^x 3^y, every
  b-automatic S with R(S) ⊆ S equals (P \ F2) ∪ F1, with P an R-invariant periodic set of
  period coprime to 6 and F1, F2 finite unions of cycles. For G (and its conjugate perm_b),
  S is a finite union of cycles or the complement of one. So no such automaton separates
  11 = G(8) from 8.
* External input: Konieczny's Theorem B (asymptotic Cobham theorem). Everything else is
  proved in the folder: Theorem D (entry set has density zero, any base), the bridge Lemmas
  4/4', Lemma 6 (periodic invariant sets), Lemma 7 (angle lemma), Lemma 8 (positive-measure
  significand closure gives positive upper density), Proposition F (Konieczny-free case with
  finite entry set, using classical Cobham).
* Standard facts quoted from memory: msd/lsd equivalence, kernel criterion, b vs b^j,
  Büchi–Bruyère closure under Presburger-definable maps, Cobham 1969.

## 2. External theorems: status and exact statements

### Konieczny, Theorem B — PUBLISHED (the repository says it is not)

* J. Konieczny, *An asymptotic version of Cobham's theorem*, **Acta Arithmetica 211 (2023),
  323–343**, DOI 10.4064/aa220927-17-8, published online 8 Nov 2023. Preprint
  arXiv:2209.09588 (v1 only, 20 Sep 2022; the arXiv page carries no journal-ref, which is
  presumably why the repo missed it).
  - Journal page (READ, metadata and abstract only):
    https://impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/211/4/115317/an-asymptotic-version-of-cobham-s-theorem
  - arXiv: https://arxiv.org/abs/2209.09588 (READ_SOURCE: PDF text extracted and read, pp. 1–3).
* Exact statements in arXiv v1 (verified by me from the PDF text, matching the repo's
  quotation verbatim):
  - ≃: f(n)=g(n) for almost all n, i.e. |{n<N : f(n)≠g(n)}|/N → 0.
  - k-kernel N_k(f) = { n ↦ f(k^α n + r) : α, r ∈ N_0, r < k^α }.
  - Definition 1.1: f (finite-valued) is asymptotically k-automatic iff |N_k(f)/≃| < ∞.
  - Theorem A: asymptotically k- and asymptotically l-automatic (k, l multiplicatively
    independent) ⇒ asymptotically invariant under a nonzero shift.
  - Theorem B: "Let Ω be a finite set, let k, l ≥ 2 be multiplicatively independent integers
    and let f : N0 → Ω be a sequence. Suppose that f is k-automatic and asymptotically
    l-automatic. Then f is asymptotically equal to a periodic sequence."
  - The paper also notes (Section 4) that "asymptotically automatic in two bases" does NOT
    suffice for asymptotic periodicity; one genuine automaticity is needed. The repo uses
    Theorem B correctly: for y ≥ 1, f is b-automatic and asymptotically 2-automatic; for
    y = 0, f is 2-automatic and asymptotically 3-automatic.
* Not verified: I could not access the full text of the Acta Arithmetica version, so I have
  not confirmed that the journal version's numbering and wording of Theorem B are unchanged.
  The title and abstract are the same. Cite the journal version and check the numbering
  against it when someone has access.

### Related Konieczny papers (do not confuse)

* J. Byszewski, J. Konieczny, *A density version of Cobham's theorem*, Acta Arith. 192
  (2020), 235–247, DOI 10.4064/aa180626-13-1, arXiv:1710.07261 (READ_ABSTRACT, journal page
  https://impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/192/3/113302/a-density-version-of-cobham-s-theorem).
  If f is k-automatic, g is l-automatic and f ≃ g, both are ≃ a periodic sequence. It is
  Corollary 1.5 of the 2023 paper. It does not suffice for the repo's argument, because the
  repo produces only asymptotic l-automaticity, not a genuinely l-automatic g.
* J. Konieczny, *On asymptotically automatic sequences*, Acta Arith. 215 (2024), no. 3,
  249–287, DOI 10.4064/aa230619-26-4, arXiv:2305.09885 (READ_ABSTRACT). A different paper:
  closure properties, subword complexity, frequencies. REFEREE1 correctly says it is a
  different paper, but wrongly concludes that the 2022 paper is unpublished.

### Other quoted standard facts

* Cobham (1969), Math. Systems Theory 3, 186–192: correctly stated (also restated on p. 1 of
  Konieczny 2023; READ_SOURCE for that restatement).
* Büchi–Bruyère: Bruyère, Hansel, Michaux, Villemaire, *Logic and p-recognizable sets of
  integers*, Bull. Belg. Math. Soc. Simon Stevin 1 (1994) 191–238. Not re-read; the use made
  of it (graph of a 3:2 map is Presburger definable, so R(S), R^{-1}(S), D are automatic) is
  standard. A direct automaton construction (long division by 3) is also given in the base-2
  note, so this dependence is light.
* Lemma 3a (positive upper density ⇒ positive lower logarithmic density) follows from a known
  stronger statement: **Albayrak and Bell, Proposition 5.2** (arXiv:2304.09223, *Quantitative
  estimates for the size of an intersection of sparse automatic sets*, READ_SOURCE for that
  proposition): a k-automatic set has positive lower (natural) density or counting function
  O(x^{1-ε}). Journal status of that paper not checked. The repo's own proof of 3a is fine;
  the remark is only that the fact is known.

## 3. Closest prior work found

| # | reference | what it proves | overlap with the repo | verified |
|---|---|---|---|---|
| 1 | Konieczny, Acta Arith. 211 (2023) 323–343; arXiv:2209.09588 | Asymptotic Cobham theorem (Thm B above) | The key external tool. No dynamics, no Collatz map | READ_SOURCE (arXiv PDF); journal metadata read |
| 2 | Byszewski–Konieczny, Acta Arith. 192 (2020) 235–247; arXiv:1710.07261 | Density version of Cobham | Predecessor of 1; insufficient alone here | READ_ABSTRACT |
| 3 | Shallit–Wilson, *The "3x+1" problem and finite automata*, Bull. EATCS 46 (1991/1992) 182–185, https://cs.uwaterloo.ca/~shallit/Papers/wilson.pdf | For the 3x+1 map, the set S_i of n reaching 1 with exactly i odd steps (≥3) is 2-automatic (Thm 3.1), by simulating 3x+1 on lsd-first input | Same basic device (an automaton can be composed with an affine branch map). Proves automaticity of natural sets; says nothing about invariant sets, separators or the 1932 permutation | READ_SOURCE |
| 4 | Klarner, *m-recognizability of sets closed under certain affine functions*, Discrete Appl. Math. 21 (1988) 207–214 | Sets generated from seeds by maps m^{e_i}x + a_i (one base m) are m-recognisable | Opposite phenomenon: closure under single-base affine maps gives automaticity. Contrast with the repo, where slopes 2/3, 4/3 mix two bases and force triviality | READ via Lagarias's annotation only (math/0309224, entry 98) |
| 5 | Venturini, *Iterates of number theoretic functions with periodic rational coefficients*, Stud. Appl. Math. 86 (1992) 185–218 | Classifies g-ergodic sets that are finite unions of congruence classes; example: g(3m)=2m, g(3m+1)=4m+3, g(3m+2)=4m+1 has {m ≡ 0, 5 mod 10} as a g-ergodic set | That example is exactly the repo's perm_swap SW, and the set is 5Z. So the invariance of 5N0 under SW (Corollary 2, Lemma 6 for SW) is in Venturini 1992. Whether Venturini also shows that G has no nontrivial invariant finite union of congruence classes (the repo's Lemma 6 for G) I could not check | READ via Lagarias's annotation only (math/0309224, entry 176); paper itself not accessed |
| 6 | Dhiman–Pandey, *Logical undefinability of the generalized Collatz transition relation in Büchi arithmetic*, arXiv:2601.12772 (v2, Jun 2026; no journal ref) | The relation {(x, T^k(x), 2^k)} for T_{q,d} (q odd prime) is not definable in ⟨N,+,V_2⟩, via Cobham–Semënov | Same family of tools (Büchi arithmetic + Cobham–Semënov) applied to Collatz-type maps; it concerns the iterated transition relation of the 3x+1-type map in base 2, not invariant sets, and not the 1932 permutation | READ_SOURCE (Def. 6, Thm 8) |
| 7 | Yolcu–Aaronson–Heule, *An automated approach to the Collatz conjecture*, J. Automated Reasoning 67 (2023); arXiv:2105.14697 | Collatz as termination of mixed binary–ternary string rewriting; automated proofs of weakenings via matrix/arctic interpretations; a non-existence result for natural matrix interpretations of a unary Zantema system | Another "no certificate of this shape" result, for a different certificate class (weighted-automaton interpretations) and the 3x+1 map | READ_ABSTRACT / search snippet |
| 8 | Lagarias, *The 3x+1 problem: an annotated bibliography (1963–1999)*, arXiv:math/0309224, and *II (2000–2009)*, arXiv:math/0608208 | Survey | Searched the full text for "automat", "permutation", "original Collatz". Only automata entries: Shallit–Wilson, Klarner, Korec (cellular automaton), Bernstein–Lagarias shift automata, an entry on a ternary automaton for an inverse map. No result on automatic invariant sets of the original permutation | READ_SOURCE (text grep and the relevant entries) |
| 9 | Conway, *On unsettleable arithmetical problems*, Amer. Math. Monthly 120 (2013) 192–198 | Discusses the amusical permutation (inverse of G) and the orbit of 8, suggests it may be unsettleable | Context only; no automata | FROM_SEARCH_SNIPPET |
| 10 | Kari, *Cellular automata, the Collatz conjecture and powers of 3/2*, DLT 2012, LNCS 7410, 40–49; Kari–Kopra, RAIRO ITA 51 (2017) | Reversible CA multiplying by 3/2 in base 6; links to Mahler's Z-numbers | Base-6 automata and 2-adic/3-adic mixing, but cellular automata on configurations, not automatic invariant sets | FROM_SEARCH_SNIPPET |
| 11 | Esparza–Raskin–Welzel-Mohr, *Regular model checking upside-down*, LMCS (2025); arXiv:2205.03060 | Regular inductive invariants for regular transition systems | General framework in which "a regular forward-closed set containing 11 but not 8" is a regular inductive invariant; no Collatz content found | FROM_SEARCH_SNIPPET |
| 12 | Kohl, RCWA thesis (2005) and papers | Group theory of residue-class-wise affine permutations; Collatz's permutation is an RCWA element | No automata/invariant-set classification found | READ via Lagarias II annotation only |

## 4. Verdict: NEW (main theorem), with known ingredients

**No prior statement found** (in the searches of §6) of any of the following:

* the classification of b-automatic G-forward-closed sets for b = 2 (codex note) or for
  b = 2^x 3^y (round 7), or the consequence that no automaton in these bases separates 11
  from 8;
* the extension to the class of "3:2 maps";
* Theorem D (density-zero entry set for automatic forward-closed sets of 3:2 maps, any
  base), Lemma 7 (angle lemma) and Lemma 8 (positive-measure significand closure ⇒ positive
  upper density) as stated.

**Known, or consequences of known results:**

* The asymptotic Cobham theorem (Konieczny 2023) — the deep step, external.
* Classical Cobham (Proposition F).
* Lemma 3a: follows from Albayrak–Bell Prop. 5.2 (positive lower density or O(x^{1-ε})).
  Lemmas 3b, 3c are routine Markov-chain refinements of the same kind (no exact statement
  found).
* Automaticity of images/preimages under Presburger-definable maps (Büchi–Bruyère); the
  Shallit–Wilson simulation is the same device for 3x+1.
* perm_swap: invariance of 5Z (Venturini 1992 example, reported by Lagarias).
* F3 (no ultimately periodic separator) is the periodic special case; it overlaps
  Venturini-type classifications of invariant unions of congruence classes, which I could
  not read.
* perm_b = τ^{-1} G τ: the perm_b result is the G result (already noted by REFEREE1).

The precise boundary: what is new is the dynamical argument that turns forward closure
under a 2-3 mixing permutation into (i) a density-zero entry set, (ii) asymptotic
automaticity in a second base, and (iii) finiteness of the exceptional side. The
Cobham-type rigidity that closes step (ii) is Konieczny's published theorem.

## 5. Corrections the repository should make

1. **Konieczny's Theorem B is refereed and published.** Replace every "arXiv preprint, no
   journal version located / unrefereed" with: J. Konieczny, *An asymptotic version of
   Cobham's theorem*, Acta Arith. 211 (2023), 323–343, doi:10.4064/aa220927-17-8
   (arXiv:2209.09588). Affected: `census/round7/rigidity/README.md` (revision section, line
   ~144), `census/round7/rigidity/REFEREE1.md` (lines 36–40, 104, 118: the claim "Theorem B
   has not been through peer review" is wrong), `census/round7/README.md` line 16,
   `census/round8/word/README.md` ("Konieczny's arXiv Theorem B", lines 161, 398), and the
   bibliographies of `output/tex/smooth_base_invariants.tex`,
   `output/tex/binary_certificates_5np.tex` and the base-2 PDF note. The label can become
   "PROVED, using Konieczny's Theorem B (Acta Arith. 2023)". Keep the remark that nobody here
   checked its proof, and check the theorem numbering against the journal version.
2. **Credit Venturini (1992)** for the SW-invariant set 5Z (= {0, 5 mod 10}) in Corollary 2 /
   §8 of `rigidity_theorem.md`: it appears there as an example of a g-ergodic set for exactly
   the map g(3m)=2m, g(3m+1)=4m+3, g(3m+2)=4m+1. Also mention Venturini as the natural
   reference for classifying invariant unions of residue classes (Lemma 6, F3), and say that
   Lemma 6 for G may already be in Venturini (not checked).
3. **Lemma 3a**: add "this also follows from Albayrak–Bell, arXiv:2304.09223, Prop. 5.2".
4. **Cite Byszewski–Konieczny (2020)** as the predecessor and explain why it is not enough
   (it needs a genuinely l-automatic g), and cite Shallit–Wilson (1991) for the
   automaton-composition device.
5. Add precise bibliographic data for Bruyère–Hansel–Michaux–Villemaire, Bull. Belg. Math.
   Soc. Simon Stevin 1 (1994) 191–238, and Allouche–Shallit (CUP 2003), currently "quoted from
   memory".
6. The codex tex note says "Novelty has not been checked against the literature"; it can now
   say "no prior statement found in the searches of round9/literature/rigidity.md".

No result the repo calls open was found solved: the orbit of 8 remains open (Conway 2013,
Lagarias), bases with a prime factor ≥ 5 and Boolean combinations across bases were not
found treated anywhere.

## 6. Searches run (web search unless stated)

1. arXiv abstract page 2209.09588 (fetched); PDF text extracted and read.
2. "asymptotic version of Cobham's theorem" Konieczny journal → Acta Arith. 211; IMPAN page fetched.
3. Collatz 1932 permutation 3q→2q, 3q+1→4q+1, 3q+2→4q+3 orbit of 8.
4. automatic set invariant under Collatz map finite automaton forward invariant 3x+1 regular.
5. regular model checking Collatz termination regular invariant.
6. arXiv 2601.12772 abstract and PDF (fetched; Def. 6, Thm 8 read).
7. Shallit–Wilson PDF (fetched, read in full).
8. Byszewski Konieczny density version of Cobham's theorem; IMPAN page fetched.
9. Collatz original problem permutation 1932 Lagarias cycle 8.
10. automatic sets closed under a piecewise affine map Cobham invariant set periodic.
11. k-automatic sequences invariant under generalized Collatz map conjugacy.
12. arXiv 2605.15094 (loop termination and generalized Collatz sequences) abstract.
13. Yolcu Aaronson Heule automated approach Collatz rewriting.
14. Conway "On unsettleable arithmetical problems" orbit of 8.
15. OEIS A006369 (fetched).
16. amusical permutation finite automaton invariant set regular language.
17. "asymptotically automatic" application dynamical invariant set Collatz.
18. arXiv 2305.09885 abstract; journal data via mathdoc page.
19. Lagarias annotated bibliographies math/0309224 and math/0608208: downloaded, full-text
    grep for automat / permutation / original Collatz, relevant entries read.
20. arXiv 2603.11066 abstract.
21. Cobham theorem Collatz automatic sequences Allouche Shallit base 2 and base 3.
22. Kari cellular automata Collatz powers of 3/2.
23. Venturini 1992 g-ergodic sets permutation (paper itself not found online).
24. Kohl RCWA Collatz permutation invariant residue classes.
25. Matthews generalized 3x+1 Markov ergodic sets.
26. automatic set closed under multiplication by independent integer, Furstenberg ×2×3 analogue.
27. "orbit of 8" Collatz permutation automaton separator.
28. Byszewski Konieczny automatic sequences generalised polynomials.
29. automatic set density zero counting function O(N^α) dichotomy; arXiv 2304.09223 PDF
    (Prop. 5.2 read).
30. IMPAN download link for the journal full text of Konieczny 2023 (not accessible).

Sources not accessed: the Acta Arithmetica full text of Konieczny 2023; Venturini 1992 and
1997; Klarner 1988; Conway 2013 full text; Kari 2012 full text.
