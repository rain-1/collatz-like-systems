# Can a good prefix of the orbit of 8 be renewed?

Use the permutation $T(3q)=2q$, $T(3q+1)=4q+1$, $T(3q+2)=4q+3$ and put $x_i=T^i(8)$. The digit at position $i$ is $x_i\bmod3$. Fix $k=128$. A position **passes** when, for every $1\le j\le k$, the first $j$ steps from that position have fall fraction strictly above $3/8$. A fall is a step with digit zero. Write $P_x(N)$ for the number of passing positions among the first $N$ from $x$, and abbreviate $P_8$ to $P$. Put $q=8/125=0.064$. A prefix is **good** when $P(N)\le qN$. This definition uses $N+k-1$ branch digits.

Arbitrarily long good prefixes would prove escape. In fact the one-lap pass frequency of any cycle through 8 would exceed $(8\log_2(4/3)-3)/5>q$. From a known good prefix, finding another at least twice as long, at every stage, would suffice. The unrestricted induction step remains open. [Cycle-frequency bound](perm_1932_critical_weight.md) · [Exact checker](../checks/perm_1932_pass_renewal.py)

**Exact doublings from 8.** Starting from $P(10000)=144$, the cumulative counts are

| Prefix length | 20,000 | 40,000 | 80,000 | 160,000 | 320,000 |
|---|---:|---:|---:|---:|---:|
| Passing positions | 235 | 429 | 770 | 1,365 | 2,758 |

Every prefix length from 10,000 through 320,000 meets the 6.40% cutoff. The highest rate on this interval is $194/13013$, first attained at length 13,013. The computation includes the 127 extra branch digits needed to decide the final window.

### Eleven more doublings

Each row starts with the previously checked prefix and adds the same number of new positions. The last column is the pass rate in the new half alone.

| Prefix length | Total passes | Cumulative rate | Passes in new half | New-half rate |
|---:|---:|---:|---:|---:|
| 640,000 | 5,589 | 0.87328% | 2,831 | 0.88469% |
| 1,280,000 | 11,388 | 0.88969% | 5,799 | 0.90609% |
| 2,560,000 | 22,865 | 0.89316% | 11,477 | 0.89664% |
| 5,120,000 | 45,042 | 0.87973% | 22,177 | 0.86629% |
| 10,240,000 | 90,549 | 0.88427% | 45,507 | 0.88881% |
| 20,480,000 | 179,817 | 0.87801% | 89,268 | 0.87176% |
| 40,960,000 | 359,594 | 0.87792% | 179,777 | 0.87782% |
| 81,920,000 | 714,527 | 0.87223% | 354,933 | 0.86654% |
| 163,840,000 | 1,424,130 | 0.86922% | 709,603 | 0.86621% |
| 327,680,000 | 2,847,982 | 0.86914% | 1,423,852 | 0.86905% |
| 655,360,000 | 5,701,106 | 0.86992% | 2,853,124 | 0.87070% |

**Local variation.** Across the 65,536 disjoint blocks of 10,000 positions, the mean was 86.992 passes and the population standard deviation was 27.501. The minimum, 5th percentile, median, 95th percentile and maximum were 8, 46, 85, 136 and 234, respectively (nearest-rank percentiles). Allowing the window to slide by single positions gave a maximum of 249 passes, first attained in $[75{,}385{,}756,75{,}395{,}756)$ with the initial position numbered zero. Of 5,701,106 passing positions with an observed successor, 1,899,705 were immediately followed by another pass, or 33.322%.

**Every interval of at least 10,000 positions** in the tested range stayed below 6.40%. To check all interval lengths, set $B(j)=8j-125P(j)$. At each endpoint $j$ the checker subtracts $\max_{i\le j-10000}B(i)$ from $B(j)$. The minimum over all such endpoints is 48,875, strictly positive. Among prefixes of length at least 10,000 the highest rate remains $194/13013$, about 1.49082%.

**Arithmetic benchmark.** For uniformly chosen ternary branch words let $p_d$ be the fraction passing the first $d$ prefix tests and put $p=p_{128}$. The [exact residue-word count](perm_1932_fall_counts.md) gives $100p\approx0.87162084$. This is a counting result over all branch words. Equidistribution on the orbit of 8 remains unproved.

