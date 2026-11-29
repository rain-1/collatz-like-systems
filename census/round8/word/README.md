# Round 8, lens "word": the itinerary word of 8 and what could certify non-periodicity

T is Collatz's 1932 permutation, T(3q) = 2q, T(3q+1) = 4q+1, T(3q+2) = 4q+3. The forward word of
n is w_j = T^j(n) mod 3. The backward word is b_j = T^{-j}(n) mod 3 for j >= 1. Write
x_j = T^j(8) for every integer j, alpha = log2(4/3) = 2 - log2 3, c1 = log2(3/2) and
c2 = log2(4/3). Note that c1 + c2 = 1 and c1 c2 = 0.242781...

**Outcome: the orbit of 8 is still undecided.** It is still unknown whether the orbit is infinite.
Here is what this folder adds.

1. A new way to bound the period, other than iterating further. Call it the **phase-closure
   lemma**. Together with an exact distinctness check on 16,000,001 computed iterates, it shows
   that **if 8 is periodic, its period is at least 18,749,325**. This is PROVED: the finite part
   is checked exactly, and the scan was recomputed by a second code path (same lemma, same data;
   not an independent derivation). REFEREE1 reproduced the orbit with its own GMP generator and
   the scan with its own rigorous interval arithmetic. Iteration alone gives 16,000,001 here.
   *Context (added in revision):* the sibling folder `../cycle_equation` (Theorem C there)
   states L > 300,000,000 from a longer iteration; I did not recheck it. If it stands, the
   numerical value 18,749,325 is superseded and what remains of item 1 is the method.
   The lemma is tested on 168 positive rational cycles, on the cycles through 4 and 44, and on
   three rational shadows of 8. It never excludes a true period, and a mutated version is caught.
2. The forward and backward words of 8 to 8,000,000 letters each, and the two-sided segment of
   16,000,000 letters. Every statistic we computed matches an i.i.d. control word of the same
   length: complexity, repeats, squares, palindromes, runs, return times and compression. The
   forward control is uniform; the backward control has weights 1/2, 1/4, 1/4 (EVIDENCE).
3. One structural observation. Take the word of "leading binary digits 11" along the orbit of 8.
   On the whole computed range 0 <= j <= 8·10^6 it is **exactly** the mechanical (Sturmian) word
   of slope alpha with intercept gamma_+ := ε_N = 0.03578871383401722107550605... (a value at
   the end of the computed range, not a limit; see R12). This was COMPUTED,
   with stated floating-point margins. Control orbits behave the same way after a few initial
   positions, so this is the generic picture and not a certificate.
