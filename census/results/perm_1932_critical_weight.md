# A critical weight for a cycle through 8

Consider the permutation of the positive integers given by

$$
T(3q)=2q,\qquad T(3q+1)=4q+1,\qquad T(3q+2)=4q+3.
$$

Its three images partition the positive integers into the evens and the two odd classes modulo four. Thus the orbit of 8 either returns to 8 or tends to infinity. Whether it returns remains open.

The first theorem gives a sufficient condition for escape using the same 128-step observations as the earlier fall-count test. The second classifies all positive starts whose orbits repeatedly meet the local fall threshold in packets of at most 146 steps. All numerical parts are reproducible with the [exact checker](../checks/perm_1932_critical_weight.py).

## Forward and backward weights

Write $x_i=T^i(8)$ and $d_i=1$ if $3\mid x_i$, $0$ otherwise. A step with $d_i=1$ is called a fall. Define $S_0=0$, $S_{i+1}-S_i=8d_i-3$ and $k=128$. Write $(a)_+=\max(a,0)$. Put

$$
 w_i=\left(\min_{i<j\le i+k}S_j-S_i\right)_+,\qquad
 v_j=\left(\min_{j-k\le i<j}S_i-S_j\right)_+.
$$

The forward weight $w_i$ is positive when all of the next 128 scores exceed the current score. The backward weight $v_j$ measures how far the current score falls below all 128 preceding scores. We have $0\le w_i\le5$ and $0\le v_j\le3$. For a forward orbit let

$$
 W(N)=\sum_{i=0}^{N-1}w_i,\qquad V(N)=\sum_{j=k}^{N}v_j,\qquad
 \alpha=\log_2(4/3),\qquad c=8\alpha-3=0.3202999942\ldots .
$$

On a cycle, use periodic increments to extend $S$ to all integer indices. Denote one-lap weight sums by $W_L,V_L$.

**Theorem 1.** A primitive cycle through 8 of length $L$ would satisfy

$$
 W_L>cL+\tfrac34 V_L,\qquad V_L\ge23078. \tag{1}
$$

Consequently each of the following would prove that 8 escapes:

$$
 \liminf_{N\to\infty}\frac{W(N)-3V(N)/4}{N}\le c,\qquad
 \liminf_{N\to\infty}\frac{W(N)}{N}\le c.
$$

The first condition includes the second. If only the *number* of positive forward weights is measured, a lower limiting frequency at most $c/5=0.0640599988\ldots$ also suffices. The earlier cutoff $W(N)/N\le0.3192$ along arbitrarily long prefixes implies the second test. Establishing that bound, or even the first test, for the actual future of 8 remains open. [Earlier fall-count tests](perm_1932_fall_counts.md)

### Proof of Theorem 1

Let $m_i=\min_{i\le t<i+k}S_t$. Moving this window one place gives the exact identity

$$
 m_{i+1}-m_i=w_i-v_{i+k}. \tag{2}
$$

An increase occurs exactly when the point removed is strictly below the whole new window. A decrease occurs exactly when the point added is strictly below the whole old window. Over one lap $m_L-m_0=S_L-S_0=8F-3L$, where $F$ is the number of falls.

A rise from $x$ contributes a logarithmic rounding error $e(x)=\log_2(1+s/(4x))$, with $s=-1$ for $x\equiv1\pmod3$ and $s=1$ for $x\equiv2\pmod3$. Set $e(x)=0$ on a fall. Then $\log_2(x_{i+1}/x_i)=\alpha-d_i+e(x_i)$. The product around a cycle gives $F=\alpha L+E$, with $E=\sum_{i=0}^{L-1}e(x_i)$. Summing (2) gives

$$
 W_L=cL+V_L+8E. \tag{3}
$$

**Rounding estimate.** On every primitive positive cycle, independently of its period, the negative rounding errors satisfy

$$
 8\sum_{i=0}^{L-1}(-e(x_i))_+ < 5000+V_L/1000. \tag{4}
$$

Only $x\equiv1\pmod3$ contributes. Its contribution is bounded by $8/((4x-1)\ln2)\le4/x$, since $\ln2>2/3$. The heights on a primitive lap are distinct. Summing the reciprocals in that residue class by the integral test shows that heights below $3^{2400}$ cost at most $4(1+800\ln3)<3604$.

For the remaining heights fix a shell $3^n\le x_i<3^{n+1}$, $n\ge2400$. First count positions for which $v_{i+k},\ldots,v_{i+k+n-1}$ all vanish. Equation (2) gives $m_{i+n}\ge m_i$. As $S_i-381\le m_i\le S_i$, this implies $S_{i+n}-S_i\ge-381$. The next $n$ steps from such a height therefore contain at least $(3n-381)/8\ge17n/48$ falls.