The overlapping windows explain why short-block counts fluctuate in this model. For a shift $1\le d<128$, both positions pass exactly when the first $d$ prefixes of the earlier position pass and all 128 prefixes of the later one pass. Positivity at step $d$, followed by positivity measured from that step, ensures positivity through the overlap. The two conditions involve disjoint digits, so their joint probability is $p_d p$. Shifts of at least 128 have disjoint windows. The pass count in $m=10000$ positions therefore has mean $mp\approx87.1621$ and variance

$$
mp(1-p)+2p\sum_{d=1}^{127}(m-d)(p_d-p)\approx758.3710.
$$

Its standard deviation is about 27.54 passes. The same calculation gives a conditional probability $p_1=1/3$ that the next position passes given that the current one passes in this model.

**Reproduction.** The [streaming integer checker](../checks/perm_1932_pass_doublings.cpp) emits every fall decision starting at 8 and includes 127 extra digits for the final window. It uses the exact identity $T^h(3^h u+r)=2^{2h-f}u+T^h(r)$, where $f$ is the number of falls from $r$ during the block. Lifting by $3^h u$ preserves the branch at each of the $h$ steps. Recursive subdivision allows the long orbit to be evaluated without writing its heights or branch digits to disk. As a separate check, reversing the batches with the integer inverse map recovered every starting height and fall decision. A sliding-minimum count of the recovered decisions agreed at all 17 checkpoints. The command below reproduces the table and interval statistics from the repository root.

```sh
g++ -O3 -std=c++17 census/checks/perm_1932_pass_doublings.cpp -lgmpxx -lgmp -o /tmp/perm8
/tmp/perm8 16
```

## A reverse check through 2,621,440,000 positions

A second checker recovered each forward batch from its endpoint using the inverse permutation. On an even integer $2q$ the inverse gives $3q$ and records a fall. On an odd integer $4q+1$ or $4q+3$ it gives $3q+1$ or $3q+2$ and records the corresponding rise. The inverse needs at most $2m$ low bits for $m$ steps. Subtracting a multiple $2^{2m}u$ at the start leaves the inverse digits intact and subtracts $3^m 2^{2m-e}u$ at the end, where $e$ is the number of bits consumed. This permits exact reversal of long batches.

Every reversed batch recovered its original integer and agreed with the forward program on every fall decision. The forward program tested each prefix of each pass window directly. The reverse checker counted passes from the recovered digits using a sliding minimum of cumulative scores. The counts agreed at all 19 doubling checkpoints. The last two are shown below. The forward program includes the 127 additional branch decisions needed to complete the final window. [Forward counter](../checks/perm_1932_pass_doublings.cpp) · [Inverse and sliding-minimum checker](../checks/perm_1932_pass_audit.cpp)

| Positions $N$ | Passing positions $P(N)$ | Cumulative pass rate |
|---:|---:|---:|
| 1,310,720,000 | 11,406,098 | 0.87022% |
| 2,621,440,000 | 22,814,426 | 0.87030% |

For the full range the highest count in any sliding 10,000-position window was 265. The least value of $8h-125p$ over all intervals of length $h\ge10{,}000$ with $p$ passes was 46,875. The maximum prefix rate for $h\ge10{,}000$ was $194/13013$. The inverse check found that every prefix, including those shorter than 10,000, had nonnegative balance. Thus $H$ never reset and its value at time $N$ was $425+8N-125P(N)=18{,}119{,}717{,}175$.

**Verifying the pass-based period bound.** Let $L$ be a hypothetical primitive period through 8 and $F$ the number of falls in a lap. Each rise from $x$ contributes at most $1/(4x-1)$ in absolute natural-log rounding error. The $L$ heights are distinct integers at least 8. Summing the largest possible terms and comparing with the integral of $1/t$ gives
$$
\left|F/L-\log_2(4/3)\right|
\le \frac{\ln(1+4L/27)}{4L\ln 2}
\le \frac{\log_2 L}{4L}\qquad(L\ge2).
$$
The forward check below gives $L>2^{20}$. Since $3^{40000}<2^{63399}$, we have $\log_2(4/3)>83/200+1/40000$, and $20/(4\cdot2^{20})<1/40000$. The error bound decreases for $L\ge2^{20}$, hence $F/L>83/200$. For cumulative scores $S_i$ of $+5$ on a fall and $-3$ on a rise, let $m_i=\min_{i\le j<i+128} S_j$. A positive increment $m_{i+1}-m_i$ requires a pass at $i$ and is at most 5. Its increments sum to $8F-3L$ over a lap. This gives $5P(L)\ge8F-3L$ and $P(L)>8L/125$. With $L>N$ and $P(L)\le P(N)+L-N$, the pass count alone therefore gives
$$
 L\ge1+\left\lfloor\frac{125(N-P(N))}{117}\right\rfloor=2{,}776{,}309{,}374.
