# Handoff: results relevant to the 1932 permutation (26 Dec 2026)

This is a short map for outside collaborators, not a proof of infinitude. It
distinguishes existing repository results, pending draft PRs, and recovered
scheduled research summaries whose original code is not currently available.
No historical priority is asserted; project calculations are AI-assisted.

## Existing work worth reviewing

Start with the [research ledger](perm_1932_ledger.md), not the entire census.
For the map P(3q)=2q, P(3q+1)=4q+1, P(3q+2)=4q+3:

* [Leading binary digits and rational thresholds](perm_1932_s8.md#four-leading-binary-digits-along-the-original-orbit).
  The logarithmic significand evolves by a fixed irrational rotation plus
  a small rounding error. The exact window classification gives a sharp
  24-term bound for visiting all eight four-bit prefixes outside the first
  three cycles; 17 terms suffice except at seven starts that precede 8.
  The limiting prefix frequency on an infinite orbit is logarithmic;
  comparison against any given rational threshold is decidable even
  without deciding whether the seed returns.
* [Exact rational cycle and integer obstruction](perm_1932_s8.md#a-rational-cycle-with-the-183-bit-word-and-its-exact-integer-obstruction).
  Positive rational periodic points can match arbitrary finite two-sided
  histories, real proximity and prescribed congruences. This is a useful
  obstruction to arguments relying solely on such data. Conversely,
  whole-cycle closeness to integers can force integrality.
* [Pass-count method](perm_1932_pass_renewal.md) and
  [reflected balance](perm_1932_reflected_balance.md): a finite 128-step
  local test gives necessary frequency conditions on any returning lap.
  Arbitrarily long good prefixes alone are not a proof. The main ledger
  records exact period lower bounds (3,115,852,751 as of its checkpoint)
  and the rational and integer finite-continuation obstructions.
* [Kernel and smooth-rise results](perm_1932_s8.md#exhaustive-classification-of-ambiguous-kernel-pairs)
  give further arithmetic tests for cycles.

Plasma's [1932-permutation problem page](https://github.com/plasma-ai/collatz/blob/main/wiki/problems/collatz/collatz_1932_permutation/_index.md)
and [L14486](https://github.com/plasma-ai/collatz/blob/main/wiki/theory/models_computation/L14486_residue_mixing_and_valleys_of_the_1932_permutation/_index.md)
already establish residue mixing, a partition obstruction and valley
constraints. The contributions above are more promising to compare than
repeating our congruence-mixing result. The scan was deliberately limited.

## Pending contributions already on GitHub

* [PR #2](https://github.com/rain-1/collatz-like-systems/pull/2):
  all-iterate residue-graph classification for the 1932 map and a related
  map, with finite-path lifting and the distinction from a fixed integer
  realizing an infinite path. Credits DomTheDeveloper's submission.
* [PR #3](https://github.com/rain-1/collatz-like-systems/pull/3):
  three-rule affine universality, small-movement reversible construction,
  and a paired forward/backward branch-count estimate for 8. Its exact
  finite verifier and proof note are in the PR, not the default branch.

For the latter estimate, let f_j=P^j(8), b_j=P^(-j)(8), and D_k be the
number of rises on the first k forward edges minus the number of odd
inputs on the first k backward edges. The draft bounds the signed
logarithmic error

    |log(f_k*b_k/64) - D_k*log(2)|
      < 1.112 + 0.058 max(0, log(k/(2*10^12)))

on simple two-sided segments with k>343. It derives that for
1<=k<=2*10^12, D_k=0 iff P^k(8)=8, with D_k positive otherwise;
for k<=10^20, D_k<=0 forces a return within 18 of 2k (positive exponent).
These are reported computer-assisted results of the draft, not a
10^20-step computation or an infinitude proof. See its limitations.

## Further scheduled research (archival recovery)

Earlier scheduled checkpoints (superseded by the larger period bound in
main's ledger): 28 Nov reported L>=273,062,864 from 40 million forward
and 200 million backward steps, with independently matched backward
endpoint of 16,990,746 bits. Artifact: collatz8_2026-11-28.zip,
inverse_recursive.cpp. 5 Dec reported L>=1,250,345,503 using the same
forward depth and one billion backward steps plus a Diophantine gap
certificate (reported parameters Q=2^100, T=210345502, p=630138897,
q=397573379); the full billion-step endpoint was not independently
reproduced. Artifacts: collatz8_2026-12-05.zip, gap_certificate.py,
bit_budget.cpp and gap_certificate.log. These summaries are archived
for provenance; the definitions and proofs of the numerical parameters
need the original files. No substantive 12 Dec report was recovered.

### 19 and 26 Dec localization research

The scheduled research reports describe removing the first 100,000
steps in each direction and studying the remaining connecting path of
a hypothetical cycle. The original ZIPs, full proof notes and verifiers
were not recoverable in the current workspace or Library search.
The following is a transcription of the reported results, NOT a new
verification. Do not rely on their numerical constants until the
original certificate and phase-count calculation are recovered.

19 Dec: the report used the logarithmic correction bound
|E| < (3/2) sum_j 1/(z_j-1) over expanding-run minima z_j, and
reported that a cycle of period <=10^12 needs an additional minimum
below 2^80. If the remaining connecting path stays above 2^78,
only four values of a phase parameter L (559, 487, 568, 587)
were reported to survive; the exact parameter definition and proof
need recovery. Do not interpret these as candidate full periods.

26 Dec: define weighted low-minimum occupation

    W_H = sum_{z_j < H} (H-z_j)/(z_j-1).

The report gives the estimate

    |E| < [3(89t+82K+205)+1968 W_H] / [41(32(H-1)-6)]

where t is the connecting path length and K is determined by the
endpoint bit lengths. The precise definition of K and the exact
phase obstruction are missing from the recovered summary. The
reported necessary lower bounds for a hypothetical period <=10^12:

| H | Strict lower bound on W_H |
|---|---:|
| 2^80 | 3,564,477,375 |
| 2^81 | 83,035,015,522 |
| 2^82 | 241,976,091,815 |
| 2^84 | 1,195,622,549,576 |
| 2^90 | 81,301,925,001,514 |

The report also gives the following conditional minimum counts:

| Connecting path never below | Minima below 2^80 | Minima below 2^84 |
|---|---:|---:|
| 2^60 | 3,400 | 71,265 |
| 2^64 | 54,391 | 1,140,236 |
| 2^70 | 3,484,338 | 72,979,464 |
| 2^74 | 56,579,006 | 1,168,741,496 |
| 2^78 | 1,188,159,126 | 18,978,135,708 |
| 2^79 | 3,564,477,376 | 38,568,469,342 |

The original report attributes these numbers to exact lattice
calculations and two counting formulations, but the code is unavailable
here. Source: Original Collatz Orbit of 8 scheduled research,
[conversation](https://chatgpt.com/c/6b0a213f-527c-83eb-8fcc-09a50966de64).
Original artifact names: collatz8_2026-12-19.zip (refined_phase.py,
crosscheck.py); collatz8_2026-12-26.zip (README.md, localization.py,
weighted.py, crosscheck_local.py, localization.log).
The source conversation link may not be accessible to external readers.

### Independently checkable elementary occupation inequality

Here is a self-contained piece that can be used without the missing
phase calculation. On a consecutive rising block starting at z>1,
write its inputs x_i (i=0,...,r-1). Since P(x)-1 >= (4/3)(x-1)
on either rising branch, x_i-1 >= (4/3)^i(z-1). Its natural-log
error relative to the product of the nominal slopes is

    E_run = sum_i log(1 + sigma(x_i)/(4*x_i)),

with sigma=+1 or -1. By |log(1+u)| <= |u|/(1-|u|),

    |E_run| <= sum_i 1/(4*x_i-1)
            < (1/(4*(z-1))) sum_i (3/4)^i
            < 1/(z-1).

Falling steps have exactly zero log error. Summing over rising blocks
gives |E| < sum_j 1/(z_j-1) for a path with at least one rising step;
a truncated initial rising block is counted using its actual first
input, which need not be a local minimum. For R rising blocks and
H>1, splitting this sum at H yields

    sum_j 1/(z_j-1) <= (R + W_H)/(H-1),

because for z<H the equality
1/(z-1) = [1+(H-z)/(z-1)]/(H-1) holds, and for z>=H the
summand is at most 1/(H-1). Thus a lower bound on |E| can force
either many blocks or positive weighted occupation. This elementary
bound is independent of the reported numerical theorem above.
On a cyclic lap above one, all starts are local minima and distinct;
they are even and not divisible by three.

The remaining problem is to obtain a contradictory upper bound on
low-minimum occupation or an independent fixed-seed obstruction.
Neither this elementary inequality nor the recovered numerical claims
settles the orbit of 8.
