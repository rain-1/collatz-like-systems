# Referee report: `README.md` (polynomial analogue of the 1932 permutation)

Referee: independent pass, 29 Nov 2026. I did not edit the author's files. My check script is
`referee_check.py`, written from scratch. It imports neither `pmap.py` nor
`check_poly1932.py`.

**Overall verdict: the theorem as stated is fully proved.** I re-derived every step by hand and
found no mathematical error. Five fixes are needed, all of them wording: one degree statement is
false at the zero polynomial, the text says "fixed points" when there is exactly one, the linear
bound is stated without its computation, one argument in a Remark is muddled, and the text
overstates what `pmap.py` shows. No fix changes the theorem.

## Verdicts by item

| # | item | verdict |
|---|---|---|
| 1 | P is well defined and a bijection (source partition, target partition, branch bijections, Q = 0, the zero polynomial) | CONFIRMED |
| 2 | branch probabilities 1/2, 1/4, 1/4 and mean degree change +1/4 for P and for P^{-1} | CONFIRMED |
| 3 | "small cycles (for example the fixed points ...)" | CONFIRMED_WITH_FIX |
| 4 | fixed-point identities for branches a and b | CONFIRMED |
| 5 | A_k is a polynomial of degree N_k - 1 | CONFIRMED (one line missing, see below) |
| 6 | the a-run: induction, the formula for f_j, g^{2N} = (1+u)^3, the Frobenius identity, f_N = B_k | CONFIRMED |
| 7 | the b-run and its endpoint A_{k+1} | CONFIRMED |
| 8 | the three starting steps from t^3 | CONFIRMED |
| 9 | branch a raises the degree by exactly one, branch b keeps it | CONFIRMED_WITH_FIX |
| 10 | degree after n steps is at least 3n/4 - 6 | CONFIRMED_WITH_FIX (true, but the argument is only sketched) |
| 11 | branch c never used; degree never decreases; the orbit is infinite | CONFIRMED |
| 12 | Remark 1 (S is forward invariant and does not contain t^3) | CONFIRMED_WITH_FIX |
| 13 | Remark 2 (Frobenius mechanism; no integer counterpart) | CONFIRMED (the last sentence is a heuristic) |
| 14 | Remark 3 (avoiding a branch; the integer analogue) | CONFIRMED (a heuristic, correctly hedged) |
| 15 | Remark 4 (three other matchings) | CONFIRMED_WITH_FIX |
| 16 | nothing is claimed about the integer problem | CONFIRMED |
| 17 | `check_poly1932.py` | CONFIRMED (one misleading comment) |

## Details

**1. Bijection.** The source classes are f(0) = 0, f = 1 mod t^2 and f = 1 + t mod t^2. They are
the residues {0, t}, {1} and {1+t} mod t^2, so they partition F_2[t].

The residues mod g^2 are 0, 1, t and 1+t. Since g = 1+t, the residues 0 and 1+t are the
multiples of g. The other two, 1 and t, have h(1) = 1, and they differ mod g^2 because
1 + t = g is not divisible by g^2. So the target classes gF_2[t], 1 + g^2F_2[t] and
t + g^2F_2[t] partition F_2[t].

Each branch Q -> g^e Q + r is a bijection from F_2[t] onto r + g^e F_2[t], and Q is read off
uniquely from f. The edge cases:

* Q = 0 is allowed in each branch: P(0) = t, P(1) = 1 and P(1+t) = 0.
* The zero polynomial lies in branch a and maps to t.
* The preimage of 0 is 1 + t.

Nothing is lost at these points.

**2. Drift.** Forward, branches a, b and c have probabilities 1/2, 1/4 and 1/4. When Q ≠ 0 their
degree changes are +1, 0 and -1, so the mean is +1/4. Backward, the target classes of a, b and c
have probabilities 1/4, 1/4 and 1/2, and the degree changes of P^{-1} are -1, 0 and +1. The mean
is again +1/4.