$$
At the former horizon this same proof gives 694,080,015.

**A stronger period bound from the two integer endpoints.** Write $x_j=T^j(8)$, $M=N+127=2{,}621{,}440{,}127$ and $B=150{,}000{,}000$. The exact bit lengths of $x_M$ and $x_{-B}$ were 214,218,670 and 12,737,284. The verifier certifies $x_i>8$ for $1\le i\le M$. A batch of length $h>1$ begins at a height of at least $2^{h+4}$, and $T(z)\ge z/2$. For length one it checks the endpoint explicitly. On the backward arm one inverse step increases bit length by at most one. Adding the length of each batch to its starting bit length gives 13,212,615 as an upper bound on the bit length of **every** $x_{-j}$, $0\le j\le B$. This is less than the bit length of $x_M$. Consequently $L>M+B$, since $M<L\le M+B$ would imply $x_M=x_{-(L-M)}$.

The remaining $t=L-M-B$ steps must take $x_M$ to $x_{-B}$. Each one satisfies $T(z)\ge2z/3$. If the two bit lengths are $a$ and $b$, respectively, then $(3/2)^t\ge x_M/x_{-B}>2^{a-1-b}$. The exact comparison $3^{200}<2^{317}$ gives $\log_2(3/2)<117/200$. Thus
$$
 L\ge M+B+1+\left\lfloor\frac{200(a-1-b)}{117}\right\rfloor
 =\mathbf{3{,}115{,}852{,}751}.
$$
This bound uses only permutation arithmetic, the checked orbit pieces and the elementary contraction bound. The forward word has 1,747,578,523 internal changes of its three branch digits. The backward word has 93,749,041, and the two digits at the join differ. All these changes occupy distinct positions of a hypothetical lap. It would contain at least **1,841,327,565 maximal runs of identical branch digits**.

Both older stored integer endpoints at 150 million steps from 8, in opposite directions, were also reproduced exactly. Their bit lengths were 12,262,810 forward and 12,737,284 backward. No probability model enters these period bounds. Their hypotheses permit a later return.

The two full calculations can be reproduced from the repository root.

```sh
g++ -O3 -std=c++17 census/checks/perm_1932_pass_doublings.cpp -lgmpxx -lgmp -o /tmp/perm8-forward
g++ -O3 -std=c++17 census/checks/perm_1932_pass_audit.cpp -lgmpxx -lgmp -o /tmp/perm8-audit
/tmp/perm8-forward 18
/tmp/perm8-audit 18
```

## What integrality buys at a doubling step

A spell of a periodic word is a consecutive interval of branch digits matching a phase of that word. Count a pass as explained by the spell only if its whole 128-step window lies inside it. Thus edge effects are charged to the unexplained count.

**Proposition 1.** Suppose $N\ge4096$ is good for 8. If, among the first $N$ positions after time $N$, at most $N/250$ passes are unexplained by a single spell of the periodic word $2222000$ contained in $[N,2N)$, then $2N$ is good. The spell may start anywhere in that interval. This implication can be iterated as long as its hypothesis continues to hold.

Here is a bound that also applies to other periodic words. Suppose the reference orbit has rational phases $b_i/D$, with $D>0$ coprime to 3, $0\le b_i\le B$, and none of its phases lies on the orbit of 8. If a spell starts at $a\ge N$, has length $h$ and ends at or before $2N$, then

$$
 4^h\le\max\{D(x_N+1),B\}\,(4/3)^N. \tag{1}
$$

