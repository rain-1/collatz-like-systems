# Round 8, lens "cycle equation": cycles of the 1932 permutation in run form (29 Nov 2026)

T(3q) = 2q, T(3q+1) = 4q+1, T(3q+2) = 4q+3. Known cycles: (1), (2 3), (4 5 7 9 6), and the
12-cycle through 44. The question is whether the orbit of 8 is infinite.

**Outcome: NEW_THEOREMS. The orbit of 8 is still undecided.** The main result (Theorem A) is a
complete list of all positive cycles with at most 95 runs. It is the analogue for T of the
Simons–de Weger "m-cycle" results for 3x+1. I also certified a no-return range of 150 million steps
in each direction, so a cycle through 8 has period above 3·10^8 (Theorem C). Theorem B gives a
bound on the period that does not come from iteration alone. The gain it gives is small, and
Section 4 explains why.
Not refereed. Every finite claim has a script that exits 0 and is built so it can fail.

## Results

| id | statement | status | check |
|---|---|---|---|
| A | Every cycle of T in the positive integers other than (1) that has **at most 95 runs** is one of (2 3) [2 runs], (4 5 7 9 6) [4 runs], or the 44-cycle [9 runs] | PROVED (Matveev's theorem, statement checked in the source; plus an exact enumeration of 1.13·10^11 candidate minima) | `check_theoremA.py`, `check_rem2.py`, `runs/r95/` |
| A1 | Effective finiteness for each r: an r-run cycle has period L <= Lmax(r) and minimum <= N0(r), both explicit (table below) | PROVED | `bounds.py` |
| A2 | The same theorem and algorithm for the sibling maps T_D(y) = D·T(y/D) (cycles with minimum > D). Brute force agrees with the enumerator for 16 values of D. No brute-force cycle violates the bounds (10 values of D) | PROVED for each D / tested | `brute_check.py`, `tests/` |
| A3 | Iteration-free consequence: a cycle through 8 has at least 96 runs. It also satisfies L <= Lb(r, 8) (about e^{0.155 r}), so r >= about 6 log L | PROVED | `bounds.py` |
| C | No return of 8 within **150,000,000** steps forward or backward. A cycle through 8 has period **L > 300,000,000** and at least **193,746,884** runs | PROVED (exact GMP computation, cross-checked) | `fastorbit.c`, `compare_fb.py`, `orbit/` |
| B | Not iteration alone: the closing identity applied to the unknown part of the cycle gives **L >= 301,143,193**, which is 1,143,193 more than iteration gives | PROVED (the gain is 0.4%) | `diophantine.py`, `tests/test_theoremB.py` |
| D | The closing identity (sum over rises of log(1 ± 1/(4n)) = L log 3 − E log 2) cannot by itself rule out a cycle through 8. For every tolerance it is satisfied by a set of periods of positive density | PROVED (short argument) | — |
| G | A sufficient inequality: every integer cycle has L <= κ log(min). Any κ < 1.4·10^8 would prove that 8 escapes. The known integer cycles have L/log(min) <= 3.61. Sibling cycles of T_D (D <= 301) reach 33.8, so no argument that ignores integrality (D = 1) can prove it with a small κ | OPEN / EVIDENCE | `siblings/` |

## 1. Run form and the closing identity

**Lemma N (normal form).** PROVED (fact (N) of the brief; rechecked for 2 <= x < 3·10^5 in
`check_theoremA.py`). Take x >= 2. Let c ∈ {0, 1, −1} with x ≡ c mod 3, let k = v_3(x − c) >= 1 and
let x = c + 3^k m. Then T^j(x) = c + 2^{aj} 3^{k−j} m for 0 <= j <= k, with a = 1 if c = 0 and
a = 2 otherwise, and T^k(x) has a different centre. A *run* is such a block of k steps. Every orbit
of x >= 2 is a sequence of runs. A cycle with r runs has run starts N_1, ..., N_r, centres c_j,
lengths k_j, and

    N_j − c_j = 3^{k_j} m_j,   N_{j+1} − c_j = 2^{A_j} m_j,   A_j = a_j k_j,   L = Σ k_j,   E = Σ A_j.

The 2-adic maximality condition is automatic: it follows from the link equations (checked by hand,
case by case on the pair of centres). Every cycle other than (1) has r >= 2.

**Lemma M (the minimum).** PROVED. The minimum n of a cycle C ≠ (1) is the start of a run with
centre ±1. Proof: inside a run about c = ±1 the heights satisfy x_{j+1} − c = (4/3)(x_j − c), so
they increase when x_j > c. Inside a run about 0 they decrease. So a minimum is the last point of a
falling run or the first point of a rising run. In both cases it is a run start. It cannot start a
falling run, because the next point 2n/3 would be smaller.

**Lemma Λ (closing identity).** PROVED. Put Λ = E log 2 − L log 3. Multiplying
m_{j+1}/m_j = (N_{j+1} − c_j) 3^{−k_{j+1}} / ((N_{j+1} − c_{j+1}) 2^{−A_j}) around the cycle gives

    Λ = Σ_{j} log( (N_j − c_{j−1}) / (N_j − c_j) ),

so |Λ| <= Σ_j log((N_j+1)/(N_j−1)) <= 2r/(n − 1), since the N_j are distinct and at least n >= 2.
Λ ≠ 0 because 2^E ≠ 3^L. With θ = log_2 3 we have |Λ| >= log 2 · ||Lθ||, where ||·|| is the
distance to the nearest integer.

**Lemma G (growth along runs).** PROVED. Suppose a run starts at x <= X. Then its length satisfies
k <= floor(log_3(X+1)) (because 3^k divides x − c and 0 < x − c <= x + 1), and its end y satisfies
y + 1 <= (4/3)^k (X + 1). Backwards: if a run ends at y <= Y, its start satisfies
x + 1 <= (3/2)^{floor(log_2 Y)} (Y + 1). Put u = log_2(height + 1). One run then changes u by at most
u -> u + floor(u/θ)(2 − θ) forwards and u -> u + floor(u)(θ − 1) backwards. The start of run j of an
r-run cycle with minimum n = N_1 is reached from n by j − 1 runs forwards and by r + 1 − j runs
backwards. Hence

    L <= Lb(r, n) := Σ_{j=1}^r floor( min(uF_{j−1}, uB_{r+1−j}) / θ ),   uF_0 = uB_0 = log_2(n+1),

and in closed form L <= Γ_r · log_3(n+1), with Γ_r = Σ_j min((2/θ)^{j−1}, θ^{r+1−j}) ≈ e^{0.1545 r}.
(The forward factor per run is 2/θ = 1.2619. The backward factor is θ = 1.585. They balance at
j ≈ 0.66 r.)

## 2. Theorem A: finiteness for fixed r, and all cycles with at most 95 runs

**External theorem (Matveev, in the form of Bugeaud–Mignotte–Siksek, Annals of Math. 163 (2006),
Theorem 9.4; I checked the statement in the PDF of that paper).** Let L be a number field of degree D,
α_1..α_n nonzero elements, b_i rational integers, B = max|b_i|, Λ' = α_1^{b_1}···α_n^{b_n} − 1 ≠ 0,
and A_j >= max{D h(α_j), |log α_j|, 0.16}. If L is real, then
log|Λ'| > −1.4·30^{n+3} n^{4.5} D^2 (1 + log D)(1 + log B) A_1···A_n.
We use n = 2, D = 1, α = 2, 3, A_1 = log 2, A_2 = log 3, B <= 2L (since E <= 2L). This gives
log|2^E 3^{−L} − 1| > −C (1 + log 2L) with C = 5.87·10^8. If |Λ| < 1/2 then |Λ| >= |e^Λ − 1|/2,
so log|Λ| > −C(1 + log 2L) − log 2.

**Theorem A1 (effective finiteness).** PROVED. Take an r-run cycle with minimum n >= 3. By Lemmas
Λ, G and Matveev, L log 3/Γ_r <= log(n+1) <= log(4r) + log 2 + C(1 + log 2L). This forces
L <= Lmax(r), where Lmax(95) = 3.5·10^17 (values for each r in `bounds.py`). For L <= Lmax(r) the
best-approximation property of the convergents p_k/q_k of θ gives ||Lθ|| >= ||q_kθ|| for
L < q_{k+1} (Khinchin, *Continued fractions*, Thms 16–17; quoted from memory, standard).
So n <= 1 + 2r/(log 2 · ||q_kθ||) for the largest q_k <= Lb(r, n). Taking the largest admissible
value over k gives the explicit bound N0(r) on the minimum of every r-run cycle:

| r | 2 | 5 | 12 | 15 | 34 | 48 | 74 | 84 | 95 |
|---|---|---|---|---|---|---|---|---|---|
| N0(r) | 77 | 4,789 | 23,478 | 687,221 | 3,737,376 | 1.49·10^9 | 1.21·10^10 | 4.84·10^10 | 1.13·10^11 |
| limiting q_k | 5 | 53 | 306 | 665 | 15601 | 190537 | 10781274 | 53715833 | 225644606 |

The convergents are computed in 400-digit decimal arithmetic (ln is correctly rounded). Their
signs are checked by exact integer comparison of 3^q and 2^p for q <= 10^5, and their distances
are rechecked at a second precision.

**Theorem A.** PROVED. Every positive cycle other than (1) with at most 95 runs is (2 3), (4 5 7 9 6)
or the 44-cycle.

*Proof.* By A1 the minimum n of such a cycle is at most NMAX = max_{r<=95} N0(r) = 112,868,648,266.
By Lemma M it is a run start with n ≢ 0 mod 3. `enum_cycles.c` follows every such n run by run. It
stops when one of the following happens:
1. a run ends below n, so n is not the minimum;
2. the orbit returns to n, and a cycle is recorded;
3. 95 runs have been completed;
4. the number of steps already taken plus an upper bound on the remaining steps is below the least
   admissible period Llo(n).

Llo(n) is the least convergent denominator q_k with ||q_kθ|| <= 2·95/((n−1) log 2). Every L < Llo(n)
violates Lemma Λ. The remaining-steps bound is the forward chain of Lemma G from the current height.
It is capped by the mixed forward–backward chain to the minimum n (table REM2, long double with a
10^{-12} upward margin, spot-checked against exact decimals in `check_rem2.py`). Heights are exact
128-bit integers, and an overflow guard at 2^125 never fired. The whole range was covered in 113
chunks (`runs/r95/out_*.txt`), and exactly the minima 2, 4, 44 came back. ∎

*Tests that can fail.* (i) `brute_check.py` lists the cycles of T_D step by step, with no normal
form and no pruning. For D = 1, 5, 7, ..., 47 and up to 10 runs its list matches the enumerator's
list exactly (`tests/c_D.txt`, `tests/b_D.txt`; T_13 has 11 such cycles and T_23 has 19).
(ii) `tests/theorem_vs_brute.py` checks every brute-force cycle with minimum <= 4·10^5 (or 2·10^5)
and <= 12 runs for ten values of D. Each one satisfies min <= N0_D(r) and L <= Lb(r, min), and
min/N0 stays below 0.04. (iii) `check_theoremA.py` includes mutations: a missing cycle, a
coverage gap and a wrong convergent sign are all detected.

*Why r0 = 95.* Going further is only a matter of CPU time. The next thresholds are N0 ≈ 2·10^12
for r <= 112 (about 3 CPU-days at the measured speed), then ≈ 2.4·10^13 for r <= 120. The minimum
bound grows like r · q_{k+1} where q_k ≈ Γ_r log N0. Since Γ_r ≈ e^{0.155 r}, N0 grows exponentially
in r, so the method reaches cycles with a few hundred runs at most. It does not approach the ~10^8
runs that a cycle through 8 needs.

**Corollary A3 (no iteration used).** PROVED. A cycle through 8 has at least 96 runs. Its minimum
is 8, so Lemma G gives L <= Lb(r, 8). For example Lb(95, 8) = 24,905,221 and Lb(112, 8) = 343,270,320.
Asymptotically Lb(r, 8) ≈ e^{0.1545 r}, which means r >= about 6.5 log L. This is the run-form,
unconditional version of the drop bound of `results/perm_1932_s8.md`. Combined with Theorem C it
gives only r >= 112. That is far weaker than the run count of the window itself.

## 3. Theorem C: certified no-return range (direct iteration)

`fastorbit.c` (GMP) advances in blocks. Forwards: x = 3^40 q + r gives
T^40(x) = 2^{E(r)} q + T^40(r), with the branch word read from r in 128-bit arithmetic. Backwards:
x = 2^62 q + r gives up to 40 inverse steps at once. One block costs one pass over the number
instead of forty. A block whose start is above 8·(3/2)^40 (forwards) or 8·2^40 (backwards) cannot
contain 8, because T(x) >= 2x/3 and T^{-1}(x) >= x/2. Below those heights the program takes single
steps and compares each iterate with 8.

Cross-checks: block mode and single-step mode give bit-identical states after 300,000 steps in
both directions. They also agree with a pure-Python implementation after 20,000 steps, and in run
counts and fall counts after 300,000 steps. Resuming from a saved checkpoint reproduces the state
bit for bit.

Results (`orbit/fwd_150M.log`, `orbit/bwd_150M.log`, `orbit/compare_fb.txt`). The forward run took
1853 s and the backward run 1246 s, on a heavily loaded machine.

| direction | steps | final bit length | returns to 8 | run boundaries | branch-0 steps | min bit length at block ends after step 10^6 |
|---|---|---|---|---|---|---|
| forward x_i = T^i(8) | F = 150,000,000 | 12,262,810 | 0 | 99,997,842 | 49,992,818 | 80,665 |
| backward y_j = T^{-j}(8) | B = 150,000,000 | 12,737,284 | 0 | 93,749,041 | 74,992,905 | 85,222 |

The branch frequencies are 0.3333 forwards and 0.5000 backwards, matching the Haar measures of
fact (S). The window as a whole has 124,985,723 falls in 3·10^8 steps, which is within 15,000 of
(5/12)·3·10^8.

**Theorem C.** PROVED. If T^L(8) = 8 with L >= 1, then L > F + B = 300,000,000. *Proof.* L > F,
because no forward iterate up to F equals 8 (in particular no RETURN line). If F < L <= F + B, then
x_F = T^F(8) = y_{L−F} with 1 <= L − F <= B. `compare_fb.py` uses the per-checkpoint bit ranges of
the backward run. Only one interval of a million steps can come within 100 bits of
bits(x_F) = 12,262,810: steps 144,000,034 to 145,000,019. It replays that interval from the saved
state and compares 2,365 iterates exactly with x_F, with no hit. The replay ends in the logged state
(same bit length and low 64 bits). Every other block lies more than 100 bits away and has at most
40 steps, each changing the bit length by at most 1, so it cannot contain x_F. ∎

**Runs.** The cycle contains the contiguous branch-digit segment d(y_B) ... d(y_1) d(x_0) ...
d(x_{F−1}). Here d(y_1) = d(12) = 0 differs from d(x_0) = d(8) = 2. So
r >= 99,997,842 + 93,749,041 + 1 = 193,746,884.

## 4. Theorem B: what the closing identity adds, and why it is little

Write x_F = T^F(8) and y_B = T^{−B}(8). Suppose 8 has period L = F + B + L'; Theorem C gives
L' >= 1. The unknown part of the cycle is the path z_0 = x_F, z_1, ..., z_{L'} = y_B. Multiplying
the exact step factors (2/3 on a fall, (4/3)(1 ± 1/(4z)) on a rise) gives

    β := log(y_B/x_F) = L' log(4/3) − F' log 2 + S,   F' >= 0 the number of falls on the path,
    |S| <= Σ_{rises} 1/(4z − 1) <= 1/(4x_F − 1) + Σ_{z=1}^{L'} 1/(4z − 1) <= 3.9  (L' ≈ 10^6),

