# A balance determined by the current integer

Let $T(3r)=2r$, $T(3r+1)=4r+1$ and $T(3r+2)=4r+3$ on the positive integers. This is a permutation. Give a fall (a step from a multiple of 3) score $+5$ and either rise score $-3$. Write $I(x)=1$ if all of the first 128 partial scores from $x$ are strictly positive, and $I(x)=0$ otherwise. Thus $I$ is the pass indicator in the [doubling experiment](perm_1932_pass_renewal.md). Put

$$
 b(x)=8-125 I(x),\qquad B_n(y)=\sum_{i=1}^n b(T^{-i}y),\qquad B_0(y)=0.
$$

A segment has nonnegative total balance precisely when at most 6.40% of its positions pass. A cycle through 8 would have strictly negative balance per lap. [Original problem as posed by Lagarias](https://www.ams.org/bookstore/pspdf/mbk-121-prev.pdf) · [Cycle bound for 8](perm_1932_critical_weight.md)

## An exact identity with finite lookback

**Theorem 1.** Every integer $y\ge2$ has a finite, computable nonnegative integer

$$
 H(y)=\max_{n\ge0}B_n(y).
$$

It satisfies the update

$$
 H(Ty)=\max\{0,H(y)+b(y)\}. \tag{1}
$$

To compute it, let $D(y)$ be minus the lowest partial score among the first 0 through 127 steps starting at $y$. It suffices to look back at most

$$
 280\bigl(25D(y)+376+200\lceil\log_2 y\rceil\bigr)
$$

steps. The exceptional fixed point 1 has $B_n(1)=8n$.

**The value at 8.** Here $D(8)=82$ and the exact maximum is $H(8)=425$, first attained 100 steps back at $T^{-100}(8)=1428$. In particular $H(1428)=0$, since any positive earlier gain would increase the maximum at 8. The shortest maximizing length makes this the last zero before 8. The [integer checker](../checks/perm_1932_reflected_balance.py) tests all 847,280 lengths allowed by the bound. The observed forward balances from 8 are nonnegative through 655,360,000 steps, including the first 10,000. Thus (1) reaches $H(T^{655360000}8)=4,530,242,175$ without hitting zero.

If $H$ stays positive on a forward tail of 8, then 8 escapes. Indeed, from the beginning of that tail (1) telescopes without truncation. All its prefix balances are bounded below by minus its initial $H$. This forces upper limiting pass frequency at most 6.40%, contrary to the cycle bound. More weakly, unbounded $H$ anywhere along the forward orbit suffices for escape, since a finite cycle has only finitely many $H$ values. A version allowing resets follows by putting $R(y)=I(y)\max(0,117-H(y))$. Equation (1) gives $H(Ty)-H(y)=b(y)+R(y)$. On a hypothetical cycle through 8, summing around a lap gives $\sum R=125\sum I-8L>(200\alpha-83)L$, by the [critical-weight bound](perm_1932_critical_weight.md), where $\alpha=\log_2(4/3)$. Each strict truncation contributes at most 117. Thus a lower limiting frequency of strict truncations at most $(200\alpha-83)/117$ would also prove escape. Arbitrarily long consecutive stretches without a zero would suffice as well, because a cycle has a bounded gap between zeros. The observed segment supplies one such stretch.

### Proof of finiteness

Put $\alpha=\log_2(4/3)$ and $\delta=200\alpha-83>1/140$. For the last inequality,
$1-3^{200}/2^{317}>1/200$, $\ln u\ge1-1/u$ for $u\ge1$, and $\ln2<7/10$ suffice.

We first show that every primitive cycle other than the fixed point 1 has strictly negative lap balance. On a segment with $F$ falls and endpoints $z,y$, the exact branch multipliers give

$$
 \log_2(y/z)=\alpha n-F+E.
$$

Here $E$ is the sum of $\log_2(1+s/(4x))$ over rises, with $s=-1$ when $x\equiv1\pmod3$ and $s=+1$ when $x\equiv2\pmod3$. On distinct inputs the negative terms, measured in natural logarithms, have total magnitude at most

$$
 \frac13+\frac1{12}\ln(1+4n).
$$

Indeed $-\ln(1-1/(4x))\le 1/(4x-1)$, and the smallest possible distinct inputs giving such terms are $1,4,7,\ldots$ (sum by the integral test).

If a cycle of period $L$ and minimum $m$ has $F/L\le83/200$, it must therefore satisfy

$$
 L/40000 < L(\alpha-83/200)\ln2
 \le\min\left(\frac{L}{4m-1},\ \frac13+\frac1{12}\ln(1+4L)\right).
$$

The same integer comparison used for $\delta$ gives the first strict inequality. Thus $m\le10000$ and $L<65536$. For the latter compare the two sides at 65,536, using $\ln(1+4\cdot65536)<13$, and note that the logarithmic bound divided by $L$ decreases. The checker exhausts this rectangle with exact forward and inverse steps. All cycles there have minimum, period and fall count $(1,1,0),(2,2,1),(4,5,2),(44,12,5)$. Of these only the fixed point has nonnegative lap balance, as direct evaluation of the pass indicator shows.

All remaining cycles have $F/L>83/200$. To see how this bounds their pass counts, write $S_i$ for the cumulative raw score and $m_i=\min_{i\le j<i+128}S_j$. A positive change $m_{i+1}-m_i$ requires a pass at $i$ and is at most 5. On a lap $m_L-m_0=8F-3L$ by periodicity of score differences. Thus $5\sum I\ge8F-3L$ and the lap balance is at most $83L-200F<0$.

Now consider any segment of $n$ steps with distinct input heights, starting at $z=T^{-n}y$ and ending at $y$. The same sliding minimum gives $5\sum I\ge8F-3n-D(y)$, since $m_n=S_n-D(y)$ and $m_0\le S_0$. Substitution in the multiplier identity gives

$$
 B_n(y)\le25D(y)-\delta n+200\log_2(y/z)
 +\frac{200}{\ln2}\left(\frac13+\frac1{12}\ln(1+4n)\right).
$$

Using $\ln2>2/3$, $\ln(28000)<11$, and $\ln v\le\ln(28000)+v/28000$ yields the convenient uniform bound

$$
 B_n(y)<25D(y)+376+200\log_2(y/z)-n/280. \tag{2}
$$

On an infinite orbit all inputs are distinct. On a cycle through $y\ge2$, deleting complete laps can only increase the balance. A maximizing suffix can therefore be chosen with distinct inputs. Since $z\ge1$, (2) proves the finite lookback bound. It also shows $B_n(y)\to-\infty$ on an infinite backward orbit. On a cycle this follows from negative lap balance. Taking the maximum over the empty suffix and all nonempty suffixes proves (1).

## What a large balance can guarantee

**Theorem 2.** Fix any finite segment of the actual orbit of 8 containing time zero, with at least 127 forward digits, and prescribe any additional finite string of forward branch digits. A set of positive integers of positive natural density matches the entire prescribed itinerary and starts with exactly $H(8)=425$. In particular its $H$ values match those of 8 at every observed checkpoint for which the pass windows were prescribed.

This permits an arbitrarily large balance followed by a reset on actual positive integers. Such a reset can even occur while every height in the part that exhausts the balance is at least its starting height and at most five times that height. The theorem concerns other representatives of the observations. It leaves open whether 8 itself ever resets.

### Why fixing the balance still allows every finite continuation

Write $H_m(y)=\max_{0\le n\le m}B_n(y)$. A bound uniform in the search range $X$ is important here. If $H(y)>H_m(y)$, a shortest maximizing suffix has length $n>m$, distinct inputs and positive balance. By (2) its start is at most

$$
 z\le 2^{(25\cdot381+376)/200}X\,2^{-n/56000}\qquad (y\le X),
$$

since $D(y)\le381$. For each $n$ a start specifies at most one endpoint. Summation over $n>m$ gives $\#\{2\le y\le X:H(y)>H_m(y)\}\le C X\,2^{-m/56000}$ for an absolute constant. The same argument with $B_n(y)\ge h$ and $n\ge1$ gives

$$
 \#\{2\le y\le X:H(y)\ge h\}\le C' X\,2^{-h/200}\qquad(h>0). \tag{3}
$$

For fixed $m$, the first $m$ inverse branch decisions are determined by $y\bmod 2^{2m}$ because the inverse consumes one binary digit on an even input and two on an odd input. To compute $H_m(y)$ from them one needs only the first 127 forward branch digits from $y$. A specified forward word of length $d$ fixes one class modulo $3^d$, as proved in the [residue-word count](perm_1932_fall_counts.md). The Chinese remainder theorem now shows that, given the first 127 forward digits, prescribing any additional $t$ digits leaves the relative distribution of $H_m$ unchanged. The uniform bound on $H>H_m$ lets $m$ tend to infinity. All these relative natural densities exist and the same independence holds for $H$. The prescribed word is fixed while taking this limit.

To see that the particular value at 8 has positive density with the stated history, choose $K_0$ so large that (3) makes the relative density of $H\le K_0$ at least $1/2$ in every 127-digit class. There are only finitely many classes, each of density $3^{-127}$. By the preceding independence, the lower bound holds in every longer forward word as well.

Take $n$ large enough to cover the prescribed past, include a maximizer of $H(8)$ and satisfy $B_n(8)+K_0<425$. Such $n$ exists since $B_n(8)\to-\infty$. From $T^{-n}8$, prescribe the whole $n$-step word to 8, the requested forward history and its arbitrary extension. On a positive-density subset of starts $z$ carrying this word we have $H(z)\le K_0$. At $y=T^nz$ the last $n$ balances are fixed, including the necessary lookahead. Hence

$$
 H(y)=\max\{H_n(y),B_n(y)+H(z)\}=425 .
$$

On the specified word $z\mapsto y$ is affine with constant positive slope, so the image of the positive-density set has positive natural density as well. This proves the itinerary assertion.

### A reset while the heights stay high

After the observed history prescribe $s$ plus rises. Each rise adds 8 to $H$, so the initial balance $A$ of the following block is at least $8s$. There is also a bound on $A$ independent of the following block, since each preceding step adds at most 8.

Choose a sufficiently large length $l$, put $f=\lfloor\alpha l\rfloor/l$, and prescribe the fall at position $i$ of the block by $\lfloor(i+1)f\rfloor-\lfloor if\rfloor$. Use the plus branch on every rise. Take $l$ large enough that $83/200<f<5/12$. Every twelve consecutive starting positions whose 128-step windows fit in this word include at least two passes. A position with phase $\{if\}\ge4/5$ passes because $\lfloor\{if\}+jf\rfloor>3j/8$ for every $j\ge1$. For $j\ge5$ this uses $f>83/200$, and for $j\le4$ it follows by checking the four floors. Rotation by $5/12$ visits at least two phases in $[41/50,1)$ in twelve steps. Replacing it by $f$ moves these left by less than $11(5/12-83/200)<1/50$ and leaves them above $4/5$.

The block therefore has at least $2\lfloor(l-127)/12\rfloor$ passes, and its total balance is less than $-A$ for all sufficiently large $l$. A path obeying (1) must hit zero within the block. At each prefix length $j\le l$ its multiplier before affine corrections is $2^{\alpha j-\lfloor jf\rfloor}$, between 1 and 4, with upper endpoint excluded. Each affine correction is nonnegative. For this fixed finite word, sufficiently large integer inputs $x$ thus give every intermediate height in $[x,5x)$. The positive density already proved supplies arbitrarily large such inputs.

There is a further limitation on a direct telescoping proof. Suppose one seeks $125I(x)-8\le V(x)-V(Tx)$ on all sufficiently large integers, with $V(x)=a\log x+g(x)$ and $g$ uniformly bounded (in particular, any finite table of corrections). On the balanced blocks the left side summed over the steps grows without bound, whereas the endpoint difference on the right is at most $|a|\log5+2\sup|g|$. Therefore no such uniform inequality exists. The obstruction applies to the stated uniform class of potentials. An inequality specific to the integer orbit of 8 is an open possibility.

The balance identity holds indefinitely. What is missing is an arithmetic reason that the forward path from 1428, after its zero there, cannot hit another zero, or a proof that its forward $H$ values are unbounded despite possible resets. The computations through 655,360,000 steps settle neither claim.
