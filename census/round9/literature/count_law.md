# Literature and novelty check: the count law a few digits beyond the digit horizon

Round 9, literature lens. Referee/librarian report on one result. No file outside this one was edited.
Date of the searches: 29 Nov 2026.

## 1. What the repo claims (read first)

Sources read: `census/round5/microrange/README.md` (Theorems R, C, D, D', O2', with the transfer
file `actual_counts.md` read in part), `census/round5/fourier/README.md` (F1 to U', and its
section 7 "Literature"), `census/round6/countlaw_wide/README.md` and `THEORY.md` (R_G, F_G, P_G,
G1, G1', X, G2, U'_G), `census/round2/rewriting/split5_3_s27.md` (sections "Almost every octave
beyond its binary length" and "Cancellation from both ends of a passing word"),
`census/round4/lead/CONJECTURE.md` (Conjecture E).

The result, in its 3x+1 form (microrange Theorem D; countlaw_wide G1, G1'; `actual_counts.md`):

* T(x) = x/2 or (3x+1)/2. P(b) is the proportion of residues mod 2^b whose first b parities keep
  3^{A_i} >= 2^i at every step i <= b (coefficient-stopping-time survivors; P(b) = |R_b|/2^b).
* In-horizon identity: for b <= m, #{n < 2^m : τ(n) > b} = 2^m P(b) exactly (Terras periodicity).
* **Claim (Theorem D / G1).** Fix η > 0. For large M, for all m in [M, 2M) outside an exceptional set
  of size M^{1-η/3} (microrange) or M^{1-η/2} (G1), and for **every** b with
  m < b <= m + (c - η) log_2 m, one has N(2^m, b) = 2^m P(b)(1 + O(M^{-η/3})).
  The constant c is h0/2 >= 0.4715 in round 5 and H(log_3 2)/2 = 0.47498 in round 6 (h_* = h for
  single-state systems). For split5_3, c = 0.29034 (one-ended) and, in s27's own coding,
  c_* = H/2 + H_2/log_2 5 = 0.45992 (two-ended).
* G1' / `actual_counts.md` transfer this from the coefficient test to the actual stopping time
  σ(n) (T^i(n) < n) on octaves and, in `actual_counts.md`, on arbitrary intervals of length in
  [2^m, 2^{m+1}).
* Every-octave version (U', O2'): a fixed, non-vanishing relative error (e.g. 129/1057 at one digit
  past the horizon), for every b >= 16.
* Certified instances (Theorem C, C_G): exact bracketings at m = 100, 1000, 3000 and j <= 12.
* Generalisation (countlaw_wide): unit-multiplier p-adic table maps whose multipliers are powers of
  one integer g, under the checked conditions (F), (P); two-ended G2 conditional on a ballot
  hypothesis (B2), except split5_3 where it is proved in s27's coding.

What the proofs use from outside: Terras's periodicity identity; Fekete's lemma; Raney's cyclic lemma;
the method of types; Fourier inversion, Parseval and Cauchy–Schwarz on Z/2^K; the structure of
<3> (or <g>) in (Z/p^K)^* (lifting the exponent); Weyl equidistribution (D' only); Erdős–Turán
(two-ended theorems only); unique factorisation (Lemma X) or Matveev's lower bound for linear forms in
two logarithms (`actual_counts.md`, eq. (2)); Sanders's idempotent theorem (only for a negative remark
in s27).

The key structural point of the repo: for n < 2^m and b > m, the event τ(n) > b depends on parities of
T^{m+1}(n), ..., T^{b}(n), which are not functions of n mod 2^m. The repo controls them by writing
the contribution of each depth-d node as a count of an arithmetic progression {3^A t + B} in a fixed
2-adic set, bounding the discrepancy uniformly in the intercept B, and averaging over the multiplier
3^A as the octave m varies.

## 2. Searches run

Web searches (mathematical terms only):

1. `3x+1 stopping time distribution integers below 2^k more than k steps parity vectors beyond equidistribution` (extended)
2. `Terras 1976 "a stopping time problem on the positive integers" Acta Arithmetica coefficient stopping time density`
3. `Lagarias "The 3x+1 problem and its generalizations" pdf "coefficient stopping time conjecture" Theorem D entropy`
4. `Heppner 1978 "Eine Bemerkung zum Hasse-Syracuse-Algorithmus" Archiv der Mathematik statement`
5. `Collatz parity vectors of length greater than log_2 n distribution integers in [1,2^k] iterated beyond k steps equidistribution theorem` (extended)
6. `Collatz stopping time count integers n<2^m stopping time exceeds m+j "almost all" m Fourier exponential sum powers of 3 modulo 2^k` (extended)
7. `"stopping time" Collatz "beyond" "log_2 x" iterates integers up to x parity sequence not determined by residue rigorous result distribution`
8. `arXiv 2024 2025 Collatz "stopping time" distribution "natural density" uniform in k "k > log" rigorous Syracuse 2-adic survival set exponential sum` (extended)
9. `Inselmann "An approximation of the Collatz map and a lower bound for the average total stopping time" journal`
10. `3x+1 map distribution of T^k(n) modulo 2^j for n up to x when k exceeds log_2 x, equidistribution of later parities, rigorous` (extended)
11. `Hausdorff dimension 2-adic integers never stopping 3x+1 coefficient stopping time infinite entropy H(log_3 2) 0.9499`
12. `lattice paths staying below a line of irrational slope asymptotic count cycle lemma Nakamigawa Tokushige`
13. `Banderier Wallner lattice paths below a line of irrational slope asymptotics`

Documents downloaded and searched in full text (grep over pdftotext output):

* Lagarias, *The 3x+1 problem: an overview* (arXiv:2111.02635).
* Lagarias, *The 3x+1 problem and its generalizations* (1985), HTML edition on CECM, sections 2.1 to 2.6
  (formulas are images there; I read the prose and theorem frames).
* Lagarias, *The 3x+1 problem: an annotated bibliography (1963–1999)* (arXiv:math/0309224) and
  *II (2000–2009)* (arXiv:math/0608208): entries for Allouche, Everett, Garner, Heppner, Korec,
  Möller, Borovkov–Pfeifer, Kontorovich–Sinai, Sinai, Lagarias–Soundararajan, Applegate–Lagarias.
* Kontorovich–Lagarias, *Stochastic models for the 3x+1 and 5x+1 problems* (arXiv:0910.1944).
* Tao, *Almost all orbits of the Collatz map attain almost bounded values* (arXiv:1909.03562, v7).
* Inselmann, *An approximation of the Collatz map and a lower bound for the average total stopping
  time* (arXiv:2402.03276, v3), introduction and proof outline.
* Montgomery–Vaughan, *Multiplicative Number Theory II* (draft PDF linked from s27), Appendix F.
* Bugeaud–Mignotte–Siksek, Annals 2006 (Theorem 9.4, Matveev).
* OEIS A076227, A100982, A177789 (text format).

Abstract pages read: arXiv 1909.03562, 2402.03276, 2502.00948, 2603.11066, math/0509175, 1610.07092;
IOP page of Polli et al. 2024 (first 100k characters).

Not accessed: the original Terras 1976 and 1979 papers, Everett 1977, Allouche 1979, Heppner 1978,
Korec 1994, Möller 1978, Matthews–Watts 1984, Venturini 1992, Borovkov–Pfeifer 2000, Sinai 2003,
Applegate–Lagarias density-bound papers, Wirsching's LNM 1681. Their content below is taken from
Lagarias's survey and annotated bibliographies, and is marked accordingly.

## 3. Closest prior work, item by item

Verification marks: READ_SOURCE (I read the relevant part of the paper itself), READ_ABSTRACT (abstract
or a reliable secondary summary such as Lagarias's annotated bibliography or survey), FROM_SEARCH_SNIPPET.

### 3.1 Terras (1976, 1979) and Everett (1977): periodicity, density, coefficient stopping time

* R. Terras, *A stopping time problem on the positive integers*, Acta Arith. 30 (1976) 241–252,
  doi:10.4064/aa-30-3-241-252; *On the existence of a density*, Acta Arith. 35 (1979) 101–102.
* C. J. Everett, *Iteration of the number-theoretic function f(2n) = n, f(2n+1) = 3n+2*, Adv. Math.
  25 (1977) 42–45.

What they prove (via Lagarias 1985, Theorems A to E and H; READ_ABSTRACT, the survey's prose read
directly): the first k parities are periodic mod 2^k and induce a bijection of Z/2^k with {0,1}^k
(Lagarias Thm B); for fixed k the set {σ(n) <= k} has a natural density F(k) (Thm A), computed from
admissible parity vectors (Thm C); 1 - F(k) decays exponentially with rate η = 1 - H(θ), θ = 1/log_2 3,
and this rate "cannot be substantially improved" (Thm D); except possibly the least element of its class,
every n in the class of an admissible vector of length k has σ(n) = k (Thm E, effectively); for each k
there is an explicit bound above which σ(n) = τ(n) whenever τ(n) <= k (Thm H, Terras; used by Garner
1981 to verify the Coefficient Stopping Time Conjecture for τ(n) < 105,000). OEIS A076227 (read)
records that Terras's 1976 Theorem 1.14 is the "modified binomial recursion" for the survivor counts and
Corollary 1.16 expresses F(k) through them.

Overlap with the repo. This is exactly the in-horizon theory: N(X, b) = X P(b) whenever 2^b | X
(b <= log_2 X for X = 2^m), and the decay rate P(b) = 2^{-(1-H(λ))b + o(b)} (repo's h = H(λ) =
0.94996 for 3x+1) is Terras's/Lagarias's Theorem D with its converse. The repo's σ-versus-τ
transfer (Lemma X; `actual_counts.md` eq. (1)) is the same mechanism as Terras's Theorem H: a
drop of the coefficient below 1 forces an actual drop once n exceeds a bound governed by
min |1 - 2^j 3^{-a}|. Theorems A to E say nothing beyond the horizon. The reason is precise: for
n < 2^m < 2^b each n is the least element of its residue class mod 2^b, which is the one element that
Theorem E and Theorem C(b) leave out, and a fixed-k density statement gives no information about
n < 2^m when k > m.

### 3.2 Lagarias 1985 survey and the 2010 overview

* J. C. Lagarias, *The 3x+1 problem and its generalizations*, Amer. Math. Monthly 92 (1985) 3–23;
  reprinted with corrections in *The Ultimate Challenge* (AMS 2010) 31–55. HTML:
  https://www.cecm.sfu.ca/organics/papers/lagarias/paper/html/paper.html (READ_SOURCE for sections
  2.2 to 2.6, prose only, formulas are images).
* J. C. Lagarias, *The 3x+1 problem: an overview*, in *The Ultimate Challenge*, 3–29,
  arXiv:2111.02635 (READ_SOURCE, grep).

Proves/records Theorems A to J above, Theorem F (an upper bound of the form c x^{1-η} for the number
of n <= x with infinite stopping time; the exact display is an image, I read only its frame).
The Coefficient Stopping Time Conjecture is stated as open. The survey gives no result on stopping
times of n < X at depths beyond log_2 X. Overlap: background only.

### 3.3 Generalised (Hasse-class) maps: Möller, Heppner, Allouche, Matthews–Watts, Venturini

* H. Möller, Acta Arith. 34 (1978) 219–226; E. Heppner, *Eine Bemerkung zum Hasse-Syracuse-Algorithmus*,
  Arch. Math. 31 (1978) 317–320, doi:10.1007/BF01226454; J.-P. Allouche, *Sur la conjecture de
  "Syracuse-Kakutani-Collatz"*, Sém. Théorie des Nombres Bordeaux 1978–79, exposé 9; K. R. Matthews and
  A. M. Watts, Acta Arith. 43 (1984) 167–175; G. Venturini, Stud. Appl. Math. 86 (1992) 185–218.
  (All READ_ABSTRACT, via Lagarias's annotated bibliography I, arXiv:math/0309224.)

Heppner: for Hasse maps with m < d^{d/(d-1)}, with N = floor(log x / log d), #{n <= x : T^N(n) >=
n x^{-δ1}} = O(x^{1-δ2}). Allouche (Theorem 1): counts of n <= x with T^k(n)/n in an interval, for
k = floor(log x/(a log m)) with a > 1 fixed. Möller characterises the Hasse maps with finite stopping time
almost everywhere; Matthews–Watts and Venturini use Markov chains on residues.

Overlap. These are the prior generalisations of Terras's density theory to the kind of maps covered by
countlaw_wide G1. All of them work at depth at most about log_d x (Heppner exactly at the horizon,
Allouche strictly inside it), with power-saving errors for *typical* n, not with asymptotics for the
exponentially rare survivor set.

### 3.4 Korec (1994), Allouche, and Tao (2019/2022)

* I. Korec, *A density estimate for the 3x+1 problem*, Math. Slovaca 44 (1994) 85–89 (READ_ABSTRACT).
  Col_min(n) < n^β for almost all n, any β > log 3/log 4 = 0.7925, by Heppner's method. Allouche had
  β > 3/2 - log 3/log 2 = 0.869 (as recorded by Tao).
* T. Tao, *Almost all orbits of the Collatz map attain almost bounded values*, arXiv:1909.03562
  (v7, 16 Jul 2026), Forum Math. Pi 10 (2022), Paper No. e12 (READ_SOURCE: introduction,
  Heuristic 1.8, Propositions 1.9, 1.11, 1.14, 1.17).

Tao: Col_min(N) < f(N) for almost all N in logarithmic density, for any f -> ∞. Proposition 1.9: the
first n Syracuse valuations of N are close to i.i.d. Geom(2) in total variation provided N is nearly
uniform mod 2^{n'} with n' >= (2 + c0)n (an in-horizon statement; Heuristic 1.8 says "n much smaller
than log N"). Proposition 1.17: the characteristic function of the 3-adic Syracuse random variable
decays like n^{-A} uniformly in ξ coprime to 3. The repo's fourier README quotes this from memory;
the quotation is accurate.

Overlap. Tao goes far beyond log N steps for *typical* N (first passage below f(N)), by a 3-adic mixing
argument and logarithmic density. He does not count survivors of the coefficient test, and his
2-adic input is in-horizon. The repo's method (uniform-in-intercept progression discrepancy against a
2-adic survivor set, averaged over the multiplier 3^A across octaves) is different from Tao's 3-adic
renewal argument. The repo's fourier README already records that the uniform-in-ξ form of Tao's decay
is false for the survival-conditioned 2-adic variable in the range tested (evidence N2/N3); I found no
literature statement about that conditioned variable.

### 3.5 Inselmann (2024): approximation of T^k(m) far beyond log_2 m steps, natural density one

* M. Inselmann, *An approximation of the Collatz map and a lower bound for the average total stopping
  time*, arXiv:2402.03276 (v3, 13 Aug 2024). No journal reference found (READ_SOURCE: abstract,
  Theorem 1.1, proof outline in §1.2).

Theorem 1.1: for every ε > 0, the set of m with (√3/2)^k m^{1-ε} <= T^k(m) <= (√3/2)^k m^{1+ε} for all
0 <= k <= log_2 m/(1 - log_2 √3) (about 4.82 log_2 m, i.e. 2(log 4/3)^{-1} ln m) has natural density 1.
The introduction says Terras/Everett give this only for k <= log_2 m, which is "as far as we can get
using the uniform distribution of the parity sequence up to log_2 m". Corollary: T_min(m) <= m^ε for
almost all m (natural density), improving Korec. The proof uses "∗-dense" sets (complement O(N^{-D}))
and a lemma that ∗-density is preserved under m -> 3^k m + i and under T^{floor(log_2 m)}.

Overlap. This is the closest rigorous result that goes **beyond the horizon in the number of steps**.
But it is a statement about the bulk: an approximation to within a factor m^{±ε}, outside a set of
density O(N^{-D}) for some unspecified D > 0. The repo's survivors through b = m + O(log m) steps form a
set of density about X^{-(1-H)} = X^{-0.05}; they are atypical (about 0.63b odd steps instead of b/2) and
lie inside Inselmann's exceptional set. Inselmann's theorem therefore gives no asymptotic count of them.
Any external write-up of the repo's result must not say "first rigorous statement beyond log_2 x steps";
the correct novelty claim is narrower (section 4).

### 3.6 Kontorovich–Lagarias (2010) stochastic models; Borovkov–Pfeifer; Rawsthorne

* A. V. Kontorovich and J. C. Lagarias, *Stochastic models for the 3x+1 and 5x+1 problems and related
  problems*, in *The Ultimate Challenge* (AMS 2010) 131–188, arXiv:0910.1944 (READ_SOURCE, §§2.2, 3.1).
* K. Borovkov and D. Pfeifer, *Estimates for the Syracuse problem via a probabilistic model*, Theory
  Probab. Appl. 45 (2000) 300–310 (READ_ABSTRACT via bibliography II).

KL Theorem 2.2 and 3.1: the λ-stopping-time densities exist and equal the probabilities in the
multiplicative random-product model (Rawsthorne 1985; Borovkov–Pfeifer Theorem 3), at fixed k. KL state
that the exceptional pattern count is O(2^{0.94995k}), and remark that rigorous results allow λ to vary
slowly only "under the restriction that λ <= log_2 n" (the display is garbled in the text extraction; the
intended restriction is on the depth relative to log_2 n), and that for depths α log n with α > 1
"what is missing is a result saying that [the model] accurately matches the behavior of iteration".
Overlap: the repo's Haar predictor 2^m P(b) is exactly this model's prediction; KL (2010) record the
regime b > log_2 X as unproved.

### 3.7 Sinai, Kontorovich–Sinai, Lagarias–Soundararajan

* Ya. G. Sinai, *Statistical (3x+1) problem*, Comm. Pure Appl. Math. 56 (2003) 1016–1028;
  A. V. Kontorovich and Ya. G. Sinai, *Structure theorem for (d,g,h)-maps*, Bull. Braz. Math. Soc. 33
  (2002) 213–224; J. C. Lagarias and K. Soundararajan, *Benford's law for the 3x+1 function*,
  J. London Math. Soc. 74 (2006) 289–303, arXiv:math/0509175. (READ_ABSTRACT via bibliography II.)

Structure theorem: every path of m iterates corresponds to an exact arithmetic progression; Brownian
scaling as m -> ∞ after X -> ∞. Lagarias–Soundararajan: Benford's law for the first N iterates of
x0 <= X with X >= 2^N. All are in-horizon (fixed path length with the range of starts going to
infinity, or X >= 2^N). No overlap with b > log_2 X.

### 3.8 Rozier–Terracol (2025/2026)

* O. Rozier and C. Terracol, *Paradoxical behavior in Collatz sequences*, arXiv:2502.00948 (v5,
  17 May 2026), Discrete Math. 349 (2026) 115167 (READ_ABSTRACT).

Studies sequences that exceed their start after the coefficient has dropped (relation of σ and the
proportion of odd terms, Terras's conjecture). Already cited in `actual_counts.md` for the σ/τ discrepancy.
No count law beyond the horizon.

### 3.9 Numerical/statistical literature

* J. G. Polli, E. P. Raposo, G. M. Viswanathan, M. G. E. da Luz, *Stochastic-like characteristics of
  arithmetic dynamical systems: the Collatz hailstone sequences*, J. Phys. Complexity 5 (2024) 015011,
  doi:10.1088/2632-072X/ad271f (READ_ABSTRACT, partial text): proves "k-truncated" pseudo-randomness
  and presents numerical, explicitly non-rigorous evidence for pseudo-randomness "much beyond
  k-truncated". This supports the view that, as of 2024, the beyond-horizon regime had no rigorous count.
* E. Y. Chang, *Exploring Collatz dynamics with human-LLM collaboration*, arXiv:2603.11066 (v6,
  Apr 2026): abstract only; no stated count beyond the binary length; not reviewed further.

### 3.10 Survivor counts and ballot asymptotics (relevant to (B2) and Lemma M)

* OEIS A076227 ("Number of surviving Collatz residues mod 2^n": 1, 1, 1, 2, 3, 4, 8, 13, ..., 2114 at
  n = 16, 7495 at n = 18) is the repo's #surv(K) (it matches the `fourier` table: 2114, 7495, 27328,
  93222, 286581). OEIS A100982 (terminal words) carries a 2026 comment giving two-sided bounds
  (1/n) C(m_n - 1, n - 1) <= a(n) <= (1/n) C(m_n, n - 1) (rational-Catalan form), which is of the
  ballot order 2^{Hn} n^{-3/2} for the single-state 3x+1 automaton (READ_SOURCE for the OEIS text;
  the proof was not checked).
* Lattice paths below a line of rational slope: Banderier–Wallner, arXiv:1606.08412 (abstract only);
  the irrational-slope companion article was not found.

## 4. Verdict

**NEW (no prior statement found in the searches listed), built from known components.**

Known (not new):

* Everything at depth b <= log_2 X: the in-horizon identity, natural densities of stopping times, the
  survivor recursion and P(b) (Terras 1976; Everett 1977; Lagarias 1985 Thms A to C), the exponential
  rate 1 - H(log_3 2) and its sharpness (Lagarias 1985 Thm D), the generalised-map versions (Möller,
  Heppner, Allouche, Matthews–Watts, Venturini).
* The σ = τ transfer for n above an explicit bound (Terras's Theorem H; Garner 1981), of which Lemma X and
  `actual_counts.md` eq. (1) are versions with a Diophantine lower bound for |1 - 2^j 3^{-a}|.
* The value 0.94996 and the counts #surv(K) (OEIS A076227).
* Rigorous control of typical orbits far beyond log_2 n steps, with m^{±ε} accuracy, on sets of natural
  density one (Inselmann 2024) or logarithmic density one (Tao 2022). These are not counts of survivors.
* The Fourier tools: Erdős–Turán, Parseval, the B-free bound on progression counts, the structure of
  <3> mod 2^K.

New, as far as these searches show:

* An asymptotic, power-saving count of starts n < 2^m (or n in an octave, or, per `actual_counts.md`,
  in any interval of length in [2^m, 2^{m+1})) whose coefficient or actual stopping time exceeds b, at
  depths b strictly beyond log_2 X, uniformly for b <= log_2 X + c log_2 log_2 X, for all m outside a
  set of density zero (c up to H(log_3 2)/2 = 0.47498 one-ended for 3x+1).
* The mechanism: reduction to progressions {3^A t + B} uniform in the intercept B (Theorem R),
  averaged over the multiplier 3^A across octaves (Theorem D). I found no prior use of this mechanism
  for stopping-time counts.
* The every-octave bounded-error constants (U', O2'), the certified bracketings (Theorem C, C_G), the
  general table-map version G1, and the two-ended constant 0.45992 for split5_3.

The boundary, stated precisely: prior work controls the survivor count only for X a multiple of 2^b
(in-horizon), and controls typical orbits beyond the horizon only up to factors X^{±ε} outside sets of
density 1 - O(X^{-D}). The repo's theorem is the first statement I found that gives the survivor count
itself, a set of density about X^{-0.05}, beyond the horizon. It reaches only O(log log X) extra digits
and only almost every octave; Conjecture E (depth K log X) and an every-octave version with error
tending to 0 remain open, and nothing I found addresses them.

Caveat: Terras 1976, Everett 1977, Allouche 1979, Heppner 1978, Venturini 1992 and Wirsching's monograph
were not read in the original. A beyond-horizon count hidden in one of them is unlikely, since Lagarias's
survey, both annotated bibliographies, Kontorovich–Lagarias (2010) and Inselmann (2024) all describe the
known rigorous range as k <= log_2 n. It cannot be excluded.

## 5. External theorems the result depends on: status

| dependency | where used | status |
|---|---|---|
| Terras periodicity / bijection of parity vectors mod 2^k | everywhere | Terras 1976, Everett 1977; Lagarias 1985 Thm B. Published; the repo also proves it (check_exact). |
| P(b) decay rate 1 - H(log_3 2) | constants, Lemma M motivation | Lagarias 1985 Thm D (Terras). The repo's proofs use only the computed h0 or its own Raney/types argument, so they do not depend on it. |
| Fekete's lemma, Raney's cyclic lemma, method of types | Lemma M, P_G, h_* = h | Standard (Raney, Trans. AMS 94 (1960) 441–451; Csiszár–Körner). Not rechecked, uncontroversial. |
| Structure of <g> in (Z/p^K)^* (lifting the exponent) | Lemma F, F_G | Standard, and checked numerically in the repo for L <= 20. |
| Weyl equidistribution | D' only | Standard. |
| Erdős–Turán inequality | s27 two-ended theorem; G2 | Published (Erdős–Turán 1948). In the Montgomery–Vaughan *Multiplicative Number Theory II* draft linked from s27 it is **Theorem F.3**: |card{u_n ∈ I} - (β-α)N| <= N/(K+1) + 3 Σ_{k<=K} k^{-1}|Σ_n e(k u_n)|. The countlaw_wide form, with an absolute C, holds with C = 3. |
| Matveev's lower bound for linear forms in logarithms | `actual_counts.md` eq. (2) | Published (Izv. Math. 64 (2000)); the cited Bugeaud–Mignotte–Siksek, Ann. of Math. 163 (2006), Theorem 9.4 is indeed Matveev's estimate (checked). countlaw_wide Lemma X avoids it (uses only |g^A - p^E| >= 1). |
| Sanders, idempotent theorem | s27, limitation remark only | arXiv:1610.07092, published J. Fourier Anal. Appl. 26 (2020) no. 25. Not used in any positive theorem. |
| Tao's Prop. 1.17 | fourier README, context only | Forum Math. Pi 10 (2022) e12; the README's statement from memory matches Proposition 1.17. Not used in a proof. |

No positive theorem of the count law rests on an unpublished preprint.

## 6. Corrections the repo should make

1. **Wrong theorem number.** `round2/rewriting/split5_3_s27.md`, "Counting the ordinary octave": "The
   Erdős–Turán inequality, Montgomery and Vaughan, Theorem F.4". In the linked draft
   (personal.science.psu.edu/rcv4/571s25/montgomery-vaughanII.pdf) the Erdős–Turán inequality is
   **Theorem F.3**; F.4 is a lower bound for short arcs (Vaaler/Montgomery). Also say it is a draft of
   *Multiplicative Number Theory II*, or cite Erdős–Turán (1948) or Kuipers–Niederreiter directly.
2. **Tao citation.** `round5/fourier/README.md` §7 cites only arXiv:1909.03562 "from memory (not
   re-read)". It is published: Forum Math. Pi 10 (2022), e12. The quoted Proposition (uniform n^{-A} decay
   of the 3-adic Syracuse characteristic function for ξ coprime to 3) is Proposition 1.17 and is stated
   correctly.
3. **Credit Terras for the σ/τ transfer.** Lemma X (countlaw_wide THEORY §4) and `actual_counts.md` §1
   are the beyond-horizon form of Terras's Theorem H (Lagarias 1985 §2.5): above an explicit bound in n,
   coefficient stopping and actual stopping agree. Cite it, and add the one-line observation that
   Terras's Theorems C(b) and E exclude exactly the least element of each class mod 2^b, which is every
   n < 2^b. That is why in-horizon theory says nothing past the horizon.
4. **Credit the decay rate and counts.** Where `round5/microrange/README.md` (Lemma M) and
   `round4/lead/CONJECTURE.md` state P(b) = p^{-(1-h)b+o(b)} with h = H(λ) = 0.94996 for 3x+1, cite
   Lagarias 1985 Theorem D (Terras), including the converse (the rate cannot be improved). Cite OEIS
   A076227 for #surv(K).
5. **Prior generalisations.** countlaw_wide says "No literature search was done". It should cite
   Möller 1978, Heppner 1978, Allouche 1979, Matthews–Watts 1984 and Venturini 1992 as the in-horizon
   density theory for generalised maps that G1 extends past the horizon, and point to this report.
6. **Scope of novelty claims.** The repo's wording is already scoped ("in this census"; "every earlier
   density result in the census stops at depth m"). Any external version must mention Inselmann
   (arXiv:2402.03276, Theorem 1.1) and Tao (2022): both give rigorous beyond-log_2-n-steps results for
   *typical* orbits. The correct claim is "first asymptotic count of the (exponentially rare) stopping-
   time survivors beyond the horizon, in almost every octave". Kontorovich–Lagarias (2010, §3.1) can be
   cited for the statement that model agreement at depth α log n, α > 1, was unproved.
7. **Rozier–Terracol.** `actual_counts.md` cites arXiv:2502.00948; it is published, Discrete Math. 349
   (2026) 115167.
8. **(B2) context.** countlaw_wide calls the single-state ballot asymptotic "classical, quoted as known
   but not written out". For 3x+1 the terminal-word counts have explicit rational-Catalan two-sided bounds
   (OEIS A100982, 2026 comment; proof not checked here). Lattice-path asymptotics below lines of rational
   slope are in Duchon (2000) and Banderier–Wallner (arXiv:1606.08412). I found no published reference
   for the irrational-slope n^{-3/2} asymptotic. Cite these as leads, and keep (B2) labelled OPEN or
   EVIDENCE as now.
9. No result the repo calls OPEN was found solved: Conjecture E, the every-octave version with error
   tending to 0 (O2), the Coefficient Stopping Time Conjecture (still open per Rozier–Terracol 2026 and
   Winkler 2017–2026) and the minimal form M all remain open in the literature I saw. The microrange row
   "LB" (no explicit family beats σ(n) >= (log_2 3 - o(1)) log_2 n) was not checked; Applegate–Lagarias
   (2003) concerns total stopping time, not σ.

## 7. Worth a paper?

Yes, as a short note, with modest claims. Suggested title: "Stopping-time counts slightly beyond the binary
length for almost all dyadic ranges". Content: Theorem R (uniform in the intercept), Lemma F, Theorem D for
3x+d with c = H(log_3 2)/2, the transfer to actual stopping times on arbitrary intervals, the every-octave
constants U'/O2', and one certified table. The general table-map version and split5_3's two-ended constant
could go in a second section. Weaknesses a referee will raise: the gain is only O(log log X) digits, and
only almost every octave. The theorem should be presented as a first step past the horizon, with
Inselmann and Tao discussed as the bulk-orbit results, not as progress on Collatz.

## References (with URLs)

* R. Terras, Acta Arith. 30 (1976) 241–252. https://doi.org/10.4064/aa-30-3-241-252 ; Acta Arith. 35 (1979) 101–102.
* C. J. Everett, Adv. Math. 25 (1977) 42–45.
* J. C. Lagarias, Amer. Math. Monthly 92 (1985) 3–23. HTML: https://www.cecm.sfu.ca/organics/papers/lagarias/paper/html/paper.html (sections node4–node8).
* J. C. Lagarias, The 3x+1 problem: an overview, arXiv:2111.02635. https://arxiv.org/abs/2111.02635
* J. C. Lagarias, annotated bibliographies: https://arxiv.org/abs/math/0309224 , https://arxiv.org/abs/math/0608208
* A. V. Kontorovich, J. C. Lagarias, arXiv:0910.1944. https://arxiv.org/abs/0910.1944
* T. Tao, Forum Math. Pi 10 (2022) e12; arXiv:1909.03562. https://arxiv.org/abs/1909.03562
* M. Inselmann, arXiv:2402.03276. https://arxiv.org/abs/2402.03276
* I. Korec, Math. Slovaca 44 (1994) 85–89.
* E. Heppner, Arch. Math. 31 (1978) 317–320. https://doi.org/10.1007/BF01226454 (record: https://portal.mardi4nfdi.de/wiki/Publication:1246565)
* J.-P. Allouche, Sém. Théorie des Nombres de Bordeaux 1978–79, exposé 9.
* K. Borovkov, D. Pfeifer, Theory Probab. Appl. 45 (2000) 300–310.
* Ya. G. Sinai, Comm. Pure Appl. Math. 56 (2003) 1016–1028; A. V. Kontorovich, Ya. G. Sinai, Bull. Braz. Math. Soc. 33 (2002) 213–224.
* J. C. Lagarias, K. Soundararajan, J. London Math. Soc. 74 (2006) 289–303. https://arxiv.org/abs/math/0509175
* L. E. Garner, Proc. Amer. Math. Soc. 82 (1981) 19–22. https://doi.org/10.1090/S0002-9939-1981-0603593-2
* O. Rozier, C. Terracol, Discrete Math. 349 (2026) 115167; arXiv:2502.00948. https://arxiv.org/abs/2502.00948
* J. G. Polli et al., J. Phys. Complexity 5 (2024) 015011. https://iopscience.iop.org/article/10.1088/2632-072X/ad271f
* E. Y. Chang, arXiv:2603.11066. https://arxiv.org/abs/2603.11066
* H. L. Montgomery, R. C. Vaughan, Multiplicative Number Theory II (draft), App. F. https://personal.science.psu.edu/rcv4/571s25/montgomery-vaughanII.pdf
* Y. Bugeaud, M. Mignotte, S. Siksek, Ann. of Math. 163 (2006), Thm 9.4. https://samirsiksek.github.io/siksek.github.io/papers/fibannalsfinal.pdf
* T. Sanders, J. Fourier Anal. Appl. 26 (2020) no. 25; arXiv:1610.07092. https://arxiv.org/abs/1610.07092
* OEIS A076227, A100982, A177789. https://oeis.org/A076227 , https://oeis.org/A100982 , https://oeis.org/A177789
* C. Banderier, M. Wallner, arXiv:1606.08412. https://arxiv.org/abs/1606.08412
