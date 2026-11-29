# Literature check: cycles of the 1932 permutation with at most 95 runs (29 Nov 2026)

Scope: `round8/cycle_equation/` Theorem A (with A1, A3) and its run-form setting (`round7/orbit8/README.md`,
three-centre normal form), as summarised in `results/perm_1932_ledger.md` §2. Theorem C and B are only
touched on where the literature speaks to them. This note is a literature and novelty check. It does
not re-verify the mathematics, which REFEREE1.md has done.

## 1. What is claimed

T(3q) = 2q, T(3q+1) = 4q+1, T(3q+2) = 4q+3 on the positive integers. A *run* is a maximal block of
steps with the same branch digit x mod 3. Equivalently, it is a block about one of the 3-adic fixed points
c in {0, 1, -1} with T^k(c + 3^k m) = c + 2^{ak} m.

* **Theorem A.** Every positive cycle other than (1) with at most 95 (cyclic) runs is (2 3), (4 5 7 9 6)
  or the 12-cycle through 44. These have 2, 4 and 9 runs.
* **A1.** For each r there are explicit bounds L <= Lmax(r) and min <= N0(r) for r-run cycles.
* **A3.** A cycle through 8 has at least 96 runs.

Ingredients:

1. The closing identity Λ = E log 2 − L log 3 = Σ_j log((N_j − c_{j−1})/(N_j − c_j)), giving |Λ| <= 2r/(n−1).
2. A growth chain L <= Lb(r, n) ≈ e^{0.155 r} log n.
3. **External:** Matveev's lower bound for linear forms in logarithms, in the form of Bugeaud–Mignotte–Siksek
   (Annals 163 (2006), Theorem 9.4, real case).
4. **External, standard:** best approximation by continued-fraction convergents (Lagrange; Khinchin
   Thms 16–17).
5. An exhaustive enumeration of all candidate minima up to 112,868,648,266.

## 2. Closest prior work (read, in order of relevance)

