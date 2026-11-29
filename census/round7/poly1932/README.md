# A polynomial analogue of Collatz's 1932 permutation with a provably infinite orbit (29 Nov 2026)

Status: PROVED below; exact check `check_poly1932.py` exits 0. Written by Fable outside the
prover/referee loop. An independent referee confirmed the theorem (`REFEREE.md`, own script
`referee_check.py` with nine mutation tests); its five wording fixes are applied below. This is a statement about
a permutation of F_2[t]. It says nothing about the integer problem (the orbit of 8 under the 1932
map), which stays open.

## The map

Collatz's permutation sends 3q, 3q+1, 3q+2 to 2q, 4q+1, 4q+3: three classes for the prime 3 are
matched with three classes for the prime 2, of depths 1, 2, 2. Over F_2 take t and g = 1 + t as
the two primes. They have the same size, so to get a map that is not degree-preserving the three
source classes have depths 1, 2, 2 for t and are matched with target classes of depths 2, 2, 1
for g:

    P(tQ)           = g^2 Q + t        (degree + 1)        branch a
    P(t^2 Q + 1)     = g^2 Q + 1        (degree unchanged)  branch b
    P(t^2 Q + 1 + t) = g Q              (degree - 1)        branch c

**P is a bijection of F_2[t].** The source classes (f = 0 mod t; f = 1 mod t^2; f = 1 + t mod t^2)
partition F_2[t]. So do the target classes: multiples of g; f = 1 mod g^2; f = t mod g^2 (the
last two are the two classes that are 1 mod g, since t = 1 + g). Each branch is a bijection
from its source class onto its target class.

Under uniformly distributed low coefficients the branches a, b, c have probabilities 1/2, 1/4,
1/4, so the mean degree change is +1/4 per step. For the inverse map the target classes have
probabilities 1/4, 1/4, 1/2 and degree changes -1, 0, +1, again +1/4. So, like the 1932 map,
P expands on average in both time directions, and has small cycles (it has exactly one fixed
point, the polynomial 1, and short cycles found by `pmap.py`).

## Theorem

The orbit of t^3 under P is infinite. Explicitly, with N_k = 6·2^k, u_k = t^{2^{k+2}} and
c = 1 + t + t^2, put

    A_k = (t^2 + g t^{N_k})/c,          B_k = 1 + g u_k c^{2^{k+2} - 1}.

Then t^3 -> (a) -> (a) -> (b) -> A_0, and for every k >= 0

    A_k  --(branch a, N_k times)-->  B_k  --(branch b, 2^{k+1} times)-->  A_{k+1}.

Branch c is never used, the degree never decreases along the forward orbit, deg A_k = N_k - 1,
and the degree after n steps is at least 3n/4 + 11/4 (the referee's sharp form, with equality
at n = 8·2^k - 5; the first version stated the weaker 3n/4 - 6).

## Proof

All identities are in F_2(t). Let phi = t^2/c.

**Branch maps about their fixed points.** If f = 0 mod t then P(f) = (g^2/t) f + t, and
phi = (g^2/t) phi + t because t + g^2 = c. Hence P(f) - phi = (g^2/t)(f - phi). If f = 1 mod t^2
then P(f) - 1 = (g/t)^2 (f - 1).

**A_k is a polynomial of degree N_k - 1.** t^3 = 1 mod c and 3 | N_k, so
t^2 + g t^{N_k} = t^2 + 1 + t = 0 mod c. The numerator has degree N_k + 1 and c has degree 2.

**The a-run.** A_k - phi = g t^{N}/c with N = N_k. Suppose the first j steps from A_k all use
branch a. Then the j-th iterate is f_j = (t^2 + g^{2j+1} t^{N-j})/c. It is a polynomial (P maps
polynomials to polynomials), and c f_j = 0 mod t for j < N, so f_j(0) = 0 and the next step again
uses branch a. So all of the first N steps use branch a, and

    c f_N = t^2 + g^{2N+1} = t^2 + (1+t)(1+u)^3 ,   u = u_k,