For the inverse, the "low coefficients" that set the probabilities are the residues mod g^2,
which are the Taylor coefficients at t = 1. They are not the coefficients at t = 0. This is a
heuristic statement in any case.

**3. Fixed points.** P has exactly one fixed point, f = 1. The other candidates are not
polynomials:

* branch a would need f = t^2/c;
* branch c would need f t^2 = g(f + 1 + t), that is f = g^2/c.

*Fix:* replace "the fixed points" with "the fixed point 1". `pmap.py` shows cycle lengths
1, 4, 5, 7, 14 and 16 for this map among seeds below 40.

**4. Fixed-point identities.** Branch a: phi = t^2/(t + g^2) and t + g^2 = 1 + t + t^2 = c,
which is correct. Branch b: P(f) - 1 = g^2 (f-1)/t^2, which is correct. The referee script checks
both identities, cleared of denominators, on every f of degree below 14 in each class.

**5. A_k.** c divides t^3 + 1, so t^{N_k} = 1 mod c, and t^2 + g = c. This shows A_k is a
polynomial.

*Missing line (add it):* the numerator has degree N_k + 1, because N_k >= 6 > 2. So
deg A_k = N_k + 1 - 2 = N_k - 1.

**6. a-run.** The induction is sound:

* If f_0, ..., f_{j-1} are all in class a, the affine conjugacy gives
  f_j - phi = (g^2/t)^j g t^N / c.
* f_j = P^j(A_k) is a polynomial.
* For j < N, c f_j = t^2 + g^{2j+1} t^{N-j} = 0 mod t. Since c(0) = 1, t divides f_j.

At j = N, c f_N = t^2 + g^{2N+1}. The identities used are all correct in characteristic 2:

* g^{2N} = (1+t)^{12·2^k} = (1+t^2)^{6·2^k} = (1+t^{2^{k+2}})^3;
* (1+u)^3 = 1 + u + u^2 + u^3;
* c^{2^m} = 1 + t^{2^m} + t^{2^{m+1}}.

So c f_N = c + g u c^{2^{k+2}}, which gives f_N = B_k. The run is also maximal: B_k = 1 mod t, so
the next step is not branch a.

**7. b-run.** u = t^{2^{k+2}}, so t^4 divides u and B_k = 1 mod t^2. The j-th iterate is
1 + g^{2j+1} t^{M-2j} c^{M-1} with M = 2^{k+2}. For j <= M/2 - 1 we have M - 2j >= 2, so the
iterate stays in class b. After M/2 = 2^{k+1} steps:

* g^M = 1 + u;
* (1+u)(1+u+u^2) = 1 + u^3;
* c + g + g u^3 = t^2 + g t^{12·2^k}, and 12·2^k = N_{k+1}.

So the endpoint is A_{k+1}. This run is maximal too, because A_{k+1}(0) = 0.

**8. Start.** By hand:

* P(t^3) = (1+t^2)t^2 + t = t + t^2 + t^4.
* P(t + t^2 + t^4) = (1+t^2)(1+t+t^3) + t = 1 + t^2 + t^5.
* P(1 + t^2 + t^5) = (1+t^2)(1+t^3) + 1 = t^2 + t^3 + t^5.

The branches are a, a, b. Finally, (t^2 + t^3 + t^5)(1 + t + t^2) = t^2 + t^6 + t^7, so the last
value is A_0. Correct.

**9. Degrees.** For f = tQ with Q ≠ 0, deg(g^2 Q) = deg f + 1 >= 2 > deg t. So branch a raises the
degree by exactly one, also for small f such as f = t. The only exception is f = 0, where
P(0) = t takes the degree from -inf to 1. Branch b keeps the degree for every f in its class,
including f = 1. Branch c lowers it by one except at f = 1 + t.

*Fix:* write "branch a raises the degree by one (for f ≠ 0)". The orbit never meets 0, since
its degree is at least 3, so the proof is unaffected. The referee script checks these degree
statements exhaustively on degree below 18.

