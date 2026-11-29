# How far a return to 8 must depart from a rotation schedule

Let $T(3q)=2q$, $T(3q+1)=4q+1$, $T(3q+2)=4q+3$. Record a 1 on a fall (input divisible by 3) and a 0 on either rise. A rotation schedule of slope $\rho\in[0,1]$ and phase $\theta$ has digits $\lfloor(i+1)\rho+\theta\rfloor-\lfloor i\rho+\theta\rfloor$. On every interval of $h$ digits its fall count differs from $\rho h$ by strictly less than one. The arguments below allow either sign at every rising step. Fable suggested studying laps with a rotation schedule and a bounded number of defects. The estimates here use the real sizes of the distinct integers in a lap. [Original problem](https://www.ams.org/bookstore/pspdf/mbk-121-prev.pdf)

**Consequences for 8.** A hypothetical first-return lap, read from 8, differs from every single rotation schedule in at least **214,218,663 fall/rise decisions**, for any slope and phase. If the comparison schedule has the lap's own slope, at least **428,437,326** decisions differ. Separately, consider just the return from the first future reset input to the previously known reset input 2142. Even allowing completely independent slopes on successive pieces, this part of a lap requires at least **2,243 edits or internal piece boundaries combined**. Neither conclusion assumes a bound on the period.

## A cycle identity with a uniform error at each prefix

Consider a primitive positive integer cycle of length $L$, marked at its minimum $m\ge2$. Write $x_j=T^j(m)$, $F_j$ for its first $j$ falls, $t=j/L$, and
$$
 D_j=tF_L-F_j,\qquad
 A_m(h)=\frac{1}{(4m-1)\ln2}+\frac1{12}\log_2\left(1+\frac{12h}{4m-1}\right).
$$
Then for $0\le j\le L$,
$$
 \left|\log_2(x_j/m)-D_j\right|
 \le A_m\bigl(2j(1-j/L)\bigr). \tag{1}
$$
In particular the error at a known prefix stays bounded independently of how much longer the closing lap might be.

**Proof.** Put $\alpha=\log_2(4/3)$. The exact multiplier identity is $\log_2(x_j/m)=\alpha j-F_j+E_j$. Here $E_j$ sums $\log_2(1\pm1/(4x_i))$ over the rises, and a fall contributes zero rounding error. Closing the lap eliminates $\alpha$, leaving the error $(1-t)E_j-t(E_L-E_j)$. On $h$ distinct inputs, errors of each sign occur in a single residue class modulo 3. Each has magnitude at most $1/((4x_i-1)\ln2)$. Ordering the inputs of one sign, they are at least $m,m+3,m+6,\ldots$. Bounding the reciprocal sum by its first term and an integral gives at most $A_m(h)$ for each sign, hence $|E|\le A_m(h)$ on that interval. The triangle inequality and concavity of $A_m$ give $(1-t)A_m(j)+tA_m(L-j)\le A_m(2j(1-t))$, as required.

## An effective period bound for a specified defect budget

Divide the lap read from $m$ into $P\ge1$ pieces. On each take a rotation schedule of a **common slope** and any phase, and allow $J$ arbitrary changes of fall/rise decisions in total. Then
$$
 L < 1+m\left(2^{12(J+P+1)/11}-1\right). \tag{2}
$$
More generally the same bound holds with $J+P$ replaced by any upper bound on $\max_j D_j$. This also covers schedules that move many falls locally while keeping their cumulative counts close to the straight line joining the two endpoints.

Indeed the prefix and complementary suffix of a comparison schedule each differ from their common-slope prediction by less than $P$ (for an empty arc the error is zero). Taking their difference with weights $1-t$ and $t$ gives $D_j<J+P$, since an edited digit changes $D_j$ by at most one. The largest cycle integer is at least $m+L-1$ by distinctness. Put $z=(m+L-1)/m$. Apply (1) at this largest integer and bound its error by $A_m(L)$. Since $1+12L/(4m-1)\le5z$, we obtain
$$
 (11/12)\log_2 z\le \max_j D_j+
 \frac{1}{(4m-1)\ln2}+\frac{\log_2 5}{12}<\max_jD_j+1.
$$
This proves (2). It supplies a finite period check once a defect budget and minimum have been specified.

For 8 let $M=2{,}621{,}440{,}127$. The stored verification gives $L>M$ on a putative cycle, $m=8$, and $x_M$ has bit length 214,218,670. Thus $\log_2(x_M/8)\ge214218666$. Since $1+24M/31<2^{31}$ and $\ln2>2/3$, we have $A_8(2M)<3$, so $D_M>214218663$. It follows that $J+P\ge214218664$. For a single piece this gives the first edit bound. For slope $F_L/L$ the template has exactly $F_L$ falls on the whole lap and differs from $M F_L/L$ by less than one on the prefix. The prefix is missing at least 214,218,663 template falls; each must be compensated by an excess fall elsewhere in the lap. This proves the doubled Hamming bound. [Checkpoint and bit length](perm_1932_pass_renewal.md#a-reverse-check-through-2621440000-positions)

## Independent slopes on the return segment

A rotation schedule containing two consecutive falls must have $\rho>1/2$, since a two-step count differs from $2\rho$ by less than one. Two consecutive rises require $\rho<1/2$. Hence an interval containing both pairs forces an edit or an internal piece boundary for **every** choice of slope.

On a cycle the first future reset input exceeds $2^{123620076}$, and the last reset before 8 has input $T^{-101}(8)=2142$. All the backward heights $T^{-j}(8)$ for $j\le20000$ are at most $8\cdot 2^{20000}$ since each inverse step multiplies by at most two. The entire block of times $-20000$ through $-102$, translated forward by $L$, must therefore lie between the first reset and the final reset at 2142. Otherwise the large first reset would fall in this short backward arc. The checker finds 2,243 disjoint intervals containing both pairs in these 19,899 exact digits. It ends each interval when both pairs have appeared, then starts immediately after that endpoint. An edit or an internal boundary can serve at most one of these intervals. This proves the independent-slope claim on the return segment itself. [First-reset bound](perm_1932_reset_returns.md#using-the-exact-endpoint-8) · [Exact checker](../checks/perm_1932_fall_schedules.py)

**Defects measured in whole gaps.** One can instead prescribe the number of rises between the $i$th and $(i+1)$st falls by $\lfloor(i+1)\omega+\theta\rfloor-\lfloor i\omega+\theta\rfloor$, with $\omega\ge0$, and allow an exceptional gap to take *any* length. All regular gaps then have one of two consecutive lengths. The same return segment contains 9,993 complete gaps. Of these 5,004 have length zero, 2,476 have length one, and 2,513 have length at least two. The largest total in any two consecutive lengths is $5004+2476$ (the checker counts the whole histogram). Thus **at least 2,513 individual gaps must be exceptional**, regardless of their exceptional lengths, for any one rate on the descent. If the gap rate can change, the checker also finds 2,170 disjoint lists of consecutive complete gaps each containing both zero and a value at least two. Each list requires an exceptional gap or a rate-piece boundary strictly inside the list. These are bounds on exceptional gap positions, independently of the Hamming bounds for raw steps.

The effective period bound uses cumulative discrepancy on the full lap. The gap counts use a known part of the descent. A return with more irregular fall positions remains open.