| # | Reference | What it proves about this map | Overlap with Theorem A | How verified |
|---|---|---|---|---|
| 1 | **J. L. Simons, "On the (non-)existence of m-cycles for generalized Syracuse sequences", Acta Arith. 131 (2008), 217–254, §5 "The inverse Collatz problem", Lemma 23.** doi:10.4064/aa131-3-2, free PDF https://www.impan.pl/shop/en/publication/transaction/download/product/82891 | Treats exactly the inverse map x -> 3x/2 (even), (3x±1)/4 (x ≡ ±1 mod 4). This is T^{-1}, with the same cycles reversed. An *m-cycle* has m local minima. **Lemma 23: for m <= 9 there are no m-cycles other than (1), (2,3), (4,6,9,7,5) and the 44-cycle.** The method has four parts: (a) chain equations a_i 3^{k_i} = b_{i0} 4^{l_{i0}} ± 1 between "sub-subsequences", which are this repo's runs about ±1; (b) a telescoping bound **|Λ| < Σ_{i<m} 2/(x_i − 2), which has one term per local minimum, not per run** (eqs. (49)–(55)); (c) the chaining x_{i+1} <= b x_i^δ; (d) Rhin's bound |Λ| > e^{−13.3(0.46057+log K)}, plus a computer check of all x_0 <= X0. | **Large, partial overlap.** A cycle with r runs has m <= r/2 local minima, because every fall block is one run and every rise block is at least one run. So r <= 95 implies m <= 47. Cycles with r <= 95 and m <= 9 are already covered by Lemma 23. Lemma 23 also covers m <= 9 with *any* number of runs, which Theorem A does not. The two restrictions are incomparable. Theorem A is new exactly on cycles with **at most 95 runs and 10 <= m <= 47 local minima**. | READ_SOURCE (full text of §§1–2 and 5; §5.1–5.6 read line by line) |
| 2 | J. L. Simons, "Cycles and divergent trajectories for a class of permutation sequences", arXiv:2205.10582v1 (21 May 2022). https://arxiv.org/abs/2205.10582 | For P(a,b,c,d) permutations: finitely many m-cycles for each m, computable (Thm 2(1), via Roth for finiteness and Baker for effectivity). For the Collatz permutation P(1,3,2,2) with X0 = 10^6, **Cor. 11(a): m <= 2 gives only (1), (2,3), (4,6,9,7,5)**. For m = 3, 4, 5, Cor. 11(b)–(d) leave candidate (K, L) pairs with x_i >= 10^6 unexcluded. The Λ bound there is the weaker one, K·ε, with one term per rising element, and is not the 2008 telescoping one. | Effective finiteness for fixed m implies effective finiteness for fixed r, since m <= r/2. So **A1 is qualitatively implied** by Thm 2(1). The explicit constants of A1 are not in the preprint. Cor. 11 lists nothing beyond m <= 2 unconditionally. Oddities: Thm 2(3) says "for m <= 5 no other cycles than those listed in Cor. 11", but Cor. 11 leaves candidates open. Cor. 11(b) lists the 44-cycle as 10 elements with m = 3, while its own §4.2 table gives (44,111,12,4). The preprint does not cite Simons 2008 §5. | READ_SOURCE (full arXiv v1). No journal reference on arXiv. zbMATH lists it as a preprint only. |
| 3 | A. O. L. Atkin, "Comment on Problem 63-13*", SIAM Review 8 (1966), 234–236 | Per Lagarias's annotation: a method that bounds the least element of any cycle of *given period p*, and a computation showing **no cycles of period < 200** apart from periods 1, 2, 5, 12. Also per Lagarias, Shanks's entry says Atkin proved there is no cycle of period 41. Heuristic for finitely many cycles. | Period-based, not run-based. Atkin's inequality (reproduced in Tremblay, below) is the same closing identity as Lemma Λ, with an error term proportional to the number of rises k_1. No overlap with run counts. | Not accessed (paywalled). Content via Lagarias's annotated bibliography (READ_SOURCE of the bibliography) and Tremblay's reconstruction (READ_SOURCE). |
| 4 | M. S. Klamkin, Problem 63-13*, SIAM Review 5 (1963), 275–276. D. Shanks, Comments on Problem 63-13*, SIAM Review 7 (1965), 284–286 | Klamkin poses the problem: is the cycle of 8 infinite, are there finitely many cycles, are there more finite cycles? Shanks reports the 12-cycle, follows the orbit of 8 past 10^10, and notes that periods 1, 2, 5, 12 are convergent denominators of log_2 3. | Statement of the problem. No run classification. | Not accessed. Content via Lagarias's annotated bibliography. |
| 5 | J. C. Lagarias, "The 3x+1 problem and its generalizations", Amer. Math. Monthly 92 (1985), 3–23. https://web.williams.edu/Mathematics/sjmiller/public_html/1/addcomments/Lagarias_3x+1AndItsGeneralizations.pdf | pp. 3–4: Collatz's notebook of 1 July 1932, the permutation P, and "his original question concerning g^(k)(8) has never been answered". | Background only. | READ_SOURCE (scanned pp. 3–6) |
| 6 | J. C. Lagarias, "The 3x+1 problem: an annotated bibliography (1963–1999)", arXiv:math/0309224. "…II (2000–2009)", arXiv:math/0608208 | Annotations of Klamkin, Shanks, Atkin, Keller (1999), Kohl, Simons (2008). Keller 1999 (Missouri J. Math. Sci. 11): permutations g_p of "type V" (g_3 conjugate to this map) have finitely many cycles of each period. | Background. The Simons 2008 annotation mentions "the inverse Collatz problem", which is what led to item 1. Note: the annotations of Klamkin and Shanks say the 12-cycle has "smallest element n = 144". That is a typo for 44. | READ_SOURCE |
| 7 | J. H. Conway, "On unsettleable arithmetical problems", Amer. Math. Monthly 120 (2013), 192–198. doi:10.4169/amer.math.monthly.120.03.192 | Names the inverse μ = T^{-1} the "amusical permutation". Lists the four finite cycles as "what seem to be all". Says the orbits of 8 and 14 were followed in both directions past 10^400, and past 10^5000 after 200,000 iterations (Fig. 2). Argues that "8 belongs to an infinite cycle" is probably true but unsettleable. | No theorem on cycles. | READ_SOURCE (author PDF copy at raganwald.com) |
| 8 | J. C. Lagarias, Centennial Problem 1932, in S. J. Miller (ed.), "Pi Mu Epsilon centennial problems", Pi Mu Epsilon J. (2014). https://web.williams.edu/Mathematics/sjmiller/public_html/math/papers/pme100problemspart4formatted2.pdf | States the orbit-of-8 problem and density subproblems. "It has been checked that the orbit of 8 includes numbers larger than 10^400." | Background. | READ_SOURCE |
| 9 | J. C. Lagarias, "The 3x+1 problem: an overview", in *The Ultimate Challenge* (AMS 2010), 3–29, arXiv:2111.02635 | Conjecture (C4): permutations of generalized Collatz type that are not of finite order have finitely many periodic orbits. The original Collatz function "was long ago conjectured to have finitely many cycles". | Background. | READ_SOURCE |
| 10 | R. Tremblay, "Generalized 3x+1 mappings: searching for cycles", arXiv:1907.13302 (2019). "…counting cycles", arXiv:1909.00213 | Re-derives Atkin's inequality min <= (63/248)/(min_k1 |k1 log 1.5 − k log 2|/k1)-type bound per period. Heuristic search. | Period-based. No run classification. | READ_SOURCE (relevant sections) |
| 11 | OEIS A006368, A006369, A217218, A028393, A028394 | A217218: "It is believed that this is the longest trajectory that cycles under A006368". A028393 (orbit of 8): "conjectured … never repeats" (Sloane 2009). The b-file has 10^4 terms. | None. | READ_SOURCE (entry pages) |
| 12 | M. Tavares, "A remark about the density of the orbits of the Collatz permutation", Discrete Math. 313 (2013), 2139–2145 | About density of orbits, judging from the title and zbMATH classification. | None apparent. | Title/metadata only (zbMATH API, Crossref). Abstract not accessible. |
| 13 | R. K. Guy, *Unsolved Problems in Number Theory*, E17 | Permutation sequences, Collatz's original permutation. | Background. | Not accessed. Cited via Simons and Lagarias. |
| 14 | Simons–de Weger, Acta Arith. 117 (2005); Hercher, J. Integer Seq. 26 (2023) Art. 23.3.5 (arXiv:2201.00406) | m-cycles of the **3x+1** map: none for m <= 91 (Hercher). | Methodological analogue only (different map). A 2026 Zenodo preprint claims m <= 95 for 3x+1. Its "95" is unrelated to the 95 here. | READ_ABSTRACT (Hercher). FROM_SEARCH_SNIPPET (Zenodo). |