**10. Linear bound.** The step count to A_k is n_k = 3 + Σ_{i<k} 8·2^i = 8·2^k - 5, and
deg A_k = 6·2^k - 1 = 3n_k/4 + 11/4. Along an a-run the degree rises by 1 per step, which is
faster than 3/4. Along a b-run the degree is constant and n ends at n_{k+1}, where equality
with 3n/4 + 11/4 holds again. The steps n = 0, 1, 2 give 4·deg - 3n = 12, 13, 14. Hence
**deg P^n(t^3) >= 3n/4 + 11/4 for all n >= 0**. This is sharper than the stated 3n/4 - 6, so the
stated bound is true.

*Fix:* the README's "which gives the linear bound" is a sketch. Add the computation above, and
optionally state the sharper constant. The referee script confirms min(4·deg - 3n) = 11 over
300000 steps.

**11. Infinitude.** The block decomposition covers every step, so branch c is never used and
the degree is nondecreasing. The degree reaches N_k - 1 at A_k for every k, so it is unbounded,
and therefore the orbit is infinite. Correct.

**12. Remark 1.** S = {P^n(t^3) : n >= 1} is trivially forward invariant. Also deg P(t^3) = 4 and
degrees never decrease along the orbit, so no element of S has degree 3, and t^3 is not in S.

The first parenthetical, "never returns to degree 3 with that value", is muddled: the orbit
never returns to degree 3 at all. The second argument, that an infinite orbit never repeats, is
sound, and it does not even need bijectivity.

*Fix:* replace the parenthetical with "deg P^n(t^3) >= 4 for n >= 1". Also note that S is simply
the forward ray of an infinite orbit, which `../rigidity/README.md` already observes is always a
separator. "Explicit" here means only that the closed forms describe S. Nothing is claimed, and
nothing should be read, about S being automatic.

**13. Remark 2.** Both Frobenius identities are correct, and the run lengths do double. "Powers
of 2 and 3 never nearly coincide in this way" is an informal heuristic, not a statement. I
suggest labelling it as such.

**14. Remark 3.** This remark is carefully hedged. It says the exact-time connection
proposition in `../../results/perm_1932_s8.md` does not exclude the behaviour for a single
integer. That is accurate: the proposition produces some integers in a residue class, never a
specific one such as 8.

The correspondence between "branch c" and "one residue class mod 3 or mod 9" is loose, because
all integer source classes have depth 1 for the prime 3. It is acceptable as a heuristic.

**15. Remark 4.** Two parts are correct:

* Of the six matchings, the two that send source a to gQ preserve the degree, so every orbit is
  finite. The other four, which send a to g^2Q + 1 or g^2Q + t, have drift +1/4 in both
  directions. So "three other matchings" is correct.
* They are explicitly labelled "not proved here". That is honest.

*Fix:* "`pmap.py` ... shows structured non-periodic orbits for each" overstates what the script
does:

* it only reports seeds below 40 that reach degree 3000 within 20000 steps;
* it does not look at the structure of an orbit;
* its "injective on 2^12" test checks injectivity only;
* the quoted seed t + t^3 + t^5 + t^6 + t^7 = 234 is outside its range.

Reword to "`pmap.py` lists them and finds growing orbits for small seeds; the structured orbits
below were found separately".

*Numerical evidence (mine, evidence only).* I ran 200000 steps for each matching below. Labels
give the targets of the sources (tQ, t^2Q+1, t^2Q+1+t), with G = gQ, A = g^2Q+1 and B = g^2Q+t.
In every case the branch word settles into the same pattern as the theorem: a-runs of 6·2^k
alternating with runs of length 2·2^k of the degree-preserving branch, and the degree-lowering
branch never appears after step 100.