4. Several non-periodicity criteria, each PROVED as an implication. I also prove (R10, restated
   after REFEREE1) that no criterion of a stated finite, open form whose validity proof works for
   all positive rational orbits can certify escape. And I show that the "carry process" of the
   itinerary transducer on zero input is T itself, and that no finite letter-to-letter
   transducer computes Psi on the cylinders through 8. (The earlier phrase "no finite or simpler
   description" is withdrawn: "simpler" was rhetoric.)

This was refereed once (`REFEREE1.md`); the repairs are listed in the section "Revision after
REFEREE1" at the end. Labels: PROVED / COMPUTED (exact or margin-certified finite computation) /
EVIDENCE / OPEN.

**Facts quoted from earlier repo work** (used below under these names):

* **(N) normal form.** For x >= 2 with x ≡ c mod 3, c ∈ {0, 1, -1}, and k = v_3(x - c), one has
  T^j(x) = c + 2^{aj} 3^{k-j} m for j <= k (a = 1 if c = 0, else 2), and T^k(x) has a different
  centre. So orbits are sequences of runs. Stated and rechecked in `../cycle_equation` (Lemma N).
* **(S) residue words / Haar measure.** A word of length k is followed by exactly one residue
  class mod 3^k, and backward words of 2-adic weight E by one class mod 2^E (residue-word lemma of
  `../../results/perm_1932_s8.md`). The cylinder property of §3.1 is (S); it was re-checked here
  (`transducer.py`).
* **(P) two-logarithm bounds.** Lower bounds for linear forms in two logarithms exclude the
  "structured" inductive mechanisms (bounded numbers of runs, etc.), from `../../round7/orbit8`.
  That folder itself calls parts of this a sketch. (P) is used **only in remarks** below and in
  nothing labelled PROVED.

## Results

| # | statement | status | check |
|---|---|---|---|
| R1 | x_{-8·10^6}, ..., x_{8·10^6} are pairwise distinct. Hence a period L of 8 satisfies L > 16,000,000 | COMPUTED exactly (distinct (bit length, value mod 2^64) keys) | `windows.py` |
| R2 | **Phase-closure lemma** (§4): for any orbit segment y_0..y_M of rationals >= 1, dist(D(M), Z) <= M 2^{-V(M)}. Here D(M) = log2(y_M/y_0) + M log2 3 and V(M) = c2 log2 y_0 + c1 log2(y_M+1) - c1 c2 M | PROVED | `closure.py` (self-tests) |
| R3 | **If 8 is periodic then L >= 18,749,325.** Every M = L - 16·10^6 below 2,749,325 violates R2 | PROVED (R1 + R2 + exact 300-bit scan; a second-path float recomputation and REFEREE1's independent interval scan agree) | `closure.py`, `closure_indep.py`, `referee1_check.py` |
| R4 | R2 never excludes the true period of a positive rational cycle with all heights >= 1. Tested on 168 cycles of length <= 8, on the 4- and 44-cycles and on shadows of 8 of periods 183, 16689 and 24663: 73,283 (cycle, split) tests, 30,912 of them with the lemma not silent. Dropping the error term is detected (22,913 failures) | COMPUTED | `closure.py`, `closure.py --mutate` |
| R5 | Orbit finite ⇔ forward word purely periodic ⇔ forward word eventually periodic ⇔ run sequence eventually periodic ⇔ backward word eventually periodic | PROVED (§3.1) | `transducer.py` (a) |
| R6 | Transducer: T^j(n) = A_j + 2^{E_j}(n div 3^j) with A_j = T^j(n mod 3^j). On zero input the state evolves by A ↦ T(A). All states along 8 are distinct, so no finite transducer realises Psi near 8 | PROVED (§2) | `transducer.py` (b) |
| R7 | Explicit expansions: 8 = -Σ_i s(w_i) 3^i 2^{-E_{i+1}} in Z_3 and 8 = Σ_{i>=1} s(b_i) 2^{F_{i-1}} 3^{-i} in Z_2 (F_i = backward weights; renamed from A_i in revision) | PROVED; COMPUTED mod 3^20000 and mod 2^{F_20000} | `transducer.py` (c),(d),(f) |
| R8 | T(-n) = -T(n), so negative integers are a mirror image and give no new test | PROVED (one line) | `transducer.py` (e) |
| R9 | Criteria (§3): periodic with period L ⇒ every run has length k <= 1.96 + 0.1532 L (constant corrected in revision: crossing constant 3.0994, not 3.11); ε_j drifts by exactly L log2 3 - E ≠ 0 per period; the 11-word is not mechanical; prefix return times ρ(k) <= L; complexity p(n) <= L | PROVED | `phases.py` (drift on the 4- and 44-cycles; R9 constant) |
| R10 | (**Restated after REFEREE1**; the old wording "every criterion that depends on finitely many letters, bits or heights" was FALSE, e.g. "x_0 = 8".) A criterion C that depends only on letters and residues mod a fixed modulus at finitely many times, on finitely many leading bits, and on heights at those times only through open conditions, and that holds at 8, also holds at some periodic positive rational point. So no such C with a proof of "C ⇒ not periodic" valid for all positive rational orbits can certify escape | PROVED, from the approximation theorem of `../../results/perm_1932_s8.md` (quoted, not re-proved) | — |
| R11 | No potential Φ(x) = log2 x + g(x mod m), for any m, is nondecreasing along all large orbits | PROVED (§2.3) | — |
| R12 | ε_j is constant to 2^{-100} on the computed range: forward \|ε_j - ε_N\| < 2^{-100} for 1194 <= j <= N, backward for 1269 <= j <= N. gamma_+ := ε_N = 0.0357887138340172210755..., gamma_- := ε_{-N} = -0.0151173192036689437887... (values at ±N, **not limits**: if 8 is periodic, ε drifts linearly and has no limit) | COMPUTED (rigorous tail bound) | `phases.py` |
| R13 | The 11-word of x_0..x_{8·10^6} equals the mechanical word [frac(gamma_+ + j alpha) >= 1 - alpha] at every position. Separately, ⌊log2 x_j⌋ = ⌊3 + gamma_+ + E_j - j log2 3⌋ for all 0 <= j <= 8·10^6 (formula corrected in revision: ⌊log2 x_j⌋ = bit length - 1, not bit length). The 4-bit prefixes equal the rotation coding except at j = 1, 2, 3, 4. Backward: the 11-word differs only at j = 0, 1, and the 4-bit coding only at j = 0, 1, 2, 88 | COMPUTED (margin 2.9e-9 against errors < 1e-11 for j >= 600; double precision below, except the corrected ⌊log2 x_j⌋ formula, which is checked exactly for j < 2000) | `phases.py` |
| R14 | Word statistics of the 8M-letter words and the 16M two-sided segment (table in §1) | COMPUTED exactly; their likeness to random is EVIDENCE | `check_words.py`, `wordstats.c` |
| R15 | Escape of 8; any bound on the period beyond R3 | OPEN | — |

`python3 check_all.py` (numpy venv: `/home/riv/Code/collatz/census/round4/wpotential/.venv/bin/python check_all.py`)
compiles the C programs, creates the data if missing (`./gen 8 8000000 data/s8`, about 3
minutes), and runs every check. It exits 0. Each script can fail: each asserts specific values,
and two scripts contain mutation tests.

## 1. The words as words (COMPUTED; interpretation EVIDENCE)

`gen.c` (GMP) iterates T and T^{-1} from 8 for 8·10^6 steps each. The endpoints have 651,931 and
678,566 bits. It checks T^{-1}T = id every 4096 steps, and `windows.py` re-checks the first 2000
steps in Python. `wordstats.c` builds a suffix array, an LCP array and a Z-array, and runs
Manacher's algorithm. `check_words.py` re-derives p(n) for n <= 13 and the longest repeat by an
independent numpy computation.

| statistic | forward word of 8 | i.i.d. uniform control | backward word of 8 | i.i.d. (1/2,1/4,1/4) control | two-sided segment (16M) |
|---|---|---|---|---|---|
| letter counts | 2668373 / 2664793 / 2666834 | 2667191 / 2665988 / 2666821 | 3998863 / 1999486 / 2001651 | 3999162 / 1998063 / 2002775 | — |
| p(11), p(12), p(13) | 177147, **531440**, 1583830 | 177147, 531441, 1583872 | 176578, 506869, 1271605 | 176593, 506759, 1271537 | 177147, 531441, 1592224 |
| max p(n) | 7,999,972 (n = 28) | 7,999,972 | 7,999,969 | 7,999,965 | 15,999,969 |
| longest repeated factor | 28 (at 5116188 and 6588673) | 28 | 31 (at 112502 and 7717963) | 35 | 31 |
| longest square (period) | 15 | 16 | 16 | 18 | 16 |
| largest exponent | 8, (02)^8 | 8.5 | 11, (0)^22 | 10 | 11 |
| longest palindrome | 35 | 31 | 33 | 37 | 35 |
| longest run (k_i) | 16 (letter 2, centre -1, at 3936481) | 16 | 22 (letter 0) | 20 | 22 |
| prefix return ρ(k), k = 10..13 | 11648, 354598, 354598, 568756 | 14251, 86181, 111662, 449859 | (ρ(17) = 6263548) | — | — |
| xz / bzip2 / zstd, bits per letter | 1.60015 / 1.59478 / 1.60005 | 1.60015 / 1.59462 / 1.60005 | 1.52294 / 1.57189 / 1.50134 | 1.52290 / 1.57173 / 1.50135 | — |

The entropies are log2 3 = 1.58496 forward and 1.5 backward. The run histogram of the forward word
(3554608, 1185095, 395749, 131282, ...) is geometric with ratio 1/3. The six transitions between
centres are equally frequent, as the normal form (N) predicts. The forward word misses exactly one
factor of length 12, namely 022110200022. A uniform word of this length misses at least one such
factor with probability about 15%. Interpretation of the repeats, by the cylinder property (§3.1):
x_{5116188} ≡ x_{6588673} mod 3^28, and no pair i < j with j <= 8·10^6 - 29 has x_i ≡ x_j mod 3^29. (Revision: the earlier "nothing better holds among the forward 8M iterates" overstated this. For j > 8·10^6 - 29 the 29 letters needed to read x_j mod 3^29 are not in the word file, and such pairs were not examined.) The
longest backward repeat means x_{-112502} and x_{-7717963} agree modulo 2^E, where E >= 31 is the
2-adic weight of their common 31 backward letters.

**Leading digits as the coding of a skew product (§R12, R13).** Let
log2 x_j = 3 + E_j - j log2 3 + ε_j, where E_j = Σ_{i<j} a(w_i), a(0) = 1 and a(1) = a(2) = 2.
Then ε_j = Σ_{i<j} η_i, with η_i = log2(1 + s_i/(4 x_i)) on rises (s = ∓1) and η_i = 0 on falls.
So θ_j = frac(log2 x_j) = frac(ε_j + j alpha), and the leading digits are the rotation by alpha
coded with the perturbation ε_j. This is exactly the skew product (θ, x) ↦ (θ + alpha + η(x), T(x)).
The rounding along 8 is small: Σ|η| = 0.2499 forward and 0.0973 backward. The tail after j is at
most Σ_{i>=j} 2^{1-bitlen(x_i)}/(3 ln 2) (rigorous, since |log2(1 ± 1/(4x))| <= 1/(3x ln 2)), and it
is below 2^{-100} after about 1200 steps. The 11-word coincides with the mechanical word of
intercept gamma_+ on the whole range. Also ⌊log2 x_j⌋ (= bit length of x_j minus 1) equals
⌊3 + gamma_+ + E_j - j log2 3⌋ for every 0 <= j <= 8·10^6, and backward
⌊log2 x_{-j}⌋ = ⌊3 + gamma_- - E'_j + j log2 3⌋ for 1 <= j <= 8·10^6 (fails at j = 0). COMPUTED:
exactly for j < 2000, with the rotation phase and margin 2.9e-9 beyond (`phases.py`).
(Revision: the earlier text said "the binary length of x_j equals ⌊...⌋"; that is off by one at
every j, e.g. 8 has bit length 4 and the formula gives 3. `phases.py` now confirms that the old
form fails at every checked j and the corrected one at none.) Controls: the orbit of 16 (which contains
14) and the orbit of 64 behave the same way, with 0 to 2 early mismatches (`out/phases_controls.txt`).

**Continued fractions.** alpha = [0; 2, 2, 2, 3, 1, 5, 2, 23, 2, 2, 1, 1, 55, ...]. Its convergent
denominators are 1, 2, 5, 12, 41, 53, 306, 665, 15601, ... The four known cycles have periods
1, 2, 5, 12, which are the first four denominators. This is an observation only; the rest of this
folder does not use it.

## 2. The itinerary map Psi as a transducer

### 2.1 The transducer (PROVED)

Read the ternary digits d_0, d_1, ... of n (least significant first). Let r_j = n mod 3^j,
A_j = T^j(r_j) (an integer; A_0 = 0) and E_j = Σ_{i<j} a(w_i). **Claim:**
T^j(n) = A_j + 2^{E_j} (n div 3^j). Hence w_j = (A_j + 2^{E_j} d_j) mod 3, A_{j+1} = T(A_j + 2^{E_j} d_j)
and E_{j+1} = E_j + a(w_j).

*Proof.* T^j acts on the class r_j + 3^j Z (one word of length j, by the cylinder property) as
y ↦ (2^{E_j} y + S_j)/3^j. Evaluating at y = r_j + 3^j t gives A_j + 2^{E_j} t. The next letter
reads (A_j + 2^{E_j} t) mod 3 = (A_j + 2^{E_j} d_j) mod 3. Applying T to A_j + 2^{E_j} d_j + 3·2^{E_j} t'
gives T(A_j + 2^{E_j} d_j) + 2^{E_j + a} t', by the same affine form of T on a residue class. ∎

For each state the digit map d ↦ letter is a bijection of {0,1,2}, because 2^E is a unit mod 3.
So Psi is a measure-preserving isometry of Z_3 that permutes the digits place by place with
unbounded memory.

**Zero input = T.** For n = 8 = 22 (base 3) the state after two digits is (T^2(8), E_2) = (15, 4).
From then on every digit is 0, so A_{j+1} = T(A_j): the "carry process" is the orbit of 8 itself.

**No finite description.** Two states (A, E) and (A', E') have the same output function
t ↦ Psi(A + 2^E t) on Z_3 only if A = A' (take t = 0) and 2^E = 2^{E'} (take t = 1). This uses
injectivity of Psi. Along the input 8 the E_j strictly increase. So the states are pairwise
inequivalent, and no transducer with finitely many states, nor any quotient of this one, computes
Psi on the cylinders through 8. Whether some cleverer finite presentation exists for the set
{T^j(8)} is exactly the automatic-separator question of `../../round7/rigidity`. It is answered
negatively there for bases 2^x 3^y, modulo Konieczny's arXiv Theorem B.

### 2.2 Explicit expansions (PROVED; COMPUTED)

Write 3x_{i+1} = 2^{a_i} x_i + s_i with s(0) = 0, s(1) = -1, s(2) = +1. Unrolling forward gives
x_0 = -Σ_{i<n} s_i 3^i 2^{-E_{i+1}} + 3^n x_n 2^{-E_n}. The last term tends to 0 in Z_3, so
**8 = -Σ_i s(w_i) 3^i 2^{-E_{i+1}} in Z_3.** Unrolling backward,
x_0 = Σ_{i=1}^{n} s(b_i) 2^{F_{i-1}} 3^{-i} + 2^{F_n} x_{-n} 3^{-n} with F_i = Σ_{l<=i} a(b_l), so
**8 = Σ_{i>=1} s(b_i) 2^{F_{i-1}} 3^{-i} in Z_2.** (Revision: these backward weights were called
A_i before, which clashed with the transducer states A_j of §2.1; renamed F_i.) Both identities are checked against the computed
words, modulo 3^20000 and modulo 2^{F_20000}. Swapping s(1) and s(2) makes the check fail. Both
identities hold whatever the orbit does: the 3-adic series always sums to 8, and so does the
2-adic one. If the forward word is purely periodic with period L, the 3-adic series is a
geometric series with ratio 3^L 2^{-E_L} and its sum is the rational fixed point of the word's
affine map; this is only R5 again. (Revision: the earlier sentence "8 is periodic iff the two
series have the same rational sum" was muddled, since both sums are always 8, and it is
withdrawn.)

### 2.3 Potentials (PROVED no-go; EVIDENCE for the numerics)

Take any modulus m = 2^e 3^k u and any g: Z/m → R. Let x ≡ 0 mod 3m, x large. Then T(x) = 2x/3
≡ 0 mod m, so Φ(T x) - Φ(x) = log2(2/3) < 0 for Φ(x) = log2 x + g(x mod m). So no potential
"log plus a residue correction" is monotone along all large orbits. Any Lyapunov argument has to
read unboundedly many digits. This is consistent with the polynomial analogue
`../../round7/poly1932`, where the degree itself is the potential.

Numerical tests along 8 (`potentials.py`, `out/potentials.txt`):

* P1 = log2 x_j - μ j with μ = (1/3) log2(32/27) = 0.081704. It is a centred walk: final value
  -1703 = -0.60 √N, minimum -2473. The backward analogue behaves the same way.
* P2 = ε_j converges (R12). The bounded-ε criterion of §3 holds on the whole range.
* P3 = future minimum within the horizon. There are 1,890,065 forward cut points (x_c below every
  later computed value), with mean gap 4.2 and largest gap 579. The largest drawdown is 17.8 bits
  forward and 18.6 backward.
* P4 = distinct kernels. All 5,331,627 rising inputs have distinct odd parts except one pair
  (lower bound from 64-bit keys). This is far above the necessary linear rate 0.2516 per step.

None of these is a candidate for a proof: P1 is not monotone; P2 and P3 are bounded or monotone
only by construction or on a finite range, and rational shadows mimic them (R10).

## 3. Non-periodicity criteria

### 3.1 Words versus orbits (PROVED)

*Cylinder property.* A word of length k is followed by exactly one class mod 3^k (facts (S), and
the residue-word lemma of `perm_1932_s8.md`). So the first k letters of the words of n and n'
agree iff n ≡ n' (mod 3^k), and Psi is an isometry of Z_3. The same holds 2-adically for backward
words, with weight 2^{E}.

*R5.* If the forward word of n > 0 is eventually periodic, σ^p w = σ^{p+L} w, then
Psi(T^p n) = Psi(T^{p+L} n). By injectivity T^p n = T^{p+L} n. Since T is a bijection of the
positive integers, n lies on that cycle and the word is purely periodic. The runs (c_i, k_i) are the
run-length encoding of w (centre c ≡ letter). A word that is eventually constant would make some
T^p n equal to 0, 1 or -1, which happens only for n = 1. So the run sequence is eventually periodic
iff w is. The backward word determines n 2-adically, and the same argument applies.

### 3.2 Implications that hold (PROVED)

Suppose 8 lies on a cycle of period L.

* **Runs.** Every height satisfies x_p + 1 <= 9 (4/3)^p and x_p <= 8 (3/2)^{L-p}. This uses
  x' + 1 <= (4/3)(x+1) and T^{-1}(y) <= 3y/2. So max x_p <= max_p min(9 (4/3)^p, 8 (3/2)^{L-p})
  = 2^{K + c1 c2 L}, where the two curves cross and K = c1 log2 9 + 3 c2 = 3.0994. (Revision: this
  read 2^{3.11 + c1 c2 L}, which only gives k <= 1.963 + 0.1532 L.) So 3^k <= x + 1 <=
  2^{K + c1 c2 L} + 1, and for integer k this gives k <= 1.96 + 0.1532 L for every L >= 1: for
  L <= 10^5 by comparing integer parts (`phases.py`, floating point), and for larger L because
  K/log2 3 = 1.9555 and c1 c2/log2 3 = 0.153178, with the "+1" negligible. A run of length k at
  x needs x ≡ c mod 3^k with x ≠ c, hence x >= 3^k - 1. Therefore **k <= 1.96 + 0.1532 L**, and
  unbounded runs imply escape. Observed: maximal run 16 in 5.33·10^6 runs. A cycle would then need
  L >= 92, which is weaker than iteration.
* **Phase defect.** ε_{j+L} - ε_j = L log2 3 - E_L. This is nonzero because 3^L ≠ 2^{E_L}. So ε
  is unbounded (linear drift), and **bounded ε implies escape**. On the 4-cycle the drift per period
  is -0.0751875, and on the 44-cycle 0.0195500; `phases.py` checks both to 60 digits.
  Conversely, escape together with Σ 1/x_j < ∞ implies that ε converges.
* **Mechanical 11-word.** A periodic 11-word is not a mechanical word of irrational slope. So **if
  the 11-word of 8 is eventually mechanical with slope alpha, 8 escapes.** By R13 this holds on the
  whole computed range.
* **Returns and complexity.** ρ(k) := min{t >= 1 : x_t ≡ 8 mod 3^k} <= L, and p(n) <= L for the
  two-sided word. Conversely, escape implies ρ(k) → ∞, since each x_t ≠ 8 is ≢ 8 modulo a
  sufficiently high power of 3. Data: ρ(13) = 568756, with no recurrence of the length-14 prefix
  before 8·10^6. The two-sided complexity gives L >= 15,999,969, slightly weaker than R1.

### 3.3 What finite data cannot certify (R10, restated after REFEREE1)

*Quoted theorem* (approximation theorem of `../../results/perm_1932_s8.md`; I did not re-prove
it). For any B, F >= 0, any modulus M >= 1 and any ε > 0 there is a nonintegral positive rational
**periodic** point y, with denominator coprime to 6M and whole cycle strictly above 8, such that
for all -B <= j <= F: 0 < T^j y - T^j 8 < ε and T^j y ≡ T^j 8 (mod M) (congruence via inverting
the denominator mod M).

**R10 (PROVED from the quoted theorem).** Call a criterion C *finite-open* if, for some B, F and
M, whether an orbit point z satisfies C depends only on (i) the residues of T^j z mod M (in
particular the letters) for -B <= j <= F, (ii) finitely many leading binary digits of those
T^j z, and (iii) the real values T^j z through a condition that is open in R^{B+F+1}. If such a C
holds at 8, it holds at some periodic positive rational point y. *Proof.* (i) is preserved by the
congruence. (ii) is preserved because the approximation is from above: each T^j 8 lies in a
half-open dyadic interval [b 2^e, (b+1) 2^e) and strictly below its right end, so
T^j y ∈ (T^j 8, T^j 8 + ε) lies in the same interval once ε < (b+1) 2^e - T^j 8. (iii) holds for ε small by openness. ∎ Consequently no
finite-open C whose proof of "C ⇒ not periodic" is valid for all positive rational orbits can
certify that 8 escapes. In particular the letters, the 11-word, the runs and ε (up to ε) on any
finite segment are reproduced by a periodic shadow, which then fails every criterion of §3.2
outside the segment; in its contracting block (heights near 10) the ε-drift L log2 3 - E is paid
back.

*Withdrawn (WRONG as stated).* The earlier formulation "every criterion that depends on
finitely many letters, bits or heights is also satisfied by some periodic rational shadow" is
false: "x_0 = 8" depends on one height, holds at 8, holds at no shadow, and certifies escape iff
8 escapes. A criterion that uses integrality, or an exact (closed) height condition, is outside
R10.

*Remark (heuristic, not proved).* The earlier claim that a certificate "must use integrality at
infinitely many times" is downgraded to a remark: integrality at one time already gives it at all
times, so as a statement it has no clear content. What I mean heuristically is that a hypothesis
such as "runs are unbounded" or "ε stays bounded" would need an inductive mechanism of the form
"a configuration at time t forces a larger one later". In the polynomial analogue that mechanism
is Frobenius. For integers the structured form is excluded by fact (P), which is itself partly a
sketch (see the facts list at the top); this remark is not used in any PROVED item.

## 4. The phase-closure lemma and the bound L >= 18,749,325

**Lemma (PROVED).** Let y_0, ..., y_M be consecutive points of a T-orbit of rationals with every
y_q >= 1 (positive integers in particular). Define D(M) = log2(y_M/y_0) + M log2 3 and
V(M) = c2 log2 y_0 + c1 log2(y_M + 1) - c1 c2 M. If V(M) >= 1, then dist(D(M), Z) <= M 2^{-V(M)}.

*Proof.* Each step is 3y_{q+1} = 2^{a_q} y_q + s_q. So log2 y_{q+1} = log2 y_q + a_q - log2 3 + η_q,
with η_q = log2(1 + s_q/(4y_q)) on rises and 0 on falls. Summing, D(M) = E + Σ_q η_q, where E is
an integer. So dist(D(M), Z) <= Σ|η_q|. Heights: a fall multiplies by 2/3, and a rise
(4y ∓ 1)/3 >= y for y >= 1. Hence y_q >= (2/3)^q y_0. Also y' + 1 <= (4/3)(y + 1) for every step,
hence y_q + 1 >= (3/4)^{M-q}(y_M + 1). For real q,
max(log2 y_0 - c1 q, log2(y_M + 1) - c2 (M - q)) >= V(M), with equality where the two lines cross
(c1 + c2 = 1). So y_q >= 2^{V} - 1 >= 2^{V-1}. Then
|η_q| <= 1/((4y_q - 1) ln 2) <= 1/(3 y_q ln 2) <= 0.962 · 2^{-V}. Summing over the M steps gives the
bound. ∎

The identity behind it is a phase condition. With gamma_± := ε_{±N} (the values at the ends of
the computed windows; they are not limits, see R12),
D(M) ≡ (gamma_- - gamma_+) - L alpha (mod 1) up to the rounding inside the two windows. So **a
cycle can close quickly only at a length L with L alpha ≈ gamma_- - gamma_+ (mod 1). Otherwise its
unseen part must dip to small heights, and a dip costs many steps.**

**Application (PROVED).** Suppose 8 has period L. By R1, L > 2N with N = 8·10^6, so the cycle has
a middle part of M = L - 2N >= 1 steps from X_f = x_N to X_b = x_{-N} = x_{L-N}. By the lemma, M is
impossible whenever dist(D(M), Z) > M 2^{-V(M)}. Here V(M) = 667,511.07 - 0.242781 M. `closure.py`
evaluates every M with V(M) >= 3. It uses 300-bit fixed point; log2 comes from Decimal ln at 140
digits on the exact endpoints. A margin of 2^{40} units (2^{-260}) is kept, and V is reduced by
10^{-6}. **Every M < 2,749,325 is excluded**, so L >= 16,000,000 + 2,749,325 = 18,749,325. Up to
the end of the scan (M = 2,749,420) only 86 values are not excluded, all within 100 of the
threshold. `closure_indep.py` recomputes the scan by a second code path (same lemma, same gen.c
data, so not an independent derivation) and finds the same threshold and the same count of 86.
That route uses numpy, the 53-bit top digits from the meta files, and a convergent of log2 3
certified by atanh series. REFEREE1's `referee1_check.py` gives a genuinely independent rigorous
interval scan with the same threshold and count. The smallest distance over the excluded range is
**1.652·10^{-8}** (at M = 336,290), far above all error terms; `closure.py` now computes it in
300-bit fixed point, and `closure_indep.py` agrees to 4 digits. (Revision: the README quoted
1.66·10^{-8}, taken from `closure_indep.py` when it still read the fractional part of D from
doubles of size 6.5·10^5, accurate only to about 2·10^{-10}. That script now keeps the integer
bit lengths separate. The old value was inside its 10^{-9} margin, so the threshold was never
affected.)

**Tests that the argument does not prove too much (R4).** The same lemma would have to exclude the
true period of any cycle whose windows we computed. `closure.py` therefore runs it on:

* every positive rational cycle of length <= 8 with all heights >= 1. These are 168 cycles of the
  sibling maps T_D on (1/D)Z, for various D coprime to 6. Every rotation and every window split is
  tried;
* the integer cycles through 4 and 44;
* the 183-shadow of `perm_1932_s8.md`, and two shadows built by that construction. Those two follow
  the first 400 and 1500 branches of 8, have periods 16689 and 24663, and their minima lie in
  (8, 8.0003).

Result: 73,283 tests, 30,912 with V >= 1 (the lemma is not silent), and the true M was never
excluded. With the error term removed (`--mutate`), 22,913 true periods are "excluded", so the
tests can fail. Negative integers give nothing new by R8.

**What this is worth.** The lemma turns 2N computed steps into a bound of about 2.34 N. In general
M* ≈ V(0)/0.2428, and V(0) ≈ 0.083 N bits. Getting from 16M to 18.75M by iteration would need
about 1.4M more steps in each direction. So the gain is real but modest. The lemma uses integrality
only through "heights >= 1".

## Where each attempt stalled

* **Beyond M*.** For M > 2.75·10^6 the middle may dip to heights around 1/dist(D(M), Z). A dip to
  height y costs at least (log2 X_f - log2 y)/c1 + (log2 X_b - log2 y)/c2 steps. Past M* the
  lemma is silent. To continue, one has to know that the integers y <= Y lying outside both windows
  are not on the orbit of 8. Each such y needs its own windows, and the closure lemma then applies
  to the two halves. Y grows like the inverse of the smallest dist in the range, so this is
  iteration with extra bookkeeping. It is not a proof strategy for all L.
* **Criteria of §3.2.** By R10 none of them can be verified from finite-open data. I found no
  inductive mechanism for unbounded runs, bounded ε or mechanical 11-word. The polynomial mechanism
  is excluded for integers by fact (P) (quoted; partly a sketch in its source; a remark only).
* **Transducer.** The zero-input evolution is T itself (§2.1), so the carry process adds no
  information. Its states never repeat.
* **Word statistics** separate nothing: they match i.i.d. controls (§1), and shadows reproduce any
  finite prefix.

## Honest limits

* R3 depends on R1. R1 rests on one GMP run, cross-checked with an inverse check every 4096 steps,
  an independent Python recomputation of the first 2000 steps, and endpoint agreement.
* R13 is a floating-point computation. Margins are stated for j >= ~600; below that it uses double
  precision on exact 60-bit tops. It is labelled COMPUTED, not PROVED.
* The shadow theorem (R10) and facts (N), (S), (P) are quoted from earlier repo work. Only (N)/(S)
  were re-checked here: the cylinder property and the transducer recursion.
* The convergent-denominator remark is an observation. Novelty of the closure lemma was not
  checked against the literature; it is elementary.

## Files

* `gen.c`: forward and backward words and per-step metadata (GMP). Output goes to `data/`, about
  360 MB; `check_all.py` regenerates it only if `data/s8.end` is missing.
* `wordstats.c`: suffix array, complexity, repeats, Z-returns, squares, palindromes, recurrence
  and runs.
* `windows.py` (R1), `check_words.py` (R14), `transducer.py` (R5–R8), `phases.py` (R9, R12, R13;
  `python phases.py s16 16` for controls), `closure.py` (R2–R4), `closure_indep.py` (R3
  second-path recomputation), `referee1_check.py` (the referee's independent checks), `potentials.py` (§2.3 numerics), `missing.py`, `compress.py`, `check_all.py`.
* `out/`: outputs of all runs (stats tables, phases, closure, potentials, controls).

## Revision after REFEREE1

REFEREE1 confirmed R1, R2, R3, R4, R5, R6, R7, R8, R11, R14 (sample) and R15, and asked for
textual fixes. Every item, and what was done:

| referee item | kind | action | status now |
|---|---|---|---|
| R10 "finitely many letters, bits or heights" is false ("x_0 = 8") | WRONG as stated | Old wording withdrawn explicitly in §3.3 and the table. Restated as R10 for *finite-open* criteria (residues mod M, finitely many leading bits, open height conditions) whose validity proof covers all positive rational orbits, with a proof from the quoted approximation theorem (one-sided approximation keeps leading bits) | PROVED (theorem of `perm_1932_s8.md` quoted, not re-proved) |
| "must use integrality at infinitely many times" | not proved | Downgraded to a heuristic remark, with the referee's objection stated (integrality at one time gives it at all times) | remark, no status |
| §1 "binary length of x_j = ⌊3 + γ+ + E_j - j log2 3⌋" off by one | WRONG | Corrected to ⌊log2 x_j⌋ = bit length - 1. `phases.py` now checks the corrected form exactly for j < 2000 and by phase with margin beyond: 0 mismatches forward on 0..8·10^6; backward it fails only at j = 0. It also confirms the old form fails at every j >= 496 | COMPUTED |
| R9 displayed constant 2^{3.11 + c1c2 L} gives only k <= 1.963 + 0.1532 L | fix | Replaced by the crossing constant K = c1 log2 9 + 3c2 = 3.0994, the "+1" in 3^k <= x+1 is handled, and `phases.py` checks K, the bound k <= 1.96 + 0.1532 L for L <= 10^5 and L >= 92 from the run 16 | PROVED (bound); the L <= 10^5 range is a floating-point check |
| γ± called "limits" | fix | Now defined as γ± := ε_{±N} everywhere (abstract, R12, §4), with the remark that if 8 is periodic ε drifts linearly and has no limit | COMPUTED (values) |
| `out/closure.txt` stale ("183, 183, 24663") | fix | Regenerated: periods [183, 16689, 24663], 73,283 tests, 30,912 non-silent, 0 failures, threshold 2,749,325, 86 non-excluded | COMPUTED |
| min distance 1.66e-8 should be 1.65e-8 | fix | `closure.py` now computes it in 300-bit fixed point: 1.6522e-8 at M = 336,290. `closure_indep.py` was fixed (fractional part of D no longer taken from 6.5·10^5-sized doubles) and gives 1.6522e-8; both scripts assert it | COMPUTED |
| "re-derived independently" for `closure_indep.py` | overstated | Reworded everywhere to "second code path, same lemma and data"; the referee's interval scan is cited as the independent one | — |
| R7: "8 is periodic iff the two series have the same rational sum" | muddled | Withdrawn and replaced (both series always sum to 8) | — |
| R7 nit: A_i used for two things | nit | Backward weights renamed F_i in §2.2 | — |
| Facts (N), (S), (P) undefined; (P) partly a sketch | honesty | Defined in a list at the top with sources; (P) marked as used only in remarks | quoted |
| §1 "nothing better holds among the forward 8M iterates" | overstated | Restricted to pairs with j <= 8·10^6 - 29; pairs near the end are stated as not examined | COMPUTED |
| abstract "no finite or simpler description" | rhetoric | "simpler" withdrawn; the claim is now that no finite letter-to-letter transducer computes Psi near 8 | PROVED |
| R6 link to round7/rigidity relies on Konieczny's Theorem B | quoted | Unchanged; already stated as "modulo Konieczny's arXiv Theorem B", not checked here | quoted |
| R13 4-bit mismatches (j = 1..4 forward, 0, 1, 2, 88 backward) not re-checked by the referee | — | Unchanged; they come from `phases.py` alone | COMPUTED (author only) |

Further changes made during the revision, not requested by the referee:

* **Context for R3.** `../cycle_equation` (Theorem C) states L > 3·10^8 by longer iteration. I
  did not recheck it. If it stands, the numerical value of R3 is superseded and only the method
  (the phase-closure lemma turning 2N computed steps into about 2.34 N) remains new.
* **Memory.** `phases.py` and `windows.py` now memory-map the 168 MB meta files instead of
  copying them into RAM, and `phases.py` computes the bin-boundary distances in chunks. Nothing
  under `data/` was regenerated.

Re-run for this revision, each under `ulimit -v 4000000; nice`, one at a time: `closure.py`
(25 s, output in `out/closure.txt`), `closure_indep.py` (`out/closure_indep.txt`), `phases.py`
(`out/phases.txt`) and `check_all.py` (`out/check_all.txt`).