## 3. Verdict: PARTLY_KNOWN

**Known before the repo:**

* The closing identity (product of step factors around a cycle) and the use of convergents of log_2 3.
  These go back to Shanks (1965) and Atkin (1966). Simons (2008, 2022) uses them for this very map.
* Effective finiteness of cycles for each fixed complexity parameter. This holds per period (Atkin 1966;
  Keller 1999 for the type-V family) and per number m of local minima (Simons 2008 §5; Simons 2022 Thm 2(1)).
  Since r >= 2m, **A1 is known qualitatively**. Only its explicit constants (Lmax(r), N0(r)) are new.
* **Classification of all cycles with at most 9 local minima** (Simons 2008, Lemma 23). This contains every
  cycle with at most 95 runs *and* at most 9 local minima. In particular it contains the m <= 2 result
  (Simons 2022 Cor. 11(a)) that the ledger currently cites as the state of the art.
* The run (three-centre) structure itself. Simons 2008 §5.2 writes the descending parts of the inverse
  map as chained "sub-subsequences" b·4^l ± 1 -> b·3^l ± 1, which are exactly the runs about ±1. The
  explicit three-centre normal form with the 3-adic fixed points 0, ±1 is elementary. I found no
  statement of it in exactly this form, but it should be presented as elementary, not as new.