because g^{2N} = (1+t^2)^{3·2^{k+1}} = (1 + t^{2^{k+2}})^3. Since (1+u)^3 = 1 + u(1+u+u^2) and
1 + u + u^2 = c^{2^{k+2}} (Frobenius), c f_N = c + g u c^{2^{k+2}}, that is f_N = B_k.

**The b-run.** B_k = 1 mod t^2 since t^4 | u. If the first j steps from B_k use branch b, the
j-th iterate is 1 + g^{2j+1} t^{2^{k+2} - 2j} c^{2^{k+2}-1}, which is 1 mod t^2 for j < 2^{k+1}.
So the first 2^{k+1} steps use branch b and end at
1 + g^{2^{k+2}+1} c^{2^{k+2}-1} = 1 + g(1+u) c^{2^{k+2}-1}. Multiplying by c:
c + g(1+u)(1+u+u^2) = c + g(1+u^3) = t^2 + g u^3 = t^2 + g t^{N_{k+1}}, since
u^3 = t^{3·2^{k+2}} = t^{2 N_k}. So the endpoint is A_{k+1}.

**The start.** P(t^3) = t + t^2 + t^4, P of that is 1 + t^2 + t^5, and P of that is
t^2 + t^3 + t^5 = A_0, using branches a, a, b.

**Degrees and infinitude.** Branch a raises the degree by one for f != 0 (P(0) = t; the orbit
never meets 0) and branch b keeps it, so the
degree is nondecreasing and reaches N_k - 1 at A_k for every k. An orbit of unbounded degree is
infinite. The block from A_k to A_{k+1} has 8·2^k steps of which 6·2^k raise the degree, which
gives the linear bound. ∎

## Remarks

* The set S = {P^n(t^3) : n >= 1} is forward invariant and does not contain t^3: every point of
  S has degree at least 4. So for this permutation the separator exists; it is the forward ray
  of the orbit, and "explicit" means only that the closed forms describe it.
* The mechanism is the pair of Frobenius identities (1+t)^{2^m} = 1 + t^{2^m} and
  (1+t+t^2)^{2^m} = 1 + t^{2^m} + t^{2^{m+1}}. They make the orbit alternate between long runs
  of two branches whose lengths double. The integers have no counterpart: powers of 2 and 3
  never nearly coincide in this way.
* The orbit avoids one of the three branches for ever. For the integer map the analogous
  behaviour would be an orbit that never meets one residue class mod 3 or mod 9, which the
  exact-time connection theorem of `../../results/perm_1932_s8.md` does not exclude for a single
  integer but which is not expected.
* Three other matchings of the same source and target classes also give permutations with
  positive drift in both directions; `pmap.py` lists them. The referee's script shows, as evidence
  only, that each has seeds with the same alternating pattern for 200000 steps (for example
  t + t^3 + t^5 + t^6 + t^7 for the matching in which branch a adds 1 and branch b adds t). They
  are not proved here; the same argument should apply.
* Novelty (literature check of 3 Dec 2026, `../../round9/literature/poly1932.md`): PARTLY KNOWN.
  Explicit divergent trajectories of Collatz-type maps on F_2[x], with closed forms over 1+x+x^2,
  exponents 3·2^n and runs of doubling length, are due to Matthews and Leigh (1987) for
  non-injective maps. The proof device here is theirs. What was not found in the searches is the
  statement for a permutation analogue of the 1932 map. This is a note, not a standalone paper.

## Files

* `pmap.py` — the six matchings and a survey of their small orbits.
* `check_poly1932.py` — exact check: P and an explicit inverse agree on all 32768 polynomials of
  degree below 15; the closed forms A_k, B_k and both runs for k = 0..10 (the last block has
  6144 + 2048 steps); and a direct run of 200000 steps from t^3 in which branch c never occurs
  and the degree never decreases (final degree 167236).