because the z_i are distinct positive integers. No exclusion of small integers is needed: the
harmonic bound is already negligible. So L' >= (β − |S|)/log(4/3), and
β = 328,879.7368... since y_B has 474,474 more bits than x_F.

**Theorem B.** PROVED. A cycle through 8 has period L >= F + B + 1,143,193 = **301,143,193**
(`diophantine.py`, exact decimal bounds; exit 0).

*Tests.* `tests/test_theoremB.py` applies the same inequality, with the T_D analogue of the
harmonic bound, to every point of 717 known cycles: (2 3), (4 ...), the 44-cycle, and the sibling
cycles of T_D for D <= 301 with minimum in (D, 100D]. It tries 527,132 splits F + B < P, using the
true value of L'. There are 0 violations. The test can fail: dropping the error term S (setting the
tolerance to 0) gives 31,904 violations. Weakening the slope log(4/3) by 5% gives none, so the test
is sensitive to the error term, not to the slope.

Using the integrality of F' as well does not help. F' = (L' log(4/3) − β + S)/log 2 must be an
integer. But the tolerance on S at L' ≈ 10^6 is a sizeable fraction of 1. So almost every L' passes,
and the least admissible value is still forced by F' >= 0, i.e. by the size bound above. The fall
frequency theorem of `results/perm_1932_s8.md` (2/5 < F/L < 5/12 on a cycle through 8) is the same
identity applied to the whole cycle. It adds nothing either. Checked: it leaves the bound unchanged.
As a by-product, `smallwin.c` shows that every n <= 10^6 outside W8 and the known cycles has a full
window of 3001 points (1500 steps each way) that avoids W8. Theorem B does not need this.

**Proposition D (limit of this method).** PROVED. For fixed real β and tolerance δ, the set of L
with ||(L log(4/3) − β)/log 2|| <= δ has asymptotic density 2δ, because log(4/3)/log 2 is irrational
(Weyl equidistribution). So the closing identity alone, applied to a cycle through 8, is satisfied
for a positive-density set of periods. It can only enforce size constraints such as Theorem B, and
the size of y_B/x_F is itself an output of iteration. The p-adic side gives nothing either. The
exact-time connection proposition of `results/perm_1932_s8.md` shows that 2-adic and 3-adic
constraints of a cycle through 8 are satisfiable for every long enough L. Any proof therefore has to
use the integrality of the heights along the whole unknown part. The rational shadows of
`results/perm_1932_s8.md` satisfy every local constraint and every identity used here. On a shadow,
Theorem A's bound min <= N0_D(r) is trivially satisfied, because min/D ≈ 8 while N0_D(r)/D >= 1 + 2r/log 2.

## 5. The missing inequality (item 4)

Theorem A bounds the minimum of a cycle in terms of its number of runs, min <= N0(r). That is
the wrong direction for 8: its minimum is fixed at 8 and its run count is unknown. A proof needs the
reverse type of statement. One sufficient form:

**(G_κ)** every positive integer cycle satisfies L <= κ · log(min).

For a cycle through 8, Theorem C gives L > 3·10^8, so (G_κ) with κ < 1.44·10^8 proves that 8
escapes. Data (`siblings/test_G.py`, `siblings/test_G2.py`):

* Integer cycles: L/log(min) = 2.89, 3.61, 3.17 for the cycles through 2, 4, 44 (the largest
  possible value for cycles with at most 95 runs, by Theorem A).
* Sibling maps T_D, D <= 301 prime to 6, every cycle with minimum in (D, 100D], no run limit. Write
  A = D·min in lowest terms. Then L/log A reaches **33.8** (D = 241, A = 2168, L = 260), and values
  above 15 are common (D = 79, 43, 7, 145, 11). For rational shadows of 8, L/log A stays near 1,
  because their denominators grow with L.

So (G_κ) is consistent with the data for any κ >= 3.7 on D = 1. It fails for a uniform small κ over
all T_D: the sibling maps with small D have long cycles with small minima. No proof of (G) can treat
D = 1 like a general D. Only κ ≈ 10^8 is needed, and the sibling data stay far below that, but I
have no proof of any (G_κ). In the gcd language of fact (S), (G) says that gcd(c_w, 3^L − 2^E)
cannot be nearly all of 3^L − 2^E once L is large compared with log(c_w/(3^L − 2^E)). This is a
statement about prime factors of 3^L − 2^E, and it is beyond current methods.

## Where each attempt stalled

* (1) Fixed r: done to r = 95. The obstruction to going further is the exponential growth of N0(r)
  (Section 2). To reach the 10^8 runs of a cycle through 8, one would need a bound on L in terms of
  r that is polynomial rather than exponential. Lemma G is close to sharp for chains with small
  cofactors, and Baker applied link by link gives no better bound.
* (2) Cycles through 8: everything beyond iteration comes from the archimedean identity, which
  turns size information from iteration into 1.1 million extra steps (Theorem B), and nothing more
  (Proposition D). The drop-counting bound is now unconditional in the run form (A3), but it is
  only logarithmic: r >= about 6.5 log L.
* (3) Iteration: 1.5·10^8 steps each way. The cost is quadratic in the number of steps.
  Subquadratic block evaluation (divide and conquer over 3^J for J of the size of the number) would
  allow about 10^9.
* (4) (G_κ) is stated and tested. It is not proved.

## Files

* `cf.py` — continued fraction of log_2 3 (400 digits).
* `bounds.py` — Lb, Γ_r, Matveev cutoff, N0(r), for T and T_D.
* `gen_tables.py` — header for the enumerator (pruning tables, thresholds).
* `enum_cycles.c` — the exhaustive enumerator (D as a compile-time parameter).
* `runs/r95/` — outputs of the r <= 95 run.
* `check_theoremA.py`, `check_rem2.py`, `dump_rem2.c` — checks for Theorem A.
* `brute_check.py`, `tests/` — independent brute force on T_D.
* `fastorbit.c`, `orbit/*.log` — direct iteration.
* `diophantine.py`, `tests/test_theoremB.py` — Theorem B. `gen_w8small.py`, `smallwin.c`, `orbit/smallwin_1e6.txt` — the small-integer windows (by-product).
* `compare_fb.py`, `orbit/compare_fb.txt` — the forward/backward comparison of Theorem C. The backward checkpoint states (115 MB) were kept in the session scratchpad, not in the repo. `orbit/fwd_150M.raw` and `orbit/bwd_150M.raw` hold x_F and y_B (GMP raw format, 1.5 MB each).
* `siblings/` — data for (G).

## Prior work (literature check of 3 Dec 2026, `../../round9/literature/cycles_95.md`)

The closest prior result, missed in the first version: J. L. Simons, Acta Arith. 131 (2008), section
5, Lemma 23, classifies the cycles of the inverse map with at most 9 local minima, for any number
of runs. A cycle with r runs has at most r/2 local minima, so Theorem A is new only for cycles
with at most 95 runs and 10 to 47 local minima; the two classifications are incomparable. The
closing identity and the convergent argument go back to Shanks (1965) and Atkin (1966), who showed
there is no cycle of period below 200 other than periods 1, 2, 5, 12. Finiteness for each fixed r
already follows from Simons; what is new in A1 is the explicit constants and the absence of a
numerical search threshold.

## Revision after REFEREE1 of 29 Nov (applied by the coordinating session)

The referee confirmed Theorems A, A1, A3, B and C and found no gap or error. Label corrections:
* A2 (sibling maps T_D): read as "A1 is proved for every T_D; the enumeration was tested only for
  at most 10 runs and 16 values of D".
* Theorem C: the replay state needed to reproduce the 150-million-step run is not stored in the
  folder; reproducing it means re-running the iteration.
* Proposition D is a statement about identities of the closing type only.
* Cite Matveev's bound by the exact theorem number in the source used (Bugeaud-Mignotte-Siksek,
  Theorem 9.4); the best-approximation property is the standard Lagrange theorem.