Indeed, at the matching phase, $3^h\mid D x_a-b_i$. To see this, apply the same $h$ affine branches to both starts. The resulting difference is $2^s(x_a-b_i/D)/3^h$ for some $s$, and both final denominators are prime to 3. The integer $Dx_a-b_i$ is nonzero. Since $x_{i+1}+1\le(4/3)(x_i+1)$, its absolute value is at most $\max\{D(x_N+1),B\}(4/3)^{a-N}$. Use $a-N\le N-h$ to obtain (1).

For $2222000$, the composite map is $(2048x+1400)/2187$. Its cycle starts at $1400/139$ and the largest phase is $4725/139$. All phases are nonintegral. Exactly one of the seven phases passes, the first fall of the three. Its first seven score increments ($+5$ on a fall and $-3$ otherwise) have strictly positive partial sums and positive total. All other phases fail within seven steps. Set $\alpha=\log_2(4/3)$. Since $x_N+1\le9(4/3)^N$, inequality (1) gives $h<\alpha N+7$ using $4725<4^7$. The spell can explain at most $h/7+1<\alpha N/7+2$ passes. Now

$$
 P(2N)-P(N)<(\alpha/7+1/250)N+2\le qN
$$

for $N\ge4096$, using $\alpha<27/65$. Adding the good prefix proves the proposition.

**The cycle through 44 at the actual base.** This word passes on three phases out of twelve. Its largest height is 111 and its cycle is disjoint from 8. The integer $x_{10000}$ has 708 bits. Substituting its exact value in (1) bounds a spell in $[10000,20000)$ by 2,429 digits. At most $3\lceil(2429-127)/12\rceil=576$ new passes can be explained by one such spell. Failure at 20,000 would require at least $1281-144=1137$ new passes, of which at least **561** would have to come from other windows. This restriction uses the endpoint at 10,000 and no subsequent orbit data. Direct iteration gives 91 new passes.

