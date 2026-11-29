# The six-adic 1932 map: coding, measure, dissipativity, heights, shadows

Written 29 Nov 2026 (round 8, lens "six-adic system and ergodic theory"). Refereed once
(REFEREE1.md); revised after REFEREE1 the same day. Every change is marked **[Rev. R1]** and is
listed in README.md, section "Revision after REFEREE1".
Every statement is labelled PROVED, EVIDENCE or OPEN. Finite facts are checked by the scripts named
in brackets; `check.py` runs them all.

Notation. T(3q) = 2q, T(3q+1) = 4q+1, T(3q+2) = 4q+3. For a digit r in {0,1,2} put
a_0 = 1, a_1 = a_2 = 2, c = (0,1,3) and

    f_r(y) = 2^{a_r} (y - r)/3 + c_r,   i.e.  f_0(y) = 2y/3,  f_1(y) = (4y-1)/3,  f_2(y) = (4y+1)/3.

Z_6 := Z_3 x Z_2 (= the 6-adic integers by the Chinese remainder theorem), mu = mu_3 x mu_2 its Haar
probability measure. Q_(6) = rationals with denominator prime to 6, embedded diagonally in Z_6.
For a word w = w_0 ... w_{L-1} write E(w) = sum a_{w_i} and f_w = f_{w_{L-1}} o ... o f_{w_0}
(chronological order); f_w(y) = (2^{E} y + C_w)/3^L with C_w an integer (recursion
C' = 2^a C + s 3^j, s = 0, -1, +1 for r = 0, 1, 2).

## 1. The homeomorphism and its coding (PROVED)

For x = (x_3, x_2) let r(x) = x_3 mod 3 and T(x) = (f_r(x_3), f_r(x_2)). On Q_(6) this is the
1932 map extended to rationals, and on Z_{>0} it is T.

**Theorem 1.** (a) T is a homeomorphism of Z_6. (b) Put omega_n(x) = r(T^n x). Then
Phi(x) = (omega_n(x))_{n in Z} is a homeomorphism Z_6 -> {0,1,2}^Z with Phi o T = sigma o Phi
(left shift). (c) (omega_n)_{n>=0} depends only on x_3 and x_3 -> (omega_n)_{n>=0} is a
homeomorphism Z_3 -> {0,1,2}^N; (omega_n)_{n<0} depends only on x_2 and
x_2 -> (omega_{-n})_{n>=1} is a homeomorphism Z_2 -> {0,1,2}^N.

*Proof.* 3-adic side. f_r is affine with |2^{a}/3|_3 = 3, so it maps the ball r + 3Z_3 bijectively
onto Z_3. Hence for a word u of length k the set [u]_3 = {y : the forward digits of y start with u}
equals g_{u_0}(g_{u_1}( ... g_{u_{k-1}}(Z_3))) with g_r the inverse of f_r restricted to r+3Z_3; it is
a ball of radius 3^{-k}. The 3^k balls for the 3^k words are disjoint, so they are exactly the
residue classes mod 3^k. Thus x_3 -> forward itinerary is a bijection onto {0,1,2}^N; it is
continuous (omega_n depends on x_3 mod 3^{n+1}) and so a homeomorphism by compactness.

2-adic side. |2^a/3|_2 = 2^{-a}, so f_r maps Z_2 bijectively onto c_r + 2^{a_r} Z_2, and these three
images 2Z_2, 1 + 4Z_2, 3 + 4Z_2 partition Z_2. Let beta(y) be the r with y in f_r(Z_2).

T is bijective: given (y_3, y_2), any preimage x must use the branch r = beta(y_2), because
y_2 = f_r(x_2) lies in f_r(Z_2). Conversely with r = beta(y_2), x_2 = f_r^{-1}(y_2) and
x_3 = f_r^{-1}(y_3) = 3(y_3 - c_r)/2^{a_r} + r lies in r + 3Z_3, so r(x) = r and T(x) = y. Both T and
T^{-1} are affine on each of three clopen pieces, hence continuous. This is (a).

The backward digit omega_{-n}(x) = r(T^{-n}x) = beta((T^{-n+1}x)_2), and (T^{-1}x)_2 = f_beta^{-1}(x_2)
depends only on x_2. For a backward word v = v_1 ... v_k (v_j = omega_{-j}) the set of x_2 with
these digits is f_{v_1}(f_{v_2}( ... f_{v_k}(Z_2))), a ball of radius 2^{-E(v)} <= 2^{-k}; these balls
partition Z_2 by induction on k. As before the coding is a homeomorphism. Finally Phi is the product
of the two codings, so it is a homeomorphism, and omega_n(Tx) = omega_{n+1}(x). QED
[sixadic_check.py: level-wise bijectivity and cylinder partitions]

**Corollary 1.1 (PROVED).** Periodic points of T are exactly the points r_w = C_w/(3^L - 2^{E(w)}),
one for each word w (the fixed point of f_w, which follows w), so there are exactly 3^L points of
period dividing L. They are rationals with denominator prime to 6, dense in Z_6. The only
T-invariant clopen sets are empty and Z_6 (the full shift has a dense orbit). In particular no
clopen set is a wandering set or separates the future of 8 from 8 -- the 6-adic shadow of the
exact-time connection theorem of perm_1932_s8.md.

**Lemma 1.2 (oddness, PROVED).** T(-x) = -T(x) on Z_6 (f_0(-x) = -f_0(x), f_2(-x) = -f_1(x),
f_1(-x) = -f_2(x)). The mirror of a word swaps digits 1 and 2 and keeps E; r_{mirror(w)} = -r_w.

## 2. Measure, Radon-Nikodym cocycle and the product formula (PROVED)

**Theorem 2.** (a) Phi carries mu to the product measure (x)_{n<0} p (x) (x)_{n>=0} q on {0,1,2}^Z,
p = (1/2, 1/4, 1/4), q = (1/3, 1/3, 1/3). (b) T is nonsingular and for a Borel set A in which all
points use branch r, mu(T A) = (3/2^{a_r}) mu(A). Consequently

    d(mu o T^n)/dmu (x) = 3^n / 2^{E_n(x)} = 1/lambda_n(x),  E_n(x) = sum_{j<n} a_{omega_j(x)},

where lambda_n(x) = 2^{E_n}/3^n is the slope, as a map of the real line, of the composite branch
f_{omega_{n-1}} o ... o f_{omega_0}. (c) (adelic extension) The map
T~(t, x) = (f_{r(x)}(t), T(x)) on R x Z_6 is a bijection preserving Lebesgue x mu, and the diagonal
map q -> (q, q) intertwines T on Q_(6) with T~.

*Proof.* (a) Forward cylinders of length k have mu_3 = 3^{-k} (they are classes mod 3^k); backward
cylinders [v] have mu_2 = 2^{-E(v)} = prod p(v_j). Forward and backward codes depend on the separate
factors x_3, x_2, so mu is the product. (b) An affine map y -> c y + d of Q_p scales Haar measure
by |c|_p. On branch r the factor is |2^a/3|_3 |2^a/3|_2 = 3 * 2^{-a}. Multiply along the orbit.
For the real slope note |lambda|_2 |lambda|_3 |lambda|_inf = 1 for lambda in Q^x (product formula):
the Haar Jacobian is |lambda|_2 |lambda|_3 = 1/|lambda|_inf. (c) The Jacobian of T~ on branch r is
(2^a/3) * (3/2^a) = 1; T~ is bijective with inverse (s, y) -> (f_beta^{-1}(s), T^{-1}y). QED

So the real expansion of the 1932 map and the 6-adic contraction of Haar measure are the same
number. The log-cocycle

    S_n(x) = log lambda_n(x)  (n >= 0),   S_{-n}(x) = -S_n(T^{-n} x),

satisfies S_{m+n}(x) = S_m(x) + S_n(T^m x), S_0 = 0, and S_n(x) = E log 2 - n log 3 for an integer E,
so S_n(x) = S_m(x) only if n = m (2^E = 3^j forces j = 0).

## 3. Total dissipativity, an explicit wandering set, and heights (PROVED)

Forward increments a log 2 - log 3 are i.i.d. under q with mean (5/3) log 2 - log 3 =
(1/3) log(32/27) > 0; backward increments of n -> S_{-n} are log 3 - a log 2, i.i.d. under p with
mean log 3 - (3/2) log 2 = (1/2) log(9/8) > 0. By the strong law, mu-a.e. x lies in

    Omega = {x : S_n(x) -> +infinity as n -> +infinity and as n -> -infinity}.

**Theorem 3.** Let W = {x in Z_6 : S_n(x) > 0 for all n != 0}.
(a) W = W_3 x W_2 with W_3 = {x_3 : 2^{E_n} > 3^n for all n >= 1} (forward condition, depends on
x_3 only) and W_2 = {x_2 : 3^n > 2^{E'_n} for all n >= 1}, E'_n = sum of a over the first n backward
digits (depends on x_2 only).
(b) The sets T^j W, j in Z, are pairwise disjoint, and their union D_tau is exactly the set of x for
which n -> S_n(x) attains its infimum over Z. D_tau contains Omega, so mu(D_tau) = 1: T is totally
dissipative and W is a wandering set whose translates cover Z_6 up to a null set.
(c) tau(x) := the unique j with x in T^j W (equivalently minus the position of the minimum of S(x))
satisfies tau(Tx) = tau(x) + 1 on D_tau. D_tau contains no periodic point.
(d) Z(x) := sum_{n in Z} exp(-S_n(x)) = sum_n d(mu o T^n)/dmu is finite mu-almost everywhere
(in particular on the full-measure subset of Omega where S_n grows linearly in both directions,
liminf S_n/|n| > 0 as n -> +-infinity), the set {Z < infinity} is T-invariant, Z(Tx) = lambda_1(x) Z(x),
and on that set H = log Z satisfies H(Tx) = H(x) + S_1(x) (a real-valued "6-adic logarithm of the
height"). Moreover int_W Z dmu = 1.
**[Rev. R1]** The first version said "finite exactly on a set containing Omega". That is FALSE:
Remark 3.1 gives points of Omega (indeed of D_tau) with Z = infinity. Nothing else used the clause
(Prop. 5.4(c) now proves Z(n) < infinity directly; int_W Z = 1 uses only Tonelli).
(e) mu(W) = p_+ p_- with p_+ = mu_3(W_3), p_- = mu_2(W_2), and (exact rational bounds, N = 1500)
p_+ = 0.236891833789..., p_- = 0.210136239317..., mu(W) = 0.049779559077...
[ladder.py; both bounds agree to 12 digits]

*Proof.* (a) S_n for n > 0 depends on the forward digits, for n < 0 on the backward digits;
S_n > 0 means 2^{E_n} > 3^n, S_{-n} > 0 means 3^n > 2^{E'_n}.
(b) If x is in W and in T^j W with j != 0, put y = T^{-j}x in W. Then S_j(y) > 0, while x in W gives
0 < S_{-j}(x) = -S_j(y). Contradiction. If S(x) attains its infimum at m (necessarily uniquely, see
end of section 2), then S_n(T^m x) = S_{n+m}(x) - S_m(x) > 0 for n != 0, so T^m x is in W; conversely
x = T^j w with w in W gives S_n(x) = S_{n-j}(w) - S_{-j}(w), minimised exactly at n = j. On Omega the
infimum is attained since S -> +infinity at both ends.
(c) Immediate from (b). If x has period L then S_L(x) = log(2^E/3^L) != 0 and S_{kL} = k S_L, so S
is unbounded below.
(d) J_n(Tx) = exp(-S_n(Tx)) = exp(-(S_{n+1}(x) - S_1(x))) = lambda_1(x) J_{n+1}(x); sum over n. The
series converges wherever liminf S_n/|n| > 0 at both ends (comparison with a geometric series),
which holds mu-a.e. by the strong law; it may diverge elsewhere on Omega (Remark 3.1). For the
integral (Tonelli, no finiteness needed):
int_W J_n dmu = mu(T^n W) by Theorem 2(b), and sum_n mu(T^n W) = mu(D_tau) = 1.
(e) Independence of x_3 and x_2. Upper bound: the exact probability that the first N conditions
hold. Lower bound: exp(-S_n) is a martingale under the forward law because E_q[3/2^a] = 1, and
exp(-S_{-n}) is a martingale under the backward law because E_p[2^a/3] = 1; by Ville's maximal inequality for the nonnegative (super)martingale exp(-S),
P(sup_n M_n >= 1) <= M_0, a walk at height s > 0 ever reaches (-infinity, 0] with probability
at most e^{-s} (at the hitting time M >= 1). [Rev. R1: the first version called this "optional
stopping"; the argument is the same.] So
p >= U_N - sum over surviving states of P(state) e^{-s}. All quantities are exact rationals. QED

**Remark 3.1 (PROVED; counterexample to the old clause of 3(d)) [Rev. R1].** Let g(n) = (1/2) log(n+1).
Choose forward digits greedily: omega_n = 0 if S_n > g(n), omega_n = 1 otherwise (so S_{n+1} =
S_n - log(3/2) or S_n + log(4/3)), and backward digits all 0 (x_2 = 0, S_{-n} = n log(3/2)). By
Theorem 1 the forward digits are realised by a unique x_3. Then for all n >= 1

    g(n) - (3/2) log(3/2) <= S_n <= g(n) + log(4/3).

Upper bound, by induction from S_0 = 0: if S_n > g(n) then S_{n+1} = S_n - log(3/2) <
g(n) + log(4/3) <= g(n+1) + log(4/3); otherwise S_{n+1} = S_n + log(4/3) <= g(n) + log(4/3).
Lower bound, by induction from S_1 = log(4/3) and with delta = max_{n>=1} (g(n+1) - g(n)) =
(1/2) log(3/2) = 0.203 < log(4/3) = 0.288: if S_n > g(n) then S_{n+1} > g(n) - log(3/2) >=
g(n+1) - log(3/2) - delta; otherwise S_{n+1} = S_n + log(4/3) >= g(n+1) - c + (log(4/3) - delta)
with c = log(3/2) + delta. Hence S_n -> +infinity at both ends, so x is in Omega (and in D_tau),
but exp(-S_n) >= (3/4)(n+1)^{-1/2}, so Z(x) = infinity. [revision1_check.py R1: the bounds for
n <= 2e5 in floating point, the partial sum 966 at n = 2e5, about 2.16 sqrt(n), and the first 40
digits realised by an integer under the true map.] The same construction works for any target
g(n) -> infinity whose increments are eventually below log(4/3) and with sum_n exp(-g(n)) = infinity;
all such points form a null set (strong law), consistent with Z < infinity a.e.

The value theta = 1 in the Lundberg bound is not luck: the step generating function at 1 is the
total mass of the Radon-Nikodym density, which is 1. A Monte Carlo through the actual map on
Z_3 x Z_2 (random residues, true dynamics) reproduces mu(W) and int_W Z = 1 [ladder.py].

**Non-uniqueness.** Any measurable height tau' (tau' o T = tau' + 1 on an invariant set) gives the
wandering set {tau' = 0}, and conversely; on D_tau every height is tau + g o (T^{-tau}) for a
measurable g on W. So "canonical" means only: W is the set where both one-sided multiplier cocycles
start with a strict record, the choice singled out by the product structure W = W_3 x W_2.

## 4. Topology of the height (PROVED)

**Theorem 4.** (a) W has empty interior; every nonempty open subset of Z_6 meets both D_tau and its
complement (periodic points). (b) D_tau is meager (first Baire category) although it has full
measure. (c) tau is unbounded above and below on every nonempty open set; no height is continuous
on any nonempty open set.
(d) **[Rev. R1, new]** Let tau' be any measurable height, i.e. a measurable function on a
T-invariant Borel set D' of positive measure with tau'(Tx) = tau'(x) + 1 on D'. Then for every
nonempty open U, mu(U cap D') > 0 and tau' is essentially unbounded above and below on U cap D'
(for every M, both {x in U cap D' : tau'(x) > M} and {x in U cap D' : tau'(x) < -M} have
positive measure).

*Proof.* A nonempty open set contains a two-sided cylinder fixing omega_n for |n| < k. (a), (c):
complete the cylinder by m forward digits 0 (each lowers S by log(3/2)), then forward digits 1 for
ever (each raises S by log(4/3)), and backward digits 0 for ever (each raises S_{-n} by log(3/2)).
The point lies in Omega and, for m large, the minimum of S is at position k + m, beyond any bound,
so tau is as negative as we like. To push the minimum into the past instead, use forward
digits 1 for ever, then m backward digits 1 (each lowers S_{-n} by log(4/3)) *followed by*
backward digits 0 for ever, so that the point stays in Omega. [Rev. R1: the first version said
"backward digits 1" for ever, which leaves Omega since S_{-n} -> -infinity.] Periodic points are in
every cylinder (Cor. 1.1).
(b) D_tau is contained in the union over integers B of K_B = {x : S_n(x) >= -B for all n >= 0}.
Each K_B is closed (intersection of clopen conditions) and has empty interior (append enough
forward zeros). For (c) a height continuous on an open U would make U contain no periodic point
(a periodic point admits no height) -- impossible.
(d) Mixing of product cylinders: if A is Borel and C_i is the cylinder event fixing the digits
omega_{i+n}, |n| < k, then mu(A cap C_i) -> mu(A) mu(C_i) as |i| -> infinity, and mu(C_i) is a
constant c_+ > 0 for i >= k (forward digits, law q) and c_- > 0 for i <= -k (backward, law p).
Indeed approximate A within epsilon by a finite union A' of cylinders on coordinates |n| <= J;
for |i| > J + k the events A' and C_i depend on disjoint coordinates and are independent under the
product measure of Theorem 2(a). Let U contain the cylinder [u] fixing omega_n = u_n, |n| < k.
First, mu(U cap D') > 0: mu-a.e. x has [u] somewhere in its forward itinerary (the forward digits are
i.i.d. uniform), i.e. Z_6 = union_j T^{-j}[u] up to a null set, so D' = union_j T^{-j}(D' cap [u])
up to a null set by invariance, and D' would be null if D' cap [u] were. Next, tau' is finite on D',
so A = {x in [u] cap D' : tau'(x) >= -c} has positive measure for some c. For i -> +infinity,
mu(A cap T^{-i}[u]) -> mu(A) c_+ > 0 (T^{-i}[u] = C_i). For x in A cap T^{-i}[u], T^i x is in
[u] cap D' and tau'(T^i x) = tau'(x) + i >= i - c. So tau' > M on a positive-measure part of
[u] cap D' for every M. Using i -> -infinity with A = {tau' <= c} gives tau' < -M likewise. QED
The Baire category theorem is not used: meagerness in (b) is shown directly from the K_B.
[Rev. R1: (d) answers REFEREE1 (B), which noted that the README stated (c) for every height while
the proof covered only tau.]

This is the measure-theoretic and topological form of the two known obstructions: no clopen set
works (exact-time connections) and, by Theorem 4(b), the domain of any height is topologically
small. The wandering set exists, has measure about 1/20, and is not clopen, not open, not closed in
any useful sense near any point.

## 5. Rational and integer points (PROVED unless marked)

**Proposition 5.1 (centre identity).** For x in Q_(6) and k >= 1 let w_k be the first k forward
digits of x and r_k = r_{w_k}. Then, as rationals,

    T^k(x) - r_k = lambda_k(x) (x - r_k),   hence   T^k(x) - x = (lambda_k - 1)(x - r_k),

r_k = x mod 3^k (so r_k -> x in Z_3) and T^k(x) = r_k mod 2^{E_k}. (r_k does not converge to x
2-adically: its 2-adic coordinate encodes the periodic past of w_k, not the past of x; 2-adic
closeness to x needs the backward window of Prop. 5.2.)
*Proof.* f_{w_k} is affine with slope lambda_k and fixed point r_k, and T^k(x) = f_{w_k}(x).
3-adically both follow w_k for k steps, so they agree mod 3^k; 2-adically
|T^k x - r_k|_2 = |lambda_k|_2 |x - r_k|_2 <= 2^{-E_k}. QED [sixadic_check.py]

**Proposition 5.2 (window shadows).** For B, F >= 0, L = B + F >= 1, let y = y_{B,F} be the
periodic point of the periodised itinerary of x on the window [-B, F), at the position of x. Then

    x - y = -Delta 3^F 2^{E'_B} / N,  Delta = T^F(x) - T^{-B}(x),  N = 3^L - 2^{E_F + E'_B},

so v_3(x - y) = F + v_3(Delta), v_2(x - y) = E'_B + v_2(Delta), and
|x - y|_inf |x - y|_2 |x - y|_3 = |Delta|_{6'} / |N| (prime-to-6 part).
*Proof.* T^F(y) = T^{-B}(y) by periodicity; subtract T^F(x) - T^F(y) = lambda_F (x - y) and
T^{-B}(x) - T^{-B}(y) = lambda'_B (x - y) with lambda'_B = 3^B/2^{E'_B}; then
lambda_F - lambda'_B = -N/(3^F 2^{E'_B}). QED [window_shadows.py checks it exactly for B+F <= 60]

**Corollary 5.3 (no super-shadows).** If y != 8 is a rational periodic point with reduced
denominator d, then |y - 8|_inf |y - 8|_2 |y - 8|_3 >= 1/d >= 1/|3^L - 2^E| > 4^{-L}. A periodic
rational of period L agreeing with 8 to 6-adic precision 3^a 2^b and real precision eps with
eps 3^{-a} 2^{-b} < 1/|3^L - 2^E| equals 8. (y - 8 = M/d with M a nonzero integer; |M| |M|_2 |M|_3
>= 1 and |d|_2 = |d|_3 = 1.)

**Proposition 5.4 (integers and the height).** Let n be a positive integer (the same holds in
(1/D)Z with 1/(4n) replaced by D/(4n)).
(a) If n is periodic, n is not in D_tau and Z(n) = infinity.
(b) If n is in D_tau, or Z(n) < infinity, or S(n) is bounded below on Z, the orbit of n is infinite.
(c) If the orbit of n is infinite and sum_{k in Z} 1/T^k(n) < infinity, then n is in Omega, Z(n) is
finite, and h_+(n) = lim T^k(n)/lambda_k(n), h_-(n) = lim T^{-k}(n) exp(-S_{-k}(n)) exist in (0, inf).
*Proof.* (a), (b): Theorem 3(c). (c) On a rise T(m) = (4m +- 1)/3 = (4m/3)(1 +- 1/(4m)) and
backwards T^{-1}(m) = (3m +- 1)/4 = (3m/4)(1 +- 1/(3m)); falls are exact. Hence
log T^k(n) = log n + S_k(n) + eps_k with |eps_k - eps_j| <= sum over the intermediate heights of
1/(3 T^i(n) - 1), a convergent tail. T^k(n) -> infinity in both directions (distinct positive
integers), so S_k(n) -> +infinity. Moreover exp(-S_k(n)) = e^{eps_k} n / T^k(n) with eps_k
bounded, so Z(n) <= e^{sup|eps|} n sum_k 1/T^k(n) < infinity [Rev. R1: this line makes the
finiteness of Z(n) independent of Theorem 3(d)]. QED

**Proposition 5.5 (8 and the wandering set).** For every k >= 1 with T^k(8) != 8 one has
T^k(8) >= 9 (1, ..., 7 lie on other cycles), so by 5.1 S_k(8) > 0 iff r_{w_k}(8) < 8, and likewise
S_{-k}(8) > 0 iff the backward one-sided shadow is < 8. Hence:

    8 is in W   <=>   every periodic point obtained by periodising a one-sided initial window of
                      the itinerary of 8 (forward or backward) is strictly below 8 on the real line,

and 8 in W implies that 8 escapes (if 8 has period L the length-L forward shadow equals 8).
PROVED. The right-hand side holds for all windows up to length 1,500,000 in both directions
(EVIDENCE, `out/cocycle_8_1500000.txt`: min_{1<=n<=1.5e6} S_n(8) = 0.1699 at n = 3,
min S_{-n}(8) = 0.4055 at n = 1). The converse "8 escapes => 8 in W" needs the distortion sum of
5.4(c) to stay below log(T^k(8)/8); it is not proved.

## 6. What goes wrong for 8 (OPEN, with the exact stall)

* Every condition defining W, D_tau or Z(8) < infinity is a condition on the whole infinite
  itinerary. Finitely many conditions describe a clopen set, and every clopen set containing 8
  contains periodic rationals, which are outside D_tau (Theorem 4). The rational periodic shadows of
  perm_1932_s8.md even match 8 in the real metric on any finite segment. So no finite computation
  places 8 in W; one needs an argument about the infinite future.
* By 5.4 and 5.5, "8 in D_tau" is equivalent (up to the slow-growth gap of 5.4(c)) to "8 escapes".
  The six-adic system turns the question into: is the integer point 8 a point of the full-measure,
  meager set D_tau? Nothing in ergodic theory distinguishes a given point of a countable set from
  the rest: the integers have measure zero, and the integers on known cycles are not in D_tau while
  (conjecturally) the others are.
* For which integers can membership be PROVED? None, for any sibling map T_D: membership of a
  point of (1/D)Z in D_tau implies that its orbit is infinite (5.4(b)), and no infinite orbit is
  known for any T_D. Membership of the 20 nonzero integers on the four known cycles (and their
  negatives) is DISPROVED by 5.4(a), and more generally for every periodic integer; Section 7 lists
  all periodic integers of period <= 15600.
* EVIDENCE that the height is the "right" one on integers: for all 1980 integers n <= 2000 that do
  not return within 2000 steps, the position of the minimum of S(n) on [-2000, 2000] coincides with
  the position of the minimum of the real orbit segment; 97 of them (8, 14, 40, 64, 80, 82, ...) lie
  in the horizon-2000 version of W, i.e. are orbit minima. [integers_W.py]
* Values for 8 (EVIDENCE, converged to 9 digits by 5000 steps): log(h_+(8)/8) = 0.024806846,
  log(h_-(8)/8) = -0.010478527, so the forward and backward real shadows converge to
  rho_+ = 8 - h_+ = -0.2009 and rho_- = 8 - h_- = 0.0834; Z_N(8) = 11.7462 for N = 1.5e6 (the
  mean of Z over W is 1/mu(W) = 20.09).

**Proposition 6.1 (how typical 8 looks, PROVED given the finite computation).** Let U be the
cylinder of points of Z_6 whose itinerary agrees with that of 8 on [-N, N), N = 1,500,000 (a clopen
set: a residue class modulo 3^N 2^{E'_N}). Then

    mu(W | U) >= 1 - e^{-S_N(8)} - e^{-S_{-N}(8)} >= 1 - 10^{-36000},

since S_n(8) > 0 for 1 <= |n| <= N, S_N(8) = 83981.19 and S_{-N}(8) = 88482.84
(out/cocycle_8_1500000.txt; with N = 10^7, S_N(8) = 564957.9 and S_{-N}(8) = 587732.0, giving
10^{-245000}, out/cocycle_8_10000000.txt), and by the Lundberg bound of Theorem 3(e) a walk at height s ever
reaches (-infinity, 0] with probability at most e^{-s}, independently in the two directions. So
all but a proportion 10^{-36000} of the 6-adic points that share this window with 8 lie in the
wandering set and have infinite orbits. This says nothing about 8 itself: U also contains the
periodic shadows of perm_1932_s8.md, which form a null set. Test on a known cycle: for 44 and any
N >= 12 the same computation gives mu(W | U) = 0, because S_{12}(44) = 19 log 2 - 12 log 3 < 0 is
already inside the window. The statement separates 8 from the known cycles only through data that
a cycle of period > N would also produce. [Rev. R1] It is also weak in itself: only countably many
points of Z_6 are periodic, so "most points of U lie in W" says little beyond the positivity of a
random-walk survival probability; the PROVED label refers to the inequality, given the exact
values of S_{+-N}(8) (recomputed exactly by REFEREE1 to N = 1.5e6).

## 7. Periodic points: shadowing spectrum and counting (PROVED finite facts and EVIDENCE)

**Complete enumeration (PROVED by exhaustive computation, words.c).** All 3^L words for every
L <= 22 (about 4.7e10 words). The integer periodic points of T with period <= 22 are exactly 0 and
the elements of the four known cycles and their negatives.

**Classification of cycles of T (PROVED, cyclesG.c).** A positive cycle of length L with R rises and
minimum m satisfies |ln lambda| <= R/(4m - 1) (rise distortion, as in perm_1932_s8.md), so
m <= (1 + R/|ln lambda|)/4. Maximised over L <= 15600 this gives m <= 35,316,059 (computed per L
in long double with a safety margin). Testing every candidate minimum up to the bound of its
admissible L: **the only positive cycles of T of length <= 15600 are (1), (2 3), (4 5 7 9 6) and the
12-cycle through 44** (out/cyclesG_D1_L15600.txt, 43 min on a loaded 12-core machine;
out/cyclesG_D1_L3000.txt is the quick version). Negative cycles are their mirrors and there are no
mixed-sign cycles of T (a sign change needs 0 < n < 1/4).

**Siblings T_D (PROVED, cyclesD.c + census_D.py).** For every D <= 1000 prime to 6 the complete list
of cycles of T_D of length <= 200 (positive by the minimum bound with D/(4m-D); mixed-sign cycles by
starting at every positive n < D/4 with branch 1, since that is the only way to cross from positive
to negative values). For L <= 22 these lists agree exactly, for every D, with the counts derived
from the complete word enumeration by Moebius inversion (two independent methods).

**Family theorems (PROVED).**
* F1. For L >= 1 and F with 2^{2L-F} < 3^L, all binom(L,F) 2^{L-F} words with F falls give points of
  (1/D)Z for D = 3^L - 2^{2L-F} < 3^L. Taking F = ceil((2 - log_2 3)L) + 1, T_D has at least
  (binom(L,F) 2^{L-F} - L 3^{L/2})/L cycles, which is > D^{0.98} for all large L. So the number of
  cycles of T_D is not bounded in D, and any per-D heuristic must carry the factor gcd(N, D).
* F2. A cycle of T_D whose reduced denominator is exactly D is r_w for some word w; there are at
  most 3^{L+1}/2 words of length <= L. Hence for any c < 1 the number of D <= X for which T_D has a
  cycle of exact denominator D and length <= c log_3 X is at most (3/2) X^c = o(X).
* F3. For fixed L, the average over D <= X prime to 6 of the number of points of (1/D)Z of period
  dividing L tends to sum_{|w|=L} 1/d_w, d_w the reduced denominator of r_w (multiples of d have
  density 1/d among integers prime to 6). This is computed exactly for L <= 22 (SUMG lines).

**Tests of the counting heuristic (EVIDENCE).**
* For T: sum over L of the expected number of cycles (both signs) of (H) is 14.82, of which 11.52
  comes from L <= 12 (where there are actually 9 cycles: 0, +-1, +-(2 3), +-5-cycle, +-12-cycle) and
  3.28 from 13 <= L <= 200 (beyond 200 the remainder is below 0.02). The classification above finds
  none for 13 <= L <= 15600: Poisson probability about e^{-3.3} = 0.04.
* For T_D, D <= 1000, 23 <= L <= 200: 1881 cycles found against 2657 predicted by (H) with the gcd
  correction; for 3 <= L <= 22: 5323 against 6388. The largest single cases match well
  (D = 467: 236 found, 238.9 predicted; T_5137 at L = 53: 2262 cycles = 2 x 1130 positive + 2
mixed-sign, against 2381.1 predicted; stored in out/cyclesD_L53_D5137.txt [Rev. R1: the first
version had no stored source for this number]), but the
  per-D dispersion is too large for Poisson (sum (a-h)^2/h = 572 over 333 values of D) and D with
  small factors 11, 23 (for example D = 11 at L = 53: 0 found, 5.1 predicted) are under-represented.
  The exact averages F3 for L <= 22 differ from the uniform-numerator prediction by factors 0.85 to
4.1 (below it at L = 7 and 17) [Rev. R1: "exceed" was wrong].
  So (H) has the right order of magnitude but is not exact: the numerators C_w are not
  equidistributed modulo the divisors of 3^L - 2^E. None of this decides the orbit of 8.

**Shadowing spectrum (EVIDENCE, words.c, window_shadows.py).**
* Over all words of length L <= 22, the distance from 8 to the closest periodic point of period
  dividing L is 7, 5, 3.8, 4.3, 0.077, 2.7, 0.014, 0.014, 1.8e-3, 6.2e-4, 6.5e-3, 4.2e-4, 6.3e-4,
  1.5e-5, 2.1e-5, 4.4e-6, 2.0e-7, 5.4e-7, 6.8e-8, 6.2e-9, 9.7e-9, 1.1e-8 for L = 1, ..., 22:
  3^{-L} times a factor between about 19 (L = 5) and about 2000 (L = 6: 1940; L = 11: 1157;
  L = 13: 1005), median about 100. [Rev. R1: the first version said "between 10 and 400", which
  the stored SHAD records contradict; the density remark drawn from it is withdrawn.] None equals 8.
* **[Rev. R1, corrected]** The quantity |y-8|_inf |y-8|_2 |y-8|_3 = |C - 8N|_{6'}/|N| is the
  defect |C - 8N|_{6'} over |N|. The word that *minimises* it among all words of length L (the
  JOINT record of words.c) has defect 1 exactly at L = 1, 3, 4, 5, 9, 10, 12, 14, 21, 22 (L <= 22).
  Words of defect 1 exist at other lengths too: L = 2 (y = 2) and L = 7 (12 words, all with
  N = 139, for example y = 1110/139; REFEREE1 said 13, the exact count is 12) [revision1_check.py
  R2]. Only 5 of the 10 records (L = 3, 5, 10, 21, 22) begin with the forward itinerary
  2 2 0 1 1 2 2 1 2 1 1 1 0 ... of 8; the others begin 0, 2000, 2002..., 2102... and 0021..., and ties
  between records are broken arbitrarily by the threads. The first version said the optimum is
  attained at exactly these lengths "mostly by words that begin with the itinerary of 8"; both parts
  are withdrawn as stated. What remains: at those lengths the best joint approximation of 8 by
  periodic rationals is as good as the product formula allows, and it is never 0 (no return).
* Window shadows of 8 itself (Prop. 5.2) sit at real distance about 7 from 8 (log10 distance about
  0.85, i.e. near rho_+ and rho_-), except at near-collisions of the forward and backward orbit:
  among L <= 3000 the closest is L = 236 (B = 177, F = 59, Delta = +-1), at distance 0.039, and the
  others below distance 0.1 recur with period 665 (L = 901, 1566, 2231, 2896), the resonance
  2^{1054} ~ 3^{665}. A return of 8 is exactly Delta = 0 for some split.

## 8. Orbit minima have density at most mu(W) (PROVED; equality is EVIDENCE)

Call n >= 1 an *orbit minimum* if T^k(n) >= n for all k in Z. Every orbit of positive integers
has exactly one minimum (cycles included), so the number of distinct T-orbits meeting [1, X] equals
the number of orbit minima <= X.

**Theorem 8.** The set of orbit minima has upper natural density at most
mu(W) = 0.0497795590... . Hence the number of distinct T-orbits meeting [1, X] is at most
(mu(W) + o(1)) X. The same bound holds, with the same constant, for every sibling T_D on the
positive integers.

*Proof.* Fix H >= 1 and put delta_H = min{|E log 2 - k log 3| : 1 <= k <= H, k <= E <= 2k} > 0.
Forward steps multiply a positive integer by at least 2/3 and backward steps by at least 1/2
(T^{-1}(m) >= (3m-1)/4 >= m/2), so all heights T^i(n), |i| <= H, are at least 2^{-H} n. By the
distortion estimate of 5.4(c), |log T^k(n) - log n - S_k(n)| <= H/(3 * 2^{-H} n - 1) for
1 <= |k| <= H, which is < delta_H <= |S_k(n)| once n >= n_0(H). For such n, T^k(n) != n and
sign(T^k(n) - n) = sign(S_k(n)) for 1 <= |k| <= H. So every orbit minimum n >= n_0(H) lies in
W_H = {S_k > 0 for 1 <= |k| <= H}. The set W_H is clopen: membership of an integer depends only on
n mod 3^H 2^{2H} (H forward digits; H backward digits use at most 2H binary digits). The density of
the integers in a union of residue classes equals its Haar measure, so the upper density of the
orbit minima is at most mu(W_H) = U_H^+ U_H^-. Since W_H decreases to W, mu(W_H) -> mu(W), and
ladder.py gives mu(W) <= U_1500^+ U_1500^- = 0.049779559077... For T_D (acting on n, i.e. T on n/D) the distortion term is D H/(3 * 2^{-H} n - D) and the same
argument applies with W_H replaced by {n : n/D in W_H}; W does not depend on D. [Rev. R1] The
reduction to residues uses that D is prime to 6, so n -> n/D is a bijection of Z/(3^H 2^{2H}) and
{n : n/D in W_H} is again a union of residue classes of Haar measure mu(W_H)
[revision1_check.py R3 checks this exactly for H <= 4 and D in {1, 5, 7, 11, 25, 467}]. QED

**Orbit count for T_D [Rev. R1, REFEREE1 (C)].** For T every orbit of a positive integer stays
positive, so the count corollary holds as stated. An orbit of T_D through a positive integer can
change sign and then has no orbit minimum in the sense above. It cannot reach 0 (a fixed point),
so it contains a forward crossing: either a positive m < D/4 with branch 1 (T_D(m) = (4m - D)/3 < 0;
branches 0 and 2 keep positive values positive) or, by oddness, a negative m > -D/4 with branch 2.
Distinct orbits have distinct crossing points, so there are at most 2 floor(D/4) <= D/2
sign-changing orbits. Hence the number of distinct T_D-orbits meeting [1, X] is at most
(mu(W) + o(1)) X + D/2 (PROVED). [REFEREE1 counted only the first kind of crossing and wrote D/4;
an orbit that is negative in the past and positive in the future need not have a crossing of the
first kind, so D/2 is the safe bound.]
[sixadic_check.py item 6 verifies density(W_H cap Z) = U_H^+ U_H^- exactly for H <= 4]

**EVIDENCE for equality.** Among n <= 10^7, the number that are minima of their orbit segment
{T^k(n) : |k| <= 3000} is 497,646, density 0.049765 (Haar prediction 0.049780, binomial standard
error 0.000069); at 10^5 and 10^6 the densities are 0.04995 and 0.049957. For every n <= 10^7 the
real minimum of the segment and the cocycle minimum (membership of W_3000) coincide, although the
proof only guarantees this above n_0(H). [minima.c; out/minima_1e7_H3000.txt]

A matching lower bound (positive density of orbit minima, i.e. at least c X distinct orbits
through [1, X]) is OPEN. It would follow if integers in W_H that later fail W had density tending
to zero, which is a statement about returns after arbitrarily long times, the same obstacle as for 8.
It would imply that T has infinitely many orbits, which does not seem to be known either.