**Not found in any source searched (new as far as these searches go):**

* The complete list of cycles with **at most 95 runs**, which is new for cycles with 10 to 47 local minima.
* The explicit run-indexed bounds Lmax(r), N0(r), Lb(r, n) and Γ_r ≈ e^{0.155 r}.
* The use of Matveev/BMS with no numerical assumption X0 (Simons 2008 and 2022 both assume x_i > X0 and close
  the gap by a computer search; here the enumeration up to N0 is itself the search).
* Corollary A3 (a cycle through 8 has >= 96 runs) and Theorem C/B as period bounds for a cycle through 8.
  The literature records only growth of the orbit of 8 (past 10^10 by Shanks 1965; past 10^400 by
  Conway 2013 and Lagarias 2014; 200,000 iterations in Conway's Fig. 2). It records no stated lower bound
  on the period of a cycle through 8 beyond what these iteration counts imply. Atkin's "no cycle of
  period < 200" is the only published period classification found.

**Methodological remark (not a correction).** Simons's telescoping bound (2008, eqs. (49)–(55)) has one
term per local minimum. The repo's Lemma Λ has one term per run, so it pays for every switch between
centres +1 and −1 inside a rise block. In the repo's notation the summands log((N_j − c_{j−1})/(N_j − c_j))
alternate in sign across such switches, and the N_j increase along a rise block, so they telescope. This
suggests that Theorem A could be restated, or strengthened, in terms of local minima. Combined with an
explicit unconditional replacement of Simons's X0 search, that could extend Lemma 23 beyond m = 9. I did not
check this.

## 4. External theorems used

* **Matveev's bound, as in Bugeaud–Mignotte–Siksek, Annals of Math. 163 (2006), 969–1018, Theorem 9.4.**
  It is published. I checked the statement in both the arXiv version (math/0403046v1, Theorem 9.4) and the
  Annals PDF (Theorem 9.4, same numbering). Λ = α_1^{b_1}…α_n^{b_n} − 1. In the real case,
  log|Λ| > −1.4·30^{n+3} n^{4.5} D^2 (1 + log D)(1 + log B) A_1…A_n, with A_j >= max{D h(α_j), |log α_j|, 0.16}.
  The README matches. With n = 2, D = 1, A_1 = log 2 and A_2 = log 3, the constant is 1.4·30^5·2^{4.5}·log 2·log 3 ≈ 5.86·10^8.
  BMS derive it from Matveev, Izv. Ross. Akad. Nauk Ser. Mat. 64 (2000), 125–180 (Izv. Math. 64 (2000),
  1217–1269), Corollary 2.3. That is published. Laurent 2008 (Acta Arith. 133, Cor. 2), which the repo
  uses elsewhere, would give a much smaller two-logarithm constant, but it is not needed.
* **Best approximation by convergents.** Standard. Khinchin, *Continued Fractions*, Theorems 16–17:
  non-integer convergents are exactly the best approximations of the second kind. Secondary sources agree
  (I. Short, arXiv:0912.1997, Thm 1.1); I did not see the book itself. Caveat: θ = log_2 3 = 1 + 0.585 lies
  in the exceptional range a_0 + [1/2, 1), so the convergent 1/1 is *not* a best approximation of the second
  kind. REFEREE1 checked that the code handles this entry safely.
* Simons 2008 Lemma 23, which the repo does **not** use, depends on Rhin (1987). The repo's own constants
  audit lists Rhin's exact form as unverified. It also depends on a numerical search to an X0 that §5 does
  not state explicitly; Corollary 22's thresholds are consistent with X0 ≈ 2·10^6, which is my inference.
  If the repo cites Lemma 23, it should flag both points.

## 5. Corrections the repo should make

1. **Missing prior work (most important).** `results/perm_1932_ledger.md` §2 cites only Simons 2022
   Cor. 11(a) (m <= 2) for local-minimum classification. Simons, Acta Arith. 131 (2008), §5, Lemma 23,
   classifies all cycles with **m <= 9** local minima for this map, in its inverse form. The row "At most two
   local minima" should become "at most nine local minima (Simons 2008, Lemma 23, conditional on Rhin's
   constant and Simons's computer search)". Alternatively, keep the row and add Lemma 23 alongside it.
   `round8/cycle_equation/README.md` should cite Simons 2008 §5 and Simons 2022 as the closest prior work.
   At present it mentions only Simons–de Weger for 3x+1.
2. **Precise novelty statement for Theorem A.** It is the first unconditional classification by *run count*
   found in these searches. The part beyond the literature is the cycles with <= 95 runs and 10 to 47 local
   minima. A1 should be described as "explicit constants for a finiteness statement implied by Simons (2008;
   2022, Thm 2(1)) via m <= r/2".
3. **Relation r >= 2m.** State it explicitly, so readers can compare Theorem A with the m-cycle literature.
   Note that the two classifications are incomparable: neither implies the other.
4. **Simons 2022 internal inconsistencies.** The repo already notes the 44-cycle entry (10 elements, m = 3,
   against 12 elements, m = 4). Add that Thm 2(3) says more than Cor. 11 proves for m = 3, 4, 5, and that the
   2022 preprint does not cite the stronger 2008 Lemma 23.
5. **Do not copy "n = 144".** Lagarias's annotated bibliography gives the least element of the 12-cycle as
   144. That is a typo for 44.
6. **Conway citation** in `round7/orbit8/README.md` ("quoted from memory"). It is now checked: Conway (2013) §5,
   "The simplest assertion about µ that I believe to be true but unsettleable is that 8 belongs to an infinite
   cycle." That file can drop "quoted from memory".
7. **Khinchin.** The citation "Thms 16–17" is consistent with secondary sources. Mention the a_0 + [1/2, 1)
   exception (the 1/1 entry).

## 6. Searches run (web, all with mathematical terms only)

* "Collatz 1932 permutation cycles orbit of 8 lower bound cycle length"
* "Atkin 1966 comment on problem 63-13 SIAM Review cycles permutation 3n 2n"
* "OEIS amusical permutation A006368 A006369 cycle 44 trajectory of 8"
* "Lagarias The 3x+1 problem and its generalizations 1985 pdf original Collatz permutation cycles period"
* "Conway On unsettleable arithmetical problems amusical permutation cycles orbit of 8"
* "Collatz permutation m-cycles local minima linear forms in logarithms nonexistence" (extended)
* "NON-EXISTENCE OF COLLATZ m-CYCLES FOR m ≤ 95"
* "arXiv original Collatz permutation g(3n)=2n g(3n+1)=4n+1 cycles 2024 OR 2025 OR 2026" (extended)
* "Simons Cycles and divergent trajectories for a class of permutation sequences journal"
* "Collatz original problem permutation no cycles period less than lower bound computation orbit of 8 iterations 10^400"
* "Simons On the (non-)existence of m-cycles for generalized Syracuse sequences Acta Arithmetica 131 abstract"
* "Khinchin Continued Fractions Theorem 16 Theorem 17 best approximation of the second kind"
* "amusical permutation Conway cycles nonexistence theorem linear forms logarithms bound number of cycles" (extended)
* zbMATH Open API queries: "Collatz permutation", "amusical permutation", "permutation sequences cycles divergent",
  "Collatz original permutation cycles", "original Collatz".
* Direct fetches: arXiv 2205.10582, math/0309224, math/0608208, 2111.02635, 1907.13302, 1909.00213,
  2201.00406, 1404.3054, 2601.15463 and math/0403046; the Annals BMS PDF; the IMPAN Simons 2008 PDF; OEIS entries.

Not accessible: Atkin 1966, Klamkin 1963, Shanks 1965 (SIAM Review, paywalled), Guy E17, Keller 1999,
Tavares 2013 (abstract blocked), Rhin 1987, the zbMATH web interface (403).

No prior statement of a classification by run count was found in these searches. That is the only
novelty claim made here.