**Allowing many spells.** There is also an escape criterion for a fixed finite library of rational cycles disjoint from 8. For each $N=2^jN_0$, select $J_N=o(N)$ spells from that library inside $[N,2N)$. Suppose the number $U_N$ of passes left unexplained satisfies $\limsup U_N/N\le q$. Then 8 escapes. Indeed, if 8 cycled, its heights would be bounded. The divisibility argument preceding (1) would give a common finite upper bound on the length of every spell from the library. Thus at most $o(N)$ passing positions could be explained, and the pass frequency on the dyadic intervals would have upper limit at most $q$. On a cycle these interval frequencies converge to the one-lap frequency, contradicting the strict bound for 8. One may also select intervals whose fall fraction is outside the open interval $(61/147,22/53)$, with completely unrestricted branch order and rise signs. Allow $o(N)$ selected intervals in total, of either kind. By the [integer cycle classification](perm_1932_critical_weight.md#which-short-packets-can-keep-exceeding-03192), a cycle through 8 would have mean fall fraction $f$ strictly inside this interval. In any $h$ steps of a cycle of period $L$, the fall count differs from $hf$ by at most $L$ after removing complete laps. Every selected interval of this second kind would therefore have length at most $L/\min(f-61/147,22/53-f)$, again a fixed constant on that cycle. The same escape criterion follows. Fix a word known to occur on 8. A third allowed kind of interval omits that fixed word. For example, the three rises $10\to13\to17\to23$ occur just after $8\to11\to15\to10$. An interval with no three consecutive rises has length at most $L+2$ on a cycle through 8, because those three recur every $L$ steps. This permits arbitrary rise signs and also covers all the balanced anchors constructed below, since their every three steps include a fall. The total number of selected intervals across the three kinds must still be $o(N)$. The needed bound on unexplained passes has not been established.

## How exceptional are integer starts that never renew?

For a precise failure condition let $b_x(n)=8n-125P_x(n)$. If $n$ is the last good prefix then $0\le b_x(n)\le116$, its next counted position passes, and

$$
 125P_{T^n(x)}(t)>8t+b_x(n)\qquad(t\ge1).
$$

These conditions together with goodness at $n$ also suffice for it to be the last good prefix. They follow from additivity and the only two possible changes to the balance, $8$ and $-117$. Thus the obstruction is an endpoint whose future pass count stays above a specified line forever.

**Proposition 2.** Fix any good branch prefix of length $N+k-1$. Its positive integer representatives are $r+3^{N+k-1}u$ for $u\ge0$, where $1\le r\le3^{N+k-1}$. Among its first $Y$ representatives, at most

$$
 O(Y^{1-\delta}),\qquad \delta=\frac{3\log_3 2}{8192}>0,
$$

have **no** good prefix at any $M\ge2N$, for $Y\ge3^{\max(N,k)}$. The implied constant is absolute. In particular, a proportion tending to one of the actual positive integers in each such class has a later good prefix.

**Proof.** Every $d$-letter branch continuation occurs once for $u$ modulo $3^d$. Each successive lift by a power of 3 preserves earlier branches and changes the next branch input by a unit modulo 3. Counting uniform continuation words therefore gives exact fractions of residue classes. The fraction $p$ of passing $k$-letter words is less than $1/100$. This follows by starting at score zero and, at each of 128 steps, adding 5 once or subtracting 3 with multiplicity two, keeping only strictly positive scores. [Exact word count](perm_1932_fall_counts.md)

Consider $h$ fresh starting positions whose windows lie wholly in an unrestricted continuation word of length $h+k-1$, and let $A_h$ be the number passing. Partition the positions into $k$ classes modulo $k$. Within each class the windows are disjoint and their pass indicators are independent under uniform word counting. If $A_s$ is the count in class $s$, Hölder's inequality gives

$$
 \mathbb E\,2^{A_h/k}\le\prod_s(\mathbb E\,2^{A_s})^{1/k}=(1+p)^{h/k}.
$$

Take $M=N+k-1+h$. The $k-1$ intervening starts can contribute at most $k-1$ passes. Goodness at $N$ implies that failure at $M$ requires $A_h>qh-(1-q)(k-1)$. Markov's inequality bounds the fraction of failing words by $2^{1-3h/8192}$, since $\log_2(1+p)<3/200$ and $q-3/200>3/64$.

Set $d=\lfloor\log_3 Y\rfloor$ and $h=d-k+1$. Now $M=N+d\ge2N$. Among $Y$ successive representatives each continuation class occurs at most $\lceil Y/3^d\rceil$ times, so the number failing at this particular $M$ is at most $2Y\cdot2^{1-3h/8192}$. This proves the claim. For the observed prefix from 8 the representative $r$ is 8 and its index is $u=0$. The bound allows that individual index to be exceptional.

## Why a good observed prefix and real closeness cannot force renewal

**Proposition 3.** For every good $N\ge3000$ of the integer 8 and every $\varepsilon>0$, there is a positive rational periodic point whose initial $N+127$ branch digits agree with those of 8. Its heights on that segment differ from the integer heights by less than $\varepsilon$. Its prefix at $N$ is good and **every** prefix at $M\ge2N$ is bad.

The map on rationals of denominator coprime to 6 uses the numerator times the inverse denominator modulo 3 to choose the branch. Write $W$ for the prescribed $N+127$ digits and $C=2222000$. Use the cyclic word

$$
 W,\quad 2,\quad C^r,\quad 2^s,\quad 0^t
$$

where superscripts denote repetitions. We detail how to make the point close and force permanent failure simultaneously. This modifies the [rational periodic approximation construction](perm_1932_s8.md#approximation-on-any-fixed-finite-part-of-the-orbit-of-8).

The extra plus rise takes the integer endpoint of $W$ above $p=1400/139$, since that endpoint is at least 8. Repeated applications of $C$ contract to $p$ from above. Choose $s,t$ so the last two blocks send $p$ into an arbitrarily small interval strictly above 8. Their output is $(p+1)(4/3)^s(2/3)^t-(2/3)^t$. The ratio $\ln(4/3)/\ln(3/2)$ is irrational by unique factorization. Thus $s\ln(4/3)-t\ln(3/2)$ is dense on the real line with $s,t$ arbitrarily large, allowing the first term to lie strictly inside the target interval and the subtracted term to be small enough.

With $s,t$ fixed, increasing $r$ brings the full composite $H(8)$ into that interval and its slope $\lambda$ to zero. Its fixed point $8+(H(8)-8)/(1-\lambda)$ is strictly above 8 and can be made arbitrarily close. On the fixed prefix all errors are multiplied by its finite prefix slopes, giving the requested accuracy there too. Every phase has denominator dividing $|3^L-2^a|$ for the displayed word length $L$ and total multiplier numerator $2^a$. This is coprime to 6, and reducing each step equation modulo 3 verifies its prescribed branch. The heights stay positive: on $W$ they exceed the integer heights, on each anchor loop they stay at least $p$, and on the final rises and falls their minimum is at an endpoint.

The anchor begins at $H_0=N+128$. For $2N\le M\le H_0+7r$ it supplies at least $(M-H_0-127)/7-1$ passes whose windows lie entirely in the anchor. This exceeds $qM$ for $N\ge3000$, first at $M=2N$ and then by slope. The following $s+t$ steps can reduce the surplus $125P(M)-8M$ by at most $8(s+t)$. As $r$ increases, the surplus at the anchor end grows without bound. Take $r$ large enough to keep it positive to the end of the lap and to finish with surplus $>16N$. On each later lap, the first $2N$ positions can cost at most $16N$ and every longer partial lap already has positive surplus. This proves failure for every $M\ge2N$, however long the wait.

For $N=10000$, the checker constructs a word of length 104,697 with a fixed point in $(8,8.001)$. The first 10,000 positions have exactly 144 passes. From position 20,000 through the lap end the least surplus is 34,234, and the whole lap gains 1,224,799. These integers certify permanent failure on that rational cycle. Proposition 1 identifies the integrality obstruction to using its long anchor on the actual orbit of 8.

**The obstruction also works inside the narrow fall-frequency interval.** Fix any finite library of periodic branch words. There are alternative rational anchors for Proposition 3 with primitive period larger than every period in the library and with fall fraction strictly between $\alpha$ and $22/53$. These words give long stretches of positive pass surplus with fall fraction inside the interval and with bounded lengths of matching spells from the prescribed library.

Choose a sufficiently large prime $l$, put $F=\lceil\alpha l\rceil$ and $f=F/l$. Set the fall indicator at $i$ to $\lfloor(i+1)f\rfloor-\lfloor if\rfloor$ and use the plus rise on all other steps. This word has primitive period $l$, since its fall fraction in lowest terms has denominator $l$. Its composite has positive affine constant and slope $2^{(\alpha-f)l}<1$, so it has a positive rational fixed point. All phases follow the word by the same modular argument as above. Any $h$ consecutive steps have fall count within one of $hf$, so every sufficiently long interval in the anchor has fall fraction inside $(61/147,22/53)$. Its common spells with a fixed word of smaller period are bounded in length: agreement for a common multiple of the periods would force the infinite periodic words to agree.

Every twelve consecutive anchor positions contain at least two passes. In fact a position with phase $\theta=\{if\}\ge4/5$ has $\lfloor\theta+jf\rfloor>3j/8$ for all $j\ge1$. For $j\ge5$ this follows from $f>\alpha>83/200$, and for $1\le j\le4$ it follows by taking the four floors. Starting at any phase, the comparison rotation by $5/12$ visits twelve equally spaced phases, at least two in $[41/50,1)$. Moving instead by $f$ shifts each of these to the left by at most $11(5/12-61/147)<1/50$, keeping it above $4/5$. Hence a long repeat of this anchor supplies at least one pass per six steps on average, with a loss of less than two passes on an incomplete twelve-step block. Substituting this anchor for $C$ in the proof of Proposition 3 preserves permanent failure from $2N$: on the anchor use $(M-H_0-127)/6-2>qM$ for $M\ge2N$, $N\ge3000$. All affine heights remain positive because the anchor uses only plus rises and falls. For each fixed anchor the final rise and fall counts can again be chosen before increasing its repeat count. The checker verifies the example $l=20011$, $F=8306$.

The unresolved step is to control the passes outside such spells on the integer orbit. Proposition 2 permits sparse integer exceptions, and Proposition 3 shows that arbitrarily accurate rational shadows can fail indefinitely. Neither places the actual integer 8 on the exceptional side or rules it out.

The prefix balance also has an exact reflected form computable from the current integer. It yields a reset criterion for escape and an obstruction to proving it from finite branch history. [Balance determined by the current integer](perm_1932_reflected_balance.md)
