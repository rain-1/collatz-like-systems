# Averages over the sibling family T_D: statements and proofs

Round 9, 29 Nov 2026. Not refereed. Every claim is labelled PROVED, EVIDENCE or OPEN. Finite facts
are checked by `check.py` (exits 0 only if all checks K1-K7 pass, and K6 shows that the checks can
fail). Tables are in `out/`.

**What a family statement can and cannot say.** Every statement below is about the *family*
{T_D}. None of them says anything about D = 1, the 1932 map itself, or about the orbit of 8.
Section 5 proves more than that: any "almost all D" statement covering *all* cycles of T_D is at
least as hard as the matching statement for D = 1.

## 0. Notation and facts used

T(3q) = 2q, T(3q+1) = 4q+1, T(3q+2) = 4q+3, extended to Q_(6) (rationals whose denominator is prime to 6).
It preserves reduced denominators (round8/existence, Thm 1(c)). For D >= 1 prime to 6, T_D(n) = D T(n/D) is T
acting on (1/D)Z. For a word w in {0,1,2}^L: E(w) = L + #(nonzero digits) lies in [L, 2L],
N_w = 3^L - 2^{E(w)}, r_w = C_w/N_w is the unique periodic point that follows w, and d_w is its reduced
denominator. Since r_w = C_w/N_w, **d_w divides N_w** (K1b). Fact (round8/sixadic, Cor. 1.1): the points of
period dividing L are exactly the r_w, |w| = L, and distinct words give distinct points.

* P_L(D) = #{x in (1/D)Z : T^L x = x}; cyc_L(D) = number of cycles of T_D of exact length L.
* new_L(d) = number of cycles of T of exact length L whose reduced denominator is exactly d.
  These are the *new* cycles of T_d. D_L = {d : new_L(d) > 0}.
* Z_L = sum_d new_L(d)/d = (1/L) sum_{w primitive, |w|=L} 1/d_w, and S_L = sum_{|w|=L} 1/d_w.
* phi6(Y) = #{1 <= m <= Y : gcd(m,6) = 1}. Then |phi6(Y) - Y/3| <= 2/3 for Y >= 0. "Density" always means
  relative density among the integers prime to 6, and in that sense the multiples of d have density exactly 1/d.
* W_E = words with E(w) = E, |W_E| = binom(L, 2L-E) 2^{E-L}; W'_E its primitive part (Moebius).
* kappa = 1 - H(2 - log_2 3) = 0.020930..., with H the binary entropy. f* = 2 - log_2 3 = 0.41504.

## 1. Exact counting (PROVED)

**Theorem 1.** For L >= 1 and D, X >= 1 (D prime to 6):
(a) P_L(D) = #{w : |w| = L, d_w | D}; cyc_L(D) = sum_{d | D} new_L(d); new_L(d) = (1/L) #{w primitive : d_w = d}.
(b) sum_{D <= X} P_L(D) = sum_{|w|=L} phi6(X/d_w) and sum_{D <= X} cyc_L(D) = sum_d new_L(d) phi6(X/d)
    (sums over D prime to 6).
(c) (inheritance) The cycles of T_D are exactly the sets (D/d) C, where d | D and C is a new cycle of T_d.
*Proof.* (a) r_w lies in (1/D)Z iff d_w | D. A cycle consists of points with the same reduced denominator
(T preserves it). Its L points are the r_w of the L rotations of one primitive word. (b) Exchange the sums:
#{D <= X prime to 6 : d | D} = phi6(X/d), because d is prime to 6. (c) Restates (a) in the scale of T_D. QED
[K1, K2a, K2b; K3 checks (c) on the whole round-8 census D <= 1000, L <= 200; K6 damages the census and the
check detects it.]

**Theorem 2 (averages in X).** Let Cyc_L = (1/L) sum_{m|L} mu(L/m) 3^m <= 3^L/L, the number of all cycles of
exact length L of T on Q_(6). For every X >= 1,

    | sum_{D<=X} cyc_L(D) - (X/3) Z_L |  <=  (2/3) Cyc_L .