Every $n$-letter ternary branch word occupies one residue class of starts modulo $3^n$. Indeed, lifting a start by $3^n$ preserves its first $n$ branches and changes its $n$th image by a power of 2. The three lifts modulo $3^{n+1}$ consequently give all three possible next branches. The shell contains exactly two representatives of every class. Hence the number of positions of the first kind is at most $2\cdot3^n\Pr(B_n\ge17n/48)$ with $B_n$ binomial with parameters $n,1/3$. This probability counts words and uses no randomness assumption about the orbit.

For a centered Bernoulli variable the logarithm of the moment generating function has second derivative at most $1/4$ (the variance under the tilted Bernoulli law), and its value and derivative at zero vanish. It is at most $t^2/8$. Applying the exponential Markov bound to the sum with $t=4/48$ gives $\Pr(B_n\ge17n/48)\le e^{-n/1152}$. After multiplication by $4/3^n$ the total cost over all these shells is at most

$$
 8\sum_{n\ge2400}e^{-n/1152}
 \le 8(1+1152)e^{-2400/1152}<8\cdot1153/7.
$$

Each remaining position in the shell has a positive $v$ in the specified $n$-place window. There are at most $V_L$ positive positions on the lap. Each occurs in windows starting at at most $n$ distinct phases, including when $n>L$. Thus these positions cost at most $4V_L\sum_{n\ge2400}n3^{-n}<V_L/1000$, using $n\le2^n$. Adding the three estimates proves (4).

The same proof gives a logarithmic refinement if $V_L$ is large. In the last sum each shell costs at most $4\min(2,nV_L3^{-n})$, since the heights are distinct. Sum the constant bound up to $\lceil2\log_3(2+V_L)\rceil$ and the geometric tail thereafter. This gives $8\sum(-e(x_i))_+=O(1+\ln(2+V_L))$ with an absolute constant for this horizon.

Finally, exact iteration from 8 through step 65,536 gives no return. For $128\le j\le65536$ the checker finds 9,158 positive backward weights with sum 23,078. Any cycle through 8 must contain these distinct phases. Thus $5000+V_L/1000<V_L/4$, and (3) and (4) prove (1). On a periodic orbit the normalized forward and backward sums converge to their one-lap means, proving the escape tests. For the first 10,000 positions the exact readings are $W(10000)=464$ and $V(10000)=2841$. This gives one prefix of the test.

## Which short packets can keep exceeding 0.3192?

For any packet of $h$ consecutive raw steps with $f$ falls, its score change is $8f-3h$. Thus its mean score change exceeds $r=399/1250=0.3192$ exactly when $f/h>4149/10000$. On the connected groups of positive forward weights, ending at the last block endpoint, score change equals total forward weight. Across gaps those quantities can differ by (2). [Proof of the connected-group identity](perm_1932_weighted_clusters.md)

**Theorem 2.** Suppose that, from some point onward, a positive integer orbit can be partitioned into packets of at most 146 raw steps, with mean score change strictly above $r$ in each packet. Its start lies on the cycle through 2 or the cycle through 44. Every point of those two cycles has such a partition. More generally, every positive cycle except the four with minima $1,2,4,44$ has fall fraction strictly between $61/147$ and $22/53$.

**Proof.** The fractions $39/94$ and $22/53$ have determinant one, and

$$
 39/94<4149/10000<61/147<\alpha<22/53.
$$

The last two comparisons follow from $2^{233}>3^{147}$ and $2^{84}<3^{53}$. If a rational $f/h$ lies strictly between the two determinant-one fractions, then $94f-39h$ and $22h-53f$ are positive integers. The identity $53(94f-39h)+94(22h-53f)=h$ gives $h\ge147$. Thus each permitted packet has $f/h\ge22/53$. On a nonperiodic orbit the integer heights tend to infinity, hence $e(x_i)\to0$. At packet boundaries the mean logarithmic change from the initial boundary is then at most $\alpha-22/53+o(1)<0$, contradicting positivity of the integer heights. The orbit must cycle, and its limiting fall fraction is at least $22/53$.

For completeness we classify every cycle with that fall fraction. Put $\delta=(22/53-\alpha)\ln2$. The inequality $\ln z\ge1-1/z$ for $z\ge1$ gives

$$
 \delta\ge(1-2^{84}/3^{53})/53>1/26000.
$$

If the cycle has minimum $m$ and primitive period $L$, its log product in natural units yields

$$
 L\delta\le\sum_{x\equiv2\ (3)\text{ on the lap}}\ln(1+1/(4x))
 \le\min\left(\frac{L}{4m},\ \frac18+\frac1{12}\ln(1+3L/2)\right).
$$

For the second bound, sum $1/(4x)$ on the smallest distinct inputs $2,5,8,\ldots$ and use the integral test. It follows that $m<7500$ and $L<32768$. For the latter, at $L=32768$ the logarithm is less than 11 and the right side is less than $L/30000$. The right side divided by $L$ decreases thereafter.

