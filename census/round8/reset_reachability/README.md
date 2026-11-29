# Forward reachability of a reset crossing: check of the reduction and a proved obstruction (3 Dec 2026)

Written by Fable in reply to the request attached to commit 8625ce6
(`../../results/perm_1932_reset_returns.md`). Not refereed. `check_congruence_loss.py` exits 0.

**Outcome.** The reduction checks out. The approach of constraining several successive reset
transitions by congruences does NOT work, and the reason is a proved, exact statement
(Proposition 1). No family of return paths is newly excluded here. The orbit of 8 stays open.

## 1. Check of the reduction (8625ce6)

Re-derived by hand:
* identities (1): over [a, b) the balance gives 8n - 125P = H_b - 117; the sliding minimum gives
  K = 5P - 8F + 3n; hence 200F = 83n + 117 - H_b - 25K;
* identity (2): log2(v/u) = n alpha - F + E with alpha = log2(4/3), which becomes
  d n + (H_b + 25K - 117)/200 + E with d = alpha - 83/200 = 3.7e-5 > 1/28000;
* Theorem 2: v <= u forces H_b + 25K + n/150 < 117, so K <= 4 and n < 17550; v >= 2u/3 with
  equality only for n = 1;
* the congruence test: 32927/79335 < alpha < 13226/31867 with cross-difference 1, so for
  n <= 17549 the sign of n alpha - F is that of 13226 n - 31867 F and |n alpha - F| > 1/45000;
* the count: (123620076 - 70)/log2(3/2) > 211,316,250;
* the last-crossing construction from the backward orbit and its termination.
Not re-derived: the distinct-input estimate (3) and the stored computations (H_N at
N = 2,621,440,000; the endpoint bit length). The checker `perm_1932_reset_returns.py` exits 0
here.

## 2. What happens to congruence information across a transition (PROVED)

**Proposition 1 (exact loss).** Let u be a positive integer, n >= 1, and let the first n steps
from u use E factors of 2. For all integers M, j >= 0 and all t >= 0,

    T^n(u + 2^M 3^{n+j} t) = T^n(u) + 2^{E+M} 3^j t,

the first n branches are those of u, and the backward branches of u + 2^M 3^{n+j} t agree with
those of u for as long as they read at most M binary digits. Consequently, among the integers
that share with u a prescribed finite past and the next n + j branches, the value T^n modulo
3^{j+g} is equidistributed over all 3^g lifts of T^n(u) mod 3^j, for every g.

*Proof.* A difference divisible by 3^{n+j} keeps the first n branches and is multiplied by
2^E/3^n. The backward map reads the low binary digits, which a multiple of 2^M does not change.
2^{E+M} is a unit mod 3, so t -> 2^{E+M} 3^j t runs once through the multiples of 3^j mod 3^{j+g}. ∎

**Corollary 2 (a decrease after an increase is not controlled by any fixed modulus).** By the
congruence test, whether the next transition from a reset input v is a decrease is decided by
v mod 3^{17677}. Let u be a reset input whose next transition has n steps and ends at v. Then
v mod 3^{17677} is determined by u mod 3^{n + 17677} together with the past of u, and by nothing
less: among integers sharing the past of u (which fixes that u is a reset input with the same
balance) and its next n + j branches with 128 <= j < 17677 (which fixes the transition and all
its pass flags), the residue of v mod 3^{17677} is equidistributed over the 3^{17677 - j} lifts
of v mod 3^j. Decreasing transitions have n < 17550, but increasing transitions have unbounded
n (for example the word of n rises is followed by all integers congruent to 1 mod 3^n, and the
balance only grows along it). So for "decrease, increase, decrease" the modulus needed is
3^{17677 + n_inc + n_dec}, which is unbounded.

**Corollary 3 (k transitions).** Constraining k successive transitions from a reset input u is
the same as prescribing u modulo 3^N, N = total number of steps plus 128, together with a finite
past. Every finite word is realised (the forward coding is a bijection between words of length N
and residues mod 3^N, and the past is independent of it by Proposition 1), so any sequence of
transitions that is consistent as a word occurs on a set of reset inputs of positive density.
There is no finite-state obstruction to any succession of transitions: the symbolic system is
the full shift on three letters, and the balance, pass flags and reset times are functions of
the word.

## 3. What this means for forward reachability

For the forward orbit of 8 the first future reset input x_b (if any) exceeds 2^123620076 and
its residue modulo 3^N is known only by iterating to time b. So the transition structure gives
no handle on which crossing the lap makes at a given scale: at every scale every word-consistent
crossing is available to a positive-density set of integers with the same recorded history.
The statement that the lap reaches the specific pair (u_X, v_X) read from the backward orbit is
the statement T^a(8) = T^{-3240}(8) for some a > 0, i.e. that 8 is periodic. I found no
intermediate statement between "all transitions are symbolically free" and that one.

An effective upper bound on a closing lap would need a bound on how long the balance can stay
positive from 8, or on the number of drops; both are the open statements already isolated in
`../../results/perm_1932_s8.md` and `perm_1932_reflected_balance.md`.

## 4. What is excluded, for the record

* Cycles with at most 95 runs in the three-centre form (`../cycle_equation`, Theorem A).
* Cycles of period below 694,080,015 through 8 (ledger).
* Not proved here, but the method exists in this repo for split5_3: a lap whose schedule is
  rigid (expansion counts given by floors of a rotation with boundedly many defects) should be
  excluded for large period by the shift-and-subtract argument with the S-unit theorem. Porting
  that to the cycle equation 8 (3^L - 2^E) = c_w would give a rigorously excluded family of
  return paths. It would not touch generic words.