| matching | seed | branch word from the start | degree after 200000 steps |
|---|---|---|---|
| ABG (README's example) | 234 | a^2 b a^6 b^2 a^12 b^4 ... a^24576 b^8192 a^49152 b^16384 ... | 167240 |
| ABG | 886 | a^6 b^2 a^12 b^4 ... | 167243 |
| AGB | 502 | a^6 c^2 a^12 c^4 ... | 167242 |
| BGA | 684 | a^6 c^2 a^12 c^4 ... | 167243 |

In each of these three matchings the degree-preserving branch has a polynomial fixed point,
just as branch b has the fixed point 1 here:

* ABG, branch b: 1 + t^2 + t^3;
* AGB, branch c: 1 + t + t^2;
* BGA, branch c: 1 + t + t^3.

This supports "the same argument should apply", but I did not prove it. In a scan of seeds below
2^14 in 4000 steps, these structured orbits are the exceptions: a typical growing orbit has about
2500 branch changes in 4000 steps, against 16 to 19 for the structured ones.

**16. Integer problem.** The header states that nothing is claimed about the orbit of 8 and
that it stays open. Remarks 2 and 3 only offer heuristics. Confirmed.

**17. Author's check.** `python3 check_poly1932.py` exits 0 and prints "degree after 200000 steps:
167236". That value matches the closed form: n_14 = 131067 and deg A_14 = 98303, and
68933 further a-steps give 167236.

One misleading comment: section 3 of the script says "no repetition", but no repetition test is
performed (the variable `seen_small` is unused). The README does not rely on it.

## Referee check (`python3 referee_check.py`, exit 0, about 2.5 s)

The script checks the true map as follows:

* **Bijectivity, by a method that uses no inverse.** It runs over all 2^18 polynomials of
  degree below 18. P is injective there, and each branch lands in its claimed target class,
  tested through h(1) and h mod (1+t^2). Every polynomial of degree below 17 is hit; a preimage
  has degree at most deg h + 1, so this covers that range.
* **Degree changes.** Exact degree changes for each branch, and the values at 0, 1 and 1+t.
* **Fixed-point identities.** Both identities, on every f of degree below 14.
* **Closed forms for k = 0..10.** c·A_k = t^2 + g t^{N_k}, deg A_k = N_k - 1,
  g^{2N} = (1+u)^3 and c^{2^{k+2}} = 1+u+u^2. Both runs hold, with their exact lengths and both
  maximal.
* **Direct orbit.** 300000 steps from t^3, compared letter by letter with the predicted word
  aab a^6 b^2 a^12 b^4 .... P^{n_k}(t^3) = A_k at n_k = 8·2^k - 5 for k <= 8. The degree is
  nondecreasing, the degree after 300000 steps is 234468, and min(4·deg - 3n) = 11.

Every one of the nine mutations is detected:

| mutation | first failure |
|---|---|
| branch a constant t -> 1+t | wrong target class |
| branch b constant 1 -> t | not injective |
| branch c target gQ -> gQ + 1 | not injective |
| other matching (a -> g^2Q+1, b -> g^2Q+t) | wrong target class |
| N_k = 6·2^k + 3 | start does not end at A_0 |
| N_k = 3·2^k | start does not end at A_0 |
| b-run length 2^{k+1} - 1 | b-run end ≠ A_{k+1} |
| b-run length 2^{k+2} | b-run breaks at step 2 |
| B_k exponent c^{2^{k+2}} | P^N(A_k) ≠ B_k |

## Fixes needed (all wording; the theorem stands)

1. "the fixed points" -> "the fixed point 1" (there is exactly one).
2. "Branch a raises the degree by one" -> add "for f ≠ 0" (P(0) = t). This does not affect the
   orbit.
3. Add the line deg A_k = (N_k + 1) - 2, and the computation for the linear bound:
   deg P^n(t^3) >= 3n/4 + 11/4, with equality at n_k = 8·2^k - 5. This implies the stated
   3n/4 - 6.
4. Remark 1: replace the muddled parenthetical with "deg P^n(t^3) >= 4 for n >= 1".
5. Remark 4: `pmap.py` finds growing orbits for small seeds but does not show structured
   orbits, and the seed 234 is not in its range. Reword. Optionally cite the evidence table
   above.

Optional: label the last sentence of Remark 2 as a heuristic, and fix the "no repetition"
comment in `check_poly1932.py`.