So the average number of cycles of exact length L of T_D, D <= X, equals Z_L + O(3^L/(L X)). In the same way
the average of P_L(D) equals S_L + O(3^L/X), and S_L = sum_{m|L} m Z_m.
*Proof.* Each cycle C with denominator d contributes phi6(X/d) - X/(3d). This lies in [-2/3, 2/3] if d <= X
and in (-1/3, 0] if d > X. QED [K2c, L <= 10, X up to 10^6: the worst ratio to the bound is 0.43.]

The limit is reached only for X >> 3^L/L. For smaller X the average is
sum_{d<=X} new_L(d) phi6(X/d)/phi6(X), and it is controlled by the few small d.

## 2. Bounds in L (PROVED; the asymptotic forms use quoted theorems)

**Theorem 3.**
(a) Z_L >= Z^-_L := (1/L) sum_E |W'_E| / |N_E|, because d_w <= |N_w|. Also Z_L = I_L + sum_{d>1} new_L(d)/d,
    where I_L is the number of integer cycles of T of exact length L (I_1 = 3, I_2 = I_5 = I_12 = 2, and
    I_L = 0 for all other L <= 15600, by round 8).
(b) Z_L <= U_L := |Div_L| (7/4 + M_L/2), where Div_L is the set of all divisors of the L+1 numbers |N_E|
    (L <= E <= 2L) and M_L = max_{1<=R<=L} R/|(L+R) ln 2 - L ln 3|. Uniformly in X >= 5, the average over
    D <= X of cyc_L(D) is at most 5 U_L.
(c) For L >= 10, with rho_L = max_E 3^L/|N_E|:
    2^{-kappa L} / (4.3 L (L+1)) - 2 * 3^{L/2} rho_L 3^{-L} / L  <=  Z^-_L  <=  (2(L+1) + 4.3 rho_L) 2^{-kappa L} / L.
(d) Asymptotically, 2^{-kappa L} L^{-O(1)} <= Z_L <= 2^{(2.13 + o(1)) L / ln L}.
*Proof.* (a) is immediate. (b) A positive cycle of T_d of length L with R rises and minimum m satisfies
|ln lambda| <= R d/(4m - d), lambda = 2^{L+R}/3^L (rise distortion, round8/sixadic §7). So
m <= (d/4)(1 + M_L). Distinct cycles have distinct minima, and negative cycles are mirror images. A
mixed-sign cycle contains a positive n < d/4 with digit 1. So new_L(d) <= (d/2)(1 + M_L) + d/4 + 1.
new_L(d) > 0 forces d in Div_L (d_w | N_w), and therefore Z_L <= sum_{d in Div_L} (3/4 + M_L/2 + 1/d) <= U_L.
For the average use phi6(X/d) <= X/d for d <= X and phi6(X) >= X/5 for X >= 5.
(c) Use binom(L,F) <= 2^{L H(F/L)}, write f = F/L = 2 - E/L, and note H(f*) + 1 - f* = log_2 3 - kappa.
  * If 2^E >= 2 * 3^L, then |N_E| >= 2^{E-1} and f <= f* < 1/2, so the ratio is <= 2 * 2^{L(H(f)-1)} <= 2 * 2^{-kappa L}.
  * If 2^E <= 3^L/2, then |N_E| >= 3^L/2 and f >= f* > 1/3. H(f) - f decreases there, so the ratio is <= 2 * 2^{-kappa L}.
  * At most two E remain. For them |f - f*| <= 1/L, and |H'(f) - 1| <= 1.1 on that interval for L >= 10. This
    gives |W_E| <= 2^{1.1} 3^L 2^{-kappa L}, so the ratio is <= 2.15 rho_L 2^{-kappa L}.

  The lower bound comes from E_0 = ceil(L log_2 3): binom(L,F) >= 2^{L H(F/L)}/(L+1) and |N_{E_0}| < 2 * 3^L.
  The power words that are removed in W'_E number at most 2 * 3^{L/2}, and each has 1/|N| <= rho_L 3^{-L}.
