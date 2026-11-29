# The 1932 Collatz permutation and the orbit of 8

**Research ledger, 29 November 2026.** The question is whether a positive iterate of 8 equals 8. There are four known positive cycles. We can completely classify cycles under several different restrictions and prove statements about every future window of the orbit of 8. Its fate, the existence of even one infinite positive integer orbit, and the completeness of the four-cycle list remain open. This ledger covers the results in the project and identifies the external results it uses. [Lagarias's statement of the original problem](https://web.williams.edu/Mathematics/sjmiller/public_html/math/papers/pme100problemspart4formatted2.pdf) · [Simons on permutation cycles](https://arxiv.org/abs/2205.10582)

## 1. The map and its known orbits

On positive integers define
$$
T(3q)=2q,\qquad T(3q+1)=4q+1,\qquad T(3q+2)=4q+3.
$$
The three images are the even numbers, the numbers congruent to 1 modulo 4, and those congruent to 3 modulo 4. The inverse sends $2q$ to $3q$, $4q+1$ to $3q+1$, and $4q+3$ to $3q+2$. Some authors study this inverse, which reverses each cycle. A **fall** is a step from a multiple of 3. The other two branches are **rises**, including the fixed step at 1 by convention.

| Minimum | Period | One full lap in the forward direction | Falls |
|---:|---:|---|---:|
| 1 | 1 | 1 | 0 |
| 2 | 2 | 2, 3 | 1 |
| 4 | 5 | 4, 5, 7, 9, 6 | 2 |
| 44 | 12 | 44, 59, 79, 105, 70, 93, 62, 83, 111, 74, 99, 66 | 5 |

The orbit in question contains the segment
$$
38\to51\to34\to45\to30\to20\to27\to18\to12
\to\mathbf 8\to11\to15\to10\to13\to17\to23\to31.
$$
Its two-sided minimum is 8, since 1 through 7 are on other cycles. Bijectivity gives an exact dichotomy. Either 8 returns to itself or all its integer iterates, forward and backward, are distinct. In the second case $T^n(8)\to\infty$ as $n\to+\infty$ **and** as $n\to-\infty$, because each bounded interval contains only finitely many positive integers. On all of $\mathbb Z$ the rule is odd, so 0 is fixed and negative orbits mirror positive ones. [Seed 8](perm_1932_s8.md) · [Seed 44](perm_1932_s44.md) · [Inverse system](perm_1932inv_s8.md)

## 2. What we can classify completely

The three ways of measuring cycle complexity below count different things. In particular, a change from one rising branch to the other starts a new constant-branch run but creates no local minimum.

| Restriction on a positive cycle | Conclusion | Basis |
|---|---|---|
| At most two local minima on a nonconstant cycle | Only the cycles through 2 and 4 qualify. Each has one local minimum. | Simons, Corollary 11(a), applied to the inverse. The census also gives a one-minimum proof. |
| Period at most 15,600 | Exactly the four cycles above. | Project minimum-height bound and exhaustive search, including minima through 35,316,059. |
| At most 95 maximal cyclic runs of identical ternary branch digits, apart from the fixed point | Only the cycles through 2, 4 and 44, with 2, 4 and 9 runs. For each fixed run bound the list is effectively computable. | Project run bounds, Matveev and a finite enumeration through possible minimum 112,868,648,266. |
| At most seven distinct kernels, defined in §4 | Exactly the four cycles above. For any fixed kernel count bound the classification terminates. | Every primitive positive cycle with period $L$ and $K$ distinct kernels satisfies $L\le4K$. |
| An entire tail can be cut into packets of at most 146 steps, **each** with fall fraction $>4149/10000$ | The starting point belongs to the cycle through 2 or 44, and both cycles admit such partitions from every phase. | Analytic period and minimum bounds followed by an exact check. |

Simons also proves effective finiteness at each fixed number of local minima. The ledger uses the explicit unconditional list in Corollary 11(a). The later cases in that corollary leave candidate parameters. For the 146-step result the cutoff has an arithmetic explanation. There is an actual integer segment of 147 steps with 61 falls which exceeds the threshold and grows. Any cycle through 8 admitting such a partition with cap 147 would have to spend more than one quarter of its steps in the exceptional 147-step, 61-fall packets. The two large project enumerations have separate review records in §8. [Simons, Theorem 2 and Corollary 11](https://arxiv.org/pdf/2205.10582) · [One-minimum proof](../round2/literature/perm1932_1cycle.md) · [Kernel classification](perm_1932_s8.md#recovering-integer-heights-from-the-parts-coprime-to-6) · [Packet theorem](perm_1932_critical_weight.md)

## 3. What any cycle through 8 would have to do

- **Period and complexity.** The checked integer heights give **$L\ge 3{,}115{,}852{,}751$** and at least **1,841,327,565 maximal runs of identical branch digits** per lap. The separate bound from pass counts alone is $L\ge 2{,}776{,}309{,}374$ (§6). The earlier 150-million-step computation in each direction gave $L\ge301{,}143{,}193$ and at least 193,746,884 runs. [Two-sided height proof](perm_1932_pass_renewal.md#a-reverse-check-through-2621440000-positions) The earlier million-step and eight-million-step two-sided bounds were 2,010,985 and 18,749,325. [Earlier two-sided checker](../../collatz_8_handoff/scripts/collatz_1932_two_sided.cpp)
- **Fall frequency.** Put $\alpha=\log_2(4/3)=0.415037499278\ldots$. On every positive primitive cycle other than the four listed, $83/200<F/L<22/53$. On a cycle through 8 the much sharper inequality $|F/L-\alpha|\le(1+\ln L)/(3L\ln2)$ holds. This follows by summing the rounding costs over distinct integer inputs. Using the sharper rounding bound $|F/L-\alpha|\le\log_2(L)/(4L)$ from §6 and the new period lower bound puts the lap fall fraction within $2.6\times10^{-9}$ of $\alpha$. [Fall and rounding bounds](perm_1932_fall_counts.md) · [Lower endpoint](perm_1932_reflected_balance.md) · [Upper endpoint](perm_1932_critical_weight.md)
- **Drops between local minima.** A drop occurs when the next local minimum is lower than the current one. If $d$ is the number of drops and $J$ the total number of falls in those drops, the period has an effective bound polynomial in $J$ and at most exponential in $d$. For $d\le3,7,10$, respective period caps are 12,786, 1,985,293 and 125,920,020. The first 123 actual steps already contain eleven drops. No upper bound on the total number of drops in a closing lap is known. [Proof and exact recurrence](perm_1932_s8.md#a-period-bound-from-drops-between-successive-local-minima)
- **An exact closing equation.** A word of $k$ branches with $F$ falls acts as $(Qx+C)/3^k$, with $Q=2^{2k-F}$. For the actual prefix from 8, a return is equivalent to $C=8(3^k-Q)$. The rational periodic completion is $C/(3^k-Q)$. Integrality alone would allow a different starting integer. On a complete lap the numbers of heights divisible by $2^j$ and by $3^j$ agree for every $j\ge1$. The odd-to-odd induced map is also a permutation, and a return of 8 is equivalent to a return of 11 under that map. [Affine and conservation checks](../../collatz_8_handoff/scripts/research_checks.py) · [Odd-to-odd map](../../collatz_8_handoff/scripts/collatz8_odd_return.py)
- **Rotation schedules of falls.** A first-return lap read from 8 differs from every single rotation schedule in at least 214,218,663 fall/rise decisions, or 428,437,326 for the lap's own fall fraction as slope. Either rising branch is allowed throughout. In general a fixed minimum and a specified bound on cumulative fall discrepancy give an explicit upper bound on the period. On the part of a returning lap from the first future reset to the reset at 2142, at least 2,243 edits or internal piece boundaries are necessary even if each piece chooses its own slope. [Proofs and certificates](perm_1932_fall_schedules.md)

## 4. Arithmetic and leading digits on the entire orbit

**Prime factors.** Call a rise $x\to T(x)$ $B$-smooth when every prime dividing $xT(x)$ is at most $B$. A return of 8 is equivalent to ever taking a 5-smooth rise. Of the four such rises anywhere, only $20\to27$ is available on this orbit, and $27\to18\to12\to8$. The longest streak of 19-smooth rises, skipping intervening falls, is exactly **four if 8 escapes and seven if it cycles**. There are only 51 possible 19-smooth rising inputs outside the three smallest cycles. A 52nd occurrence on the forward path would prove a return. In **every** window of 65,536 consecutive rises from 8, at least 65,525 have an endpoint divisible by a prime greater than 19. For every fixed prime bound $B$, Størmer's theorem implies that an escaping orbit eventually takes only rises with some endpoint prime above $B$. There is also a sharp separation bound $\gcd(x,T^h x)\le4^h-3^h$ whenever the segment contains a rise. [Proofs and exact checks](perm_1932_s8.md#recognizing-a-return-of-8-by-its-prime-factors) · [Lehmer's smooth-pair tables](https://doi.org/10.1215/ijm/1256067456)

**Kernels.** At a rising input write $x=2^a u$, $T(x)=3^b v$, with $u,v$ coprime to 6. The next rising input is $2^b v$ and $3^{b+1}v=2^{a+2}u\pm1$. **Two consecutive kernels $u,v$ determine the exact integer input**, with the sole ambiguity $1\to1$ at inputs 1 and 2. On every infinite orbit, the number $K_N$ of distinct kernels seen in the first $N$ raw steps satisfies $\liminf K_N/N\ge\log_2 3-4/3>1/4$. The segment from 20 through 8 to 10 has kernels $5,1,11,5$. Any recurrence of one of its three ordered pairs at a different time forces a return. The open connecting path would have to lead from 10 back to 20. [Kernel proof and integer sieve](perm_1932_s8.md#exhaustive-classification-of-ambiguous-kernel-pairs)

**Four leading bits.** In every 24 consecutive terms of the orbit of 8, all eight four-bit prefixes $1000,\ldots,1111$ occur. The bound is sharp outside the three smallest cycles. Already 17 terms suffice everywhere on that domain except at the seven starts $38,51,34,45,30,20,27$, each missing exactly $1110$. These seven are predecessors of 8. Thus **8 escapes if and only if every forward 17-term window from 8 contains $1110$**. Short integers are padded on the right when reading their significands. [Proof and exhaustive exceptional list](perm_1932_s8.md#four-leading-binary-digits-along-the-original-orbit)

**Limiting frequencies.** For any binary prefix of length at least two with integer value $h$, its limiting frequency exists on every positive orbit. On an escaping orbit it is $\log_2((h+1)/h)$, and on a cycle it is its rational lap frequency. Comparison with *any given rational threshold* is decidable, with a finite computable list of exceptional cycles. In particular, one can list all positive cycles omitting any given finite binary prefix. For the prefix $11$, the limit on 8 is in $(83/200,22/53)$ in either outcome. Equality to the irrational $\alpha$ is equivalent to escape. The exact identity is
$$
\lfloor\log_2 Tx\rfloor-\lfloor\log_2 x\rfloor
=\mathbf1_{\text{prefix }11}(x)-\mathbf1_{3\mid x}.
$$
Thus leading-$11$ and fall fractions coincide on a lap. A growing orbit need not have the same two frequencies. [Frequency theorem and threshold algorithm](perm_1932_s8.md#deciding-rational-thresholds-for-leading-digit-frequencies)

**A global reformulation.** Among all positive starts, the number of $11$ prefixes in the next 65 terms is 26 or 27 with just five exceptions. The counts from $1,2,3,62,4055$ are respectively $0,32,33,28,28$. Since $T^{53}(4055)=8$ and the 65-window at $T^{12}(8)$ has 26, **8 escapes if and only if on every positive cycle the counts in any two 65-windows differ by at most one**. [Window classification](perm_1932_s8.md#a-property-of-finite-cycles-equivalent-to-escape-of-8)

**Changes of branch.** Write $d_i=T^i(8)\bmod3$. Fix any lag $q$ for which $T^q(8)\ne8$. In every window $[n,n+\lfloor cn\rfloor)$, with $c>\log_3(4/3)$, the count of disagreements between $d_i$ and $d_{i+q}$ inside the window tends to infinity with $n$. The total through $N$, divided by $\log N$, tends to infinity. In particular this is unconditional for ordinary branch changes and for every fixed lag below the period lower bound in §3. A hypothetical period itself would have no disagreements at its own lag. [Branch-change theorem](perm_1932_branch_changes.md)

## 5. Growth, frequency and escape tests

Let $F(N)$ count the falls in the first $N$ steps from 8. Each of the following implications has a proof. Their infinite-time hypotheses for 8 remain open.

| A sufficient condition | Reason |
|---|---|
| $F(N)\le2N/5$ for arbitrarily large $N$ | Every candidate cycle through 8 has a strictly larger lap fall fraction. |
| $D_k=k-F(k)-O_k$ is positive for all $k\ge1$, or is unbounded above, where $O_k$ counts odd heights among $8,T^{-1}8,\ldots,T^{-(k-1)}8$ | On a cycle $D_k$ is periodic and $D_L=0$. Positivity has been directly checked through 300,000. |
| $p_k=2^{2k-F(k)}/3^k\ge k^{3/2}$ for all $k\ge500$ | The normalized affine correction $r_k$ in $T^k8=p_k(8+r_k)$ stays positive by a convergent tail estimate. Even $p_k>1$ and $r_k>0$ each infinitely often, possibly at different times, suffice. |
| The forward ternary branch word is not eventually periodic, or the kernels seen are unbounded in number | Eventual periodicity of the branch word is equivalent to an integer return. A cycle has only finitely many kernels. |
| The forward leading-$11$ word eventually codes rotation by $\alpha$ at one fixed phase | Its limiting frequency would be irrational. The local word study reports agreement with one rotation phase on the first eight million forward steps. |

There are quantitative results even without a frequency law for 8. If the 40% condition fails, then for every sufficiently large $N$, at least $N/25$ of its first $N$ positions have **every** future prefix above $3/8$ falls. The set of all integers with this property has size $O(X^{\gamma(3/8)}/(\log X)^{3/2})$ up to $X$, where $\gamma(t)=\log_3(t^{-t}(2/(1-t))^{1-t})$ and $\gamma(3/8)=0.9965119\ldots$. Also, for a contiguous $N$-step segment with distinct inputs and all heights at most $X$,
$$
N\ll (\log X)^2+X^{\gamma_*}/\sqrt{\log X},\qquad \gamma_*=\gamma(\alpha)=0.98679466\ldots.
$$
The estimate also bounds the total population of all cycles entirely below $X$. Before a first return of 8 the peak by time $N$ is consequently at least a constant times $N^{1/\gamma_*}(\log N)^{1/(2\gamma_*)}$ for large $N$. The bound concerns a contiguous segment. It does not count all later re-entries below $X$. [Fall-count and occupation proofs](perm_1932_fall_counts.md) · [Discrepancy checker](../../collatz_8_handoff/scripts/research_checks.py) · [Normalized-correction checks](../../collatz_8_handoff/scripts/collatz_8_two_lemmas.py)

## 6. The 128-step test and the verified doublings

A position **passes** if, for every $1\le j\le128$, its next $j$ steps contain strictly more than $3j/8$ falls. Let $P(N)$ count the passing positions among the first $N$ from 8. Each passing position contributes exactly one to $P(N)$, however many falls its window contains. On a cycle through 8 the pass fraction would exceed
$$
q_*=(8\alpha-3)/5=0.064059998846\ldots.
$$
Thus $\liminf P(N)/N\le q_*$ implies escape. Fewer than 4% passes on arbitrarily long prefixes would also prove the stronger 40% fall conclusion in §5. The convenient doubling threshold is $8/125=6.40\%$. [Critical-weight proof](perm_1932_critical_weight.md) · [40% implication](perm_1932_fall_counts.md)

| Prefix length | Passing positions | Pass rate |
|---:|---:|---:|
| 10,000 | 144 | 1.44000% |
| 320,000 | 2,758 | 0.86188% |
| 10,240,000 | 90,549 | 0.88427% |
| 163,840,000 | 1,424,130 | 0.86922% |
| 655,360,000 | 5,701,106 | 0.86992% |
| 1,310,720,000 | 11,406,098 | 0.87022% |
| 2,621,440,000 | 22,814,426 | 0.87030% |

Eighteen doublings from 10,000 have been verified. **Every interval** of at least 10,000 positions contained in the tested range stayed below 6.40%. The maximum over sliding windows of exactly 10,000 was 265 passes. Among all tested prefixes of length at least 10,000 the maximum rate was $194/13013$ (1.49082%). Counting all ternary words gives a benchmark of 0.87162084% and a standard deviation of 27.54 passes per 10,000 in that model. The measured standard deviation across aligned blocks in the original 655,360,000 positions was 27.501. All the counts in the table are for the deterministic integer 8. [Doubling checkpoints, interval checks and model calculation](perm_1932_pass_renewal.md) · [Reproduction program](../checks/perm_1932_pass_doublings.cpp)

**Two period consequences.** At $N=2{,}621{,}440{,}000$ the observed orbit has passed $P(N)=22{,}814{,}426$ times. A first return would have to occur after $N$. Even if every remaining position passed, $P(L)\le P(N)+L-N$, whereas the lap requires $P(L)>8L/125$. Thus $L\ge 1+\lfloor 125(N-P(N))/117\rfloor=2{,}776{,}309{,}374$. The earlier 655,360,000-position prefix already gave $L\ge694{,}080{,}015$ by the same argument. A stronger bound of **3,115,852,751 steps** follows from the time needed to get from the forward endpoint to the verified backward endpoint, even with a fall on every intervening step. [Short proofs and independent checks](perm_1932_pass_renewal.md#a-reverse-check-through-2621440000-positions)

**The weighted version.** Give a fall score $+5$ and a rise score $-3$. At each position take the least of the next 128 partial sums, truncated below at zero, as its forward weight $w$. Define the backward weight $v$ as the positive part of the lowest preceding cumulative score minus the current one over the preceding 128 positions. For one lap the weight totals obey $W_L>(8\alpha-3)L+3V_L/4$ and $V_L\ge23{,}078$. A lower limiting value of $(W-3V/4)/N$ at most $8\alpha-3$ proves escape. A disjoint greedy decomposition accounts for overlaps exactly. The only blocks increasing $5W-N$ have (length, weight) equal to $(1,5),(2,2),(4,4),(7,3),(12,4)$. On the orbit of 8 these are precisely the blocks whose endpoint is lower than their start. [Weighted blocks](perm_1932_weighted_clusters.md) · [Two-sided inequality](perm_1932_critical_weight.md)

## 7. What the current integer remembers, and why induction is still open

Let $I(x)$ be the pass indicator, $b(x)=8-125I(x)$, and set
$$
H(y)=\max_{n\ge0}\sum_{j=1}^n b(T^{-j}y).
$$
For every integer $y\ge2$ this maximum is **finite, determined by $y$, and computable**. With $D(y)$ the magnitude of the lowest partial score among lengths 0 through 127, one need look back no further than $280(25D(y)+376+200\lceil\log_2 y\rceil)$ steps. The exact law for all future times is
$$
H(Ty)=\max(0,H(y)+8-125I(y)).
$$
At 1 the displayed maximum is infinite. At 8 it equals 425. Its last zero before 8 was 100 steps back at 1428. Along the checked forward segment it stayed positive and reached **18,119,717,175** at step 2,621,440,000 (4,530,242,175 at the earlier checkpoint of 655,360,000). [Balance theorem and calculation](perm_1932_reflected_balance.md) · [Integer checker](../checks/perm_1932_reflected_balance.py)

Every cycle through 8 would have to reset to zero. Even the frequency of steps at which the expression inside the maximum is strictly negative would have to exceed $(200\alpha-83)/117$. Consequently **unbounded $H$**, or **arbitrarily long stretches with no zero**, suffices for escape. A single future reset would settle neither alternative. High balances are arithmetically rare across starting integers, with $\#\{2\le y\le X:H(y)\ge h\}\ll X2^{-h/200}$ for $h>0$. [Reset and counting bounds](perm_1932_reflected_balance.md)

**Record renewal.** For $3^m\le y<3^{m+1}$ and $n=m-127>0$, all but $O(X^{1-\delta})$ starting heights up to $X$ satisfy $H(T^n y)>H(y)+4n$, where $\delta=\log_3(2)/8192$. A first global maximum on the forward orbit of 8 would be at an odd multiple of 3, with at least 6.40% passes on **every** future prefix. At step 715 the integer orbit sets a record of 5,895 and beats it at step 778. Positive rational cycles can approximate that entire observed segment arbitrarily closely, reproduce its balance history exactly and have global maximum exactly 5,895. The corresponding “all records renew” claim for the integer 8 is open. [Proofs and exact example](perm_1932_records.md)

At that hypothetical first maximum the integer height would also exceed **every** height since the preceding balance reset, at least 2,264,964,647 steps earlier. Each incoming suffix back to that reset has strictly fewer than 6.40% passes and strictly fewer than 41.5% falls. The peak is 9 or 15 modulo 24, so it precedes the final descent $27\to18\to12\to8$ on a hypothetical cycle. Arbitrarily large integers satisfy the two-sided pass constraints and incoming height bound for any prescribed finite length. [Height inequality and finite examples](perm_1932_records.md#the-same-point-is-a-record-in-integer-height-since-the-last-reset)

**Returning to the reset before 8.** Any first future step from 8 that resets the balance must start above $2^{123620076}$. A cycle would have to take the specific reset $2142\to1428$ again. Between these two resets every scale $2^{70}\le X\le2^{123620076}$ must be crossed downwards by consecutive reset inputs $u,v$ satisfying $2X/3\le v<X\le u<3X/2$. Each such transition takes fewer than 17,550 steps and uses at most four units of slack in the sliding-minimum inequality. Four units are attained on the actual backward trajectory into 8. [Proof and checker](perm_1932_reset_returns.md)

For a known reset input $u\ge2^{80}$, its residue modulo $3^{17677}$ decides whether its next reset input exists and is lower. At $X=2^{256}$ the last crossing required on a returning lap would consist of two falls and two rises, from 3,240 to 3,236 steps before 8. The exact backward orbit supplies a candidate for the last crossing at every required scale in either outcome. [Congruence test](perm_1932_reset_returns.md#a-finite-congruence-test-for-the-next-decrease) · [Last-crossing proof](perm_1932_reset_returns.md#the-last-crossing-at-any-one-scale-is-computable-from-8)

Fable independently checked the reset reduction and the one-transition test, taking the earlier distinct-input estimate and long computation as inputs. No fixed ordinary modulus decides the third direction after an arbitrarily long increasing transition. In one class, integer reset inputs of initial balance zero realize both decrease–increase–decrease and decrease–increase–increase with identical first two transition words. [Lifting identity and two-continuation proof](perm_1932_reset_congruence_loss.md)

What can actually be renewed is precise.

- **One controlled family.** Suppose a prefix of length $N\ge4096$ is below or at 6.40%. If one stretch following repetitions of $2222000$ in the next $N$ positions accounts for all but at most $N/250$ of their passes, the prefix of length $2N$ also meets the cutoff. There is a version for a fixed finite library with sublinearly many stretches. No such covering theorem for the future of 8 has been proved. [Renewal results](perm_1932_pass_renewal.md)
- **Almost every representative renews once.** Fix any good prefix. Among the first $Y$ positive integers in its arithmetic progression, at most $O(Y^{1-\delta})$ have no good prefix of any length $M\ge2N$, where $\delta=3\log_3(2)/8192$ for the range in the theorem. The integer 8 is a specified representative. This estimate allows that representative to be exceptional. [Counting theorem](perm_1932_pass_renewal.md#how-exceptional-are-integer-starts-that-never-renew)
- **Exact finite history and exact balance still permit a reset.** Fix any finite two-sided branch history of 8 containing at least 127 forward digits. For *each* prescribed finite continuation there is a positive-natural-density set of integer starts with exactly this history, the continuation, and initial $H=425$. Arbitrarily high balances on such paths can drain completely even when the heights during the draining segment stay between its starting height and five times that height. This also rules out a universal telescoping bound for $125I-8$ using $a\log x$ plus a bounded correction. [Integer continuation and reset theorem](perm_1932_reflected_balance.md#what-a-large-balance-can-guarantee)
- **Rational counterexamples to unrestricted renewal.** For every good prefix of 8 of length $N\ge3000$, a positive rational cycle can match all its tested branches, approximate its heights arbitrarily closely, and fail the test at **every** $M\ge2N$. An explicit word of length 104,697 does this for $N=10{,}000$. The integer theorem above asserts arbitrary *finite* continuations. Permanent failure is established for these rational examples. [Construction](perm_1932_pass_renewal.md#why-a-good-observed-prefix-and-real-closeness-cannot-force-renewal)

## 8. What congruences, rational cycles and the larger system tell us

**Arithmetic progressions.** Every length-$k$ ternary branch word is taken by exactly one class modulo $3^k$. Past words fix a class modulo $2^e$, using one bit per inverse even step and two per inverse odd step. For $m=2^a3^b u$ with $\gcd(u,6)=1$, any two classes modulo $m$ can be connected by infinitely many actual integer starts at **every** time $k\ge a+b+u-1$. Hence no fixed-modulus forward-invariant separator singles out the future of 8. A stronger project theorem, invoking Konieczny, classifies forward-closed automatic sets in bases $2^a3^b\ge2$ as finite unions of cycles or their complements. For a general base only the density-zero result for the set of entry points is established here. [Progression theorem](perm_1932_s8.md#exact-time-connections-between-residue-classes) · [Automatic-set rigidity and scope](../round7/rigidity/README.md) · [Konieczny](https://arxiv.org/abs/2209.09588)

**Reading the branch itinerary.** The ternary coding is a measure-preserving isometry on $\mathbb Z_3$. As the low base-three digits of an integer are read, the branch computation has a carry and a strictly increasing exponent of 2. Distinct exponents give distinguishable states on possible continuations. A finite-state letter-to-letter transducer cannot implement the full digit transformation even on a residue class containing 8. The actual branch sequence of 8 defines a rational 3-adic number exactly when 8 cycles. A finite computation visits every residue modulo $3^9$ within 300,000 forward states. Coverage at arbitrarily large powers of 3 is open. [Residue and itinerary checks](../../collatz_8_handoff/scripts/research_checks.py)

**Periodic rational orbits near 8.** On any finite two-sided window, positive rational cycles can approximate the heights of 8 arbitrarily closely from above while matching the branches and every residue specified by a fixed modulus. There is a 183-cycle with minimum in $(8,8+10^{-9})$ and both 26 and 28 leading-$11$ counts in its 65-windows. In the specified phase an integer can match at most 235 initial bits of its leading-$11$ word. No positive integer orbit has its limiting $11$ frequency $76/183$. There is a converse at whole-cycle scale. If every point of a rational cycle is at distance strictly less than $1/7$ from an integer, the cycle is integral. [Exact example and approximation theorem](perm_1932_s8.md#a-rational-cycle-with-the-183-bit-word-and-its-exact-integer-obstruction) · [Rational checker](../checks/perm_1932_rational_shadow.py)

**Cycle equations and nearby seeds.** A run about $c=0,1,-1$ has the exact form $T^k(c+3^k m)=c+2^{ak}m$, with $a=1$ for $c=0$ and $a=2$ otherwise. The run equations bound periods at fixed run count. They also exclude escape with bounded run cofactors $m$ using an external $S$-unit theorem. The finite two-sided windows of the seeds $8,14,40,64,80,82$ through ten million steps in each direction are pairwise disjoint. A relation between different seeds would therefore need more than twenty million steps in absolute value. Their full orbits could still coincide. If all positive orbits are finite, the total length of the cycles meeting $[1,X]$ is at least $0.0084X\log_2 X-2X$. This exceeds the elementary bound $X$ only on very large scales. The local round 8 existence notes give the proofs and qualifications.

**The 6-adic extension.** On $\mathbb Z_3\times\mathbb Z_2$ the map is conjugate to the full two-sided shift on three symbols. Under Haar measure the forward digits have probabilities $(1/3,1/3,1/3)$ and the backward digits $(1/2,1/4,1/4)$, independently on the two sides. Almost every point has an integer-valued coordinate $\tau$ with $\tau(Tx)=\tau(x)+1$. Its domain has full measure and is meagre. An explicit set $W$ meeting each such orbit once has measure about 0.049779559077. For the ordinary positive integers, at most $(0.0498+o(1))X$ distinct orbits meet $[1,X]$. Membership of 8 in $W$ would imply escape. The stored ten-million-step run in each direction reports strictly positive multiplier-log minima away from time zero, attained at times $3$ and $-1$. The independent review records checks through 1.5 million steps in each direction. For points sharing that 1.5-million-step history on both sides, the conditional Haar fraction in $W$ exceeds $1-10^{-36000}$. Membership of the fixed integer 8 remains open. The same distinction applies to the positive mean drift of the independent-digit model, $(5/3-\log_2 3)$ bits forward and $(\log_2 3-3/2)$ bits backward. [Lagarias on Conway’s amusical permutation and the drift model](https://par.nsf.gov/servlets/purl/10276329)

**Provenance of the large project results.** The following paths are local working-tree research records at the date of this ledger. The review files document project agent reviews. No external referee verdict is asserted.

| Local directory beneath `census/round8/` | Results and extent of checking |
|---|---|
| `cycle_equation/` | `README.md`, `REFEREE1.md`, `check_theoremA.py`. The reviewer checked coverage of all 113 enumeration chunks, reran three chunks, compared the pruning bounds, and reran ten million of the 150 million orbit steps per direction. The enumerator uses margin-padded floating-point pruning tables. A subsequent exact-rational comparison checked all 12,576 one-sided and 603,648 two-sided remaining-length entries in a fresh build. |
| `sixadic/` | `README.md`, `theory.md`, `REFEREE2.md`. The reviewer re-derived the period-15,600 cutoff, independently enumerated through period 700 and checked the measure calculation. The full 15,600 search was run by the original project investigator. |
| `word/` | `README.md`, `REFEREE1.md`. Includes exact word coding, the two-sided phase-closure estimate, return-word statistics and the finite rotation comparison. The latter uses numerical phase comparisons with reported margins. |
| `existence/` | `THEORY.md`, `README.md`, `REFEREE1.md`. Includes the six-seed computation, the total-length inequality, and affine relationships among six census presentations. The bounded-cofactor claim quotes Mahler's theorem. Related maps and the polynomial example in characteristic two do not establish an infinite integer orbit for this permutation. |

The earlier local files `collatz_8_handoff/HANDOFF.md` and `collatz_8_handoff/CLAIM_LEDGER.md` preserve the discrepancy, carry and conservation arguments and their original audit notes. The core checkers are linked above. In preparing this ledger the full 655,360,000-position pass computation, reflected-balance checker, leading-digit and frequency checkers, smooth-rise checker, and kernel-pair sieve were rerun. A subsequent forward and inverse check agreed through 2,621,440,000 positions, and both stored 150-million-step integer endpoints were reproduced exactly. [Verification details](perm_1932_pass_renewal.md#a-reverse-check-through-2621440000-positions) The 95-run certificate driver was rerun against its stored output. The [full remaining-length table audit](../checks/perm_1932_run_tables.py) bounds $\log_2 3$ using positive rational series, propagates each run bound with integer arithmetic, and compares every table entry used for remaining lengths. The 113-chunk search and the period-15,600 enumeration were not rerun in full for this ledger. The kernel and period arguments invoke external logarithm bounds. [Matveev bound as stated by Bugeaud, Mignotte and Siksek, Theorem 9.4](https://annals.math.princeton.edu/wp-content/uploads/annals-v163-n3-p05.pdf)

## 9. What would actually settle it?

**One finite observation could settle periodicity.** A positive-time return to 8, another occurrence of the rising step $20\to27$, or a fifth consecutive 19-smooth rise anywhere on the forward path would do it. Each is an exact certificate.

**For escape we have several precise targets.** Arbitrarily long prefixes with at most 6.40% passes, arbitrarily long zero-free stretches of $H$, or arbitrarily many distinct kernels would each settle the question. Eighteen successful doublings establish one long stretch. To iterate the argument forever we need a property of the specific integer path that forces another good prefix at arbitrarily late times. The positive-density continuation theorem explains exactly why retaining more finite history and the exact value of $H$ still permits other integer starts to behave differently.

The global questions are separate. A proof of escape for 8 would exhibit one infinite orbit and still leave the classification of other orbits and cycles open. Lagarias also asks whether the full two-sided orbit of 8 has natural density zero, and even whether its complement is infinite. Neither the occupation bound on contiguous segments nor the upper bound on the number of distinct orbits meeting $[1,X]$ resolves those questions. [Original questions and historical references](https://web.williams.edu/Mathematics/sjmiller/public_html/math/papers/pme100problemspart4formatted2.pdf)