For the other end of the interval, a cycle with $F/L\le61/147$ has negative rounding of at least $L\delta_-$ in natural units, where

$$
 \delta_-=(\alpha-61/147)\ln2\ge(1-3^{147}/2^{233})/147>1/24000 .
$$

Summing $1/(4x-1)$ over the distinct minus rises, whose inputs begin at $1,4,7,\ldots$, gives

$$
 L\delta_-\le\min\left(\frac L{4m-1},\ \frac13+\frac1{12}\ln(1+4L)\right).
$$

Again $m<7500$ and $L<32768$. At $32768$ the logarithm is less than 12, and the last bound divided by $L$ is decreasing.

The checker enumerates the common finite rectangle. It discards a candidate minimum only if a forward or backward iterate lies below it, and checks for a return using the unique inverse through the period bound. All cycles in the rectangle have $(m,L,F)$ equal to $(1,1,0),(2,2,1),(4,5,2),(44,12,5)$. Only the cycles through 1 and 4 meet $F/L\le61/147$. Only the cycles through 2 and 44 meet $F/L\ge22/53$, and a full lap from any of their points is an admissible packet. Injectivity excludes other starts entering either cycle. This proves the classification.

**What changes at step 147.** The first possible fall fraction above the cutoff with an expanding unrounded multiplier is $61/147$. It occurs in actual integer orbit segments, including segments on which the forward weight equals the score change. To see this, use the ternary digits $0$ for a fall and $2$ for a plus rise. Let $A=02$ and $B=00222$. Take eight copies of $ABB$ and three of $ABBB$. The resulting packet has 147 steps and 61 falls, score change $47$, and multiplier $2^{233}/3^{147}>1$. All its affine corrections are positive on rises, so the endpoint exceeds the starting integer.

The scores within $A$ and $B$ first attain their positive terminal increments, respectively 2 and 1, at their ends. On repetitions of the packet, every later block stays above the preceding terminal score after its start. Thus each constituent block contributes its terminal increment to the forward weight, and its interior contributes zero. With at least 128 steps of repetition for lookahead the packet has weight $47$, giving $47/147=0.31972789\ldots>r$. The ternary coding proved above realizes any finite number of repetitions at arbitrarily large integer starts, also after a prescribed finite branch prefix of 8 at other starts. This proves sharpness of 146 for forcing the unrounded multiplier of an individual over-threshold packet below one. The existence of a single integer following infinitely many such packets does not follow from the construction.

There is also a conclusion for infinitely many packets with free choices of the two rise branches. If a positive orbit has limiting fall fraction exactly $61/147$, it must escape, because no positive cycle has that fraction by Theorem 2. Its logarithmic growth rate is then

$$
 \lim_{N\to\infty}\frac{\log_2 x_N}{N}=\alpha-61/147=0.0000715128\ldots
$$

by the log product and $e(x_i)\to0$. This applies in particular to any positive realization of an infinite sequence of 147-step packets with 61 falls apiece.

**A restriction on mixtures through 8.** Suppose, conditionally, that a cycle through 8 admits a partition of an infinite tail into over-threshold packets of at most 147 steps. More than a quarter of the raw steps, in the sense of lower limiting proportion, must lie in packets with exactly 147 steps and 61 falls.

Indeed, those are the only permitted packets with fall fraction below $22/53$. For a union of whole packets, let $p$ be the proportion of raw steps in these exceptional packets. Its fall fraction is at least $22/53-p/(53\cdot147)$ since $22/53-61/147=1/(53\cdot147)$. On the hypothetical primitive cycle every height is at least 8, since the smaller integers belong to the cycles through $1,2,4$. Its mean positive rounding in natural units is at most

$$
 \frac{1/32+(1/12)\ln(1+3L/8)}{L}<\frac1{65536}.
$$

The bound follows by summing over the distinct integers $8,11,14,\ldots$ and is decreasing in $L\ge65536$. Consequently

$$
 (22/53-F/L)\ln2>1/26000-1/65536>\frac{\ln2}{4\cdot53\cdot147},
$$

where $\ln2<7/10$ suffices for the last comparison. Taking a lower limit of $p$ at packet boundaries proves the claim, and a final incomplete packet affects at most 146 steps.

The remaining orbit question concerns the frequency and weight of the gaps between packets. Theorem 1 accounts for those gaps on a hypothetical cycle, and Theorem 2 rules out an entire class of persistent local behavior. Neither supplies the needed upper bound on arbitrarily long prefixes starting at the integer 8.

An attempt to propagate good prefixes by doubling gives a sufficient integer condition for renewal and a permanent obstruction on nearby rational cycles. [Induction on the pass count](perm_1932_pass_renewal.md)