(d) Lower bound: rho_L <= exp(C(1 + log 2L)) * 2 with C = 5.87e8, by Matveev's theorem in the form quoted
and checked in round8/cycle_equation/README.md, so rho_L = L^{O(1)}. Upper bound:
|Div_L| <= (L+1) max_E tau(|N_E|), with tau(n) <= 2^{1.5379 ln n / ln ln n} (Nicolas-Robin 1983, quoted from
memory, not rechecked), |N_E| < 4^L, and M_L <= L rho'_L, again polynomial by Matveev. QED
[asym.py: Z^-_L <= Z_L <= U_L for every L <= 22, exit 1 otherwise. Z^-_L and U_L are tabulated for L <= 40.
-log_2(Z^-_L)/L at L = 3000 is 0.0254. The least-squares slope on [1000, 3000] is -0.0222, against
-kappa = -0.0209; the difference is the L^{-3/2} factor. Spikes occur at the convergent denominators
L = 5, 12, 41, 53, 306, 665.]

**Why the two sides cannot meet (PROVED).** Z_L >= I_L. So an upper bound Z_L < 1 at some L would prove that T
has no integer cycle of length L, and sum_L Z_L < infinity would prove that T has finitely many cycles. The gap
between 2^{-kappa L} and 2^{O(L/log L)} is exactly the contribution of small denominators d, and the d = 1 term
is the cycle problem for T itself.

## 3. How many D have a cycle of a given length (PROVED)

**Theorem 4.** Let B_L = {D : cyc_L(D) > 0} and, for a set Lambda of lengths, B_Lambda = union of the B_L.
(a) B_L is the set of multiples (prime to 6) of the finite set D_L. Its density delta_L exists, and
    max_{d in D_L} 1/d <= delta_L <= sum_{d in D_L} 1/d <= Z_L.
(b) The upper density of B_Lambda is at most sum_{d in union of D_L} 1/d. For every finite subset A of that
    union, the lower density of B_Lambda is at least the density of the multiples of A.
(c) delta_L = 1 iff T has an integer cycle of exact length L. Otherwise delta_L < 1.
*Proof.* (a) By Theorem 1(c). Each d in D_L carries at least L primitive words. (b) Count
#{D <= X in B_Lambda} <= sum_{d<=K} phi6(X/d) + sum_{d>K} X/d. Let X -> infinity, then K -> infinity.
(c) If 1 is not in D_L, the D prime to every prime factor of the elements of D_L form a set of positive
density that avoids B_L. QED
[The inclusion-exclusion code `density_of_multiples` returns a rigorous interval. K4 checks it against
a full-period count.]

Values (`out/tables.txt`, Table 3; the lower bounds are exact for the d <= 1000 part). Examples:
delta_13 is in [0.0012, 0.125] and delta_21 is in [0.0076, 0.194].

**Proposition 4.1 (positive density at long lengths, PROVED).** The density of D for which T_D has a cycle with
length in [L0, 200] is at least 0.6138 for L0 = 23, 0.3786 for L0 = 50, 0.2678 for L0 = 75, 0.0567 for
L0 = 100 and 0.0213 for L0 = 150. For L in [23, 200] alone this already exceeds 0.6. The witnesses are the 170
reduced denominators d <= 1000 of cycles in the round-8 census, among them 5, 7, 11, 19, 23 and 25. So "for almost
all D, T_D has no cycle of length in [23, 200]" is **false**. This answers target (2) in its literal form for
finite ranges.

## 4. Admissible lengths: what CAN be proved for almost all D

**Theorem 5 (divisibility, PROVED).** Let lambda(d) = min{L : d | 3^L - 2^E for some L <= E <= 2L}.
(a) A cycle of exact length L with reduced denominator d has d | 3^L - 2^{L+R}, where R is the number of rises.
    Hence L >= lambda(d) > log_4 d. T_D has no new cycle of length < lambda(D), and its cycles of length L
    come only from the divisors d of D with lambda(d) <= L.
(b) {D : lambda(D) <= L1} is exactly the set of divisors of the numbers 3^L - 2^E with L <= L1, so its size is
    at most Delta(L1) := sum_{L<=L1} sum_E tau(|N_E|).
*Proof.* d_w | N_w. QED
[lam.c computes lambda for all D <= 10^6. K5 compares it with brute force for D <= 3000. lam_stats.py checks
(b) exactly for L1 = 6, 12, 18, 24, checks that all 4654 census cycles satisfy (a), and confirms that no
D <= 10^6 has lambda(D) <= log_4 D.]

**Theorem 6 (new cycles of almost all D, PROVED modulo Wigert's divisor bound).** For every c < 1/(2 ln^2 2) = 1.0407,

    #{D <= X : T_D has a new cycle of length <= c ln X ln ln X}  <=  X^{2 ln^2 2 * c + o(1)} = o(X).

So for almost all D (all but X^{1-eta}), every cycle of T_D of length <= c ln D ln ln D is inherited from
a proper divisor of D. For comparison, round 8's F2 reached lengths <= c' log_3 D.
*Proof.* By Theorem 5(b) the count is at most Delta(L1) with L1 = c ln X ln ln X. Use
tau(n) <= 2^{(1+eps) ln n/ln ln n} with n < 4^{L1}, and note that L1/ln(L1 ln 4) = (c + o(1)) ln X. QED
With the explicit Nicolas-Robin constant in place of Wigert's theorem, one gets the bound X^{1.4776 c + o(1)} with
fully explicit o(1), so the statement holds for c < 0.676. Data: lambda(D) <= 0.67 ln D ln ln D holds for only 473 of the 333,332 values of D <= 10^6.

**Theorem 7 (primes, PROVED).** Let p >= 5 be prime.
(a) If p does not divide prod_{E=L}^{2L} (3^L - 2^E), then every cycle of T_p of length L is p times an integer
    cycle of T. In particular this holds for every L < lambda(p).
(b) For 2 <= Y <= X, #{p <= X : lambda(p) <= L1} <= pi(Y) + (ln 4/ln Y) L1(L1+1)(L1+2)/3.
(c) If g is nondecreasing and g(X)^3 = o(X), then for all primes outside a set of relative density 0, T_p has no
    cycle of length <= g(p) other than p * (integer cycles of T). For example, with g(p) = p^{1/3}/ln p the
    exceptional primes up to X number O(X/ln^4 X), which is O(1/ln^3 X) relatively. Combined with round 8
    (the only integer cycles of length <= 15600 are the known ones): for almost all primes p, the cycles of T_p
    of length <= min(15600, p^{1/3}/ln p) are exactly p * {0, +-1, +-(2 3), +-(4 5 7 9 6), +-(44-cycle)}.
*Proof.* (a) The reduced denominator is 1 or p, and p needs p | N_w. (b) A prime q > Y divides the product
Q(L1) = prod_{L<=L1, E} |N_E| at most log Q / log Y times, and ln Q(L1) <= sum_L (L+1) L ln 4. (c) Take
Y = sqrt X and L1 = g(X). QED
Data: **no** prime 5 <= p <= 10^6 has lambda(p) <= p^{1/3}/ln p; the proved bound allows 202 up to 10^6.

**Corollary 7.1 (general D, PROVED).** Outside a set of upper density at most
(ln 4/3) L1(L1+1)(L1+2)/(Y ln Y), every cycle of T_D of length <= L1 has a reduced denominator whose prime
factors are all <= Y. (A prime q > Y of such a denominator divides Q(L1), and the multiples of q have density
1/q < 1/Y.)

## 5. The exact obstruction (PROVED)

(a) By Theorem 1(c), if T_d has a cycle of length L then so has T_D for every multiple D of d. So the density
    of D having a cycle with length in Lambda is at least 1/d for every d with a new cycle of length in Lambda.
(b) If T has a cycle with length in Lambda, every T_D has one. Hence:
    * "the D with a cycle of length >= L0 have density < 1" implies "T has no cycle of length >= L0";
    * "some T_D has finitely many cycles", let alone almost all, implies "T has finitely many cycles";
    * sum_L Z_L < infinity implies the same.
    So target (2) in the form "for almost all D, all cycles ..." is at least as hard as the cycle conjecture for
    T, which is open beyond length 15600 and 95 runs (round 8).
(c) What escapes the obstruction is the *new* cycles (Theorems 5-7), or the primes, where inheritance comes only
    from D = 1. These are honest family theorems, and they are silent on D = 1.
(d) The mean is carried by rare D. The D divisible by |N_E| (density 1/|N_E| <= rho_L 3^{-L}) have at least
    |W'_E|/L cycles each, and summed over E this set alone accounts for the whole lower bound Z^-_L. So the
    mean value Z_L says little about a typical D (compare delta_L with Z_L in Table 3).

## 6. Comparison with the round-8 data (EVIDENCE)

Model (H) treats C_w as uniform modulo N_w, so P(d_w = d) = phi(d)/|N_w| for d | N_w.
* **Large denominators fit the model closely** (Table 1). The part of Z_L with d > 1000 is, for example,
  0.1239 against 0.1240 at L = 13 and 0.933 against 0.930 at L = 17. Summed over L <= 22 it is 6.81 against 6.64.
  The part with d = 1 is the integer cycles of T: 9 actual against 12.25 predicted (the predicted part is Z^-_L).
  The middle part, 1 < d <= 1000, matches in total (11.25 against 11.15) but varies with L, because it counts
  a few cycles of small T_d.
* **Round 8's ratios S_L/model between 0.85 and 4.1 for L <= 22** come from two effects. (i) S_L counts all words
  of period dividing L, and power words u^k carry 11-77% of S_L (Table 2). The model gives such a word weight
  about 1/|N_{u^k}|, whereas its true weight is 1/d_u >= 1/|N_u|. (ii) The integer cycles (d = 1) are a
  discrete count. The ratio is below 1 only at L = 7 and L = 17. Both are primes, so the only power words are
  the three fixed points and there is no integer cycle; what remains is a shortfall of a few cycles with small d
  (at L = 17 the middle part is 0.47 against 0.65).
* **Round 8's aggregate deficit for D <= 1000, 23 <= L <= 200 (1881 against 2657)** is inheritance. By
  Theorem 1(c) the model's E_D is sum_{d|D} h(d) with h(d) the model for new cycles of T_d (identity checked to
  2e-13). Of the deficit of -776.1, the term d = 1 gives -729.8. The model expects 2.19 integer cycles of T with
  23 <= L <= 200 (T has none) and charges that expectation to all 333 values of D. d = 11 adds -122 (2 new cycles
  against 6.08, times 30 multiples), and d = 23 adds -76. Counted alone, the new cycles give 1099 against 1042
  (ratio 1.055).
* **The "under-represented D" of round 8** (851, 253, 299, 121, 671, 143, 187, 313): all except the prime 313 are
  multiples of 11 or 23, so they inherit one fluctuation of T_11 or T_23. Those two fluctuations are themselves
  unremarkable in mirror pairs: 1 pair against 3.0 and 3.5 expected.
* **Over-dispersion** (round 8: 572 over 333 values of D): for new cycles counted in mirror pairs the statistic
  is 402 over 333. Most of the excess comes from pairing a cycle with its mirror and from inheritance
  correlations.
* **163 of the 333 d <= 1000 have no new cycle of length in [23, 200]**, against 197.9 predicted by Poisson
  pairs. **lambda** has median 0.82 sqrt(D) for all D and 1.13 sqrt(p) for primes in (10^5, 10^6]. This is
  consistent with "each of the about lambda^2/2 pairs (L, E) is divisible by p with probability 1/p", which gives
  median sqrt(2 ln 2) = 1.18. For 48 of the 106 primes p <= 1000 that have a new cycle of length <= 200, the
  shortest new cycle has length exactly lambda(p).
* Heuristic consequence (not proved): each T_D has finitely many cycles in expectation, and a positive
  proportion of D have new cycles. So "density zero" is the wrong shape for a statement about cycles of
  T_D in a fixed range, and "the density tends to 0 as L0 -> infinity" is the natural conjecture. That
  conjecture implies that T has finitely many cycles (Section 5).

## 7. OPEN

* Any upper bound for delta_{>=L0} below 1, for any L0 > 12 (it would prove that T has no cycle of length >= L0).
* Polynomial-length versions of Theorem 6 for composite D (expected threshold about D^{1/2-eps}; the obstacle is
  counting divisors of 3^L - 2^E), and the exponent 1/3 in Theorem 7 (expected 1/2).
* Any rigorous equidistribution of C_w modulo the large divisors of N_w. It would turn the d > 1000 agreement of
  Table 1 into a theorem about new cycles.
