# A necessary word-complexity condition for a counterexample to CLS-056

CLS-056 asks whether every positive Collatz orbit reaches 1 or visits 5 or 7 modulo 8. At successive odd inputs $n\equiv1\pmod8$ of an avoiding orbit put $x=(n+7)/8$. The two legal continuations, in this coordinate, are
$$
 A(x)=(3x+1)/4\quad(x\equiv1\pmod4),\qquad
 B(x)=9x/8\quad(x\equiv0\pmod8).
$$
Otherwise halt. The input $x=1$ is fixed. Every counterexample gives an infinite trajectory with $x>1$ under this partial map. This is the census reduction obtained by tracking the next odd input of residue 1 modulo 8. [Yolcu, Aaronson and Heule, Proposition 4.15](https://emreyolcu.com/research/rewriting-collatz.pdf) · [Census reduction and checker](yah_avoid57.md)

Let $p(h)$ count the different consecutive strings of $h$ letters in one infinite $A,B$ itinerary. A periodic word is read around its cycle, including across the join.

**Theorem.** If $p(h)\le 11h+1$ for every $h\ge1$, the only positive infinite trajectory is the fixed point $x=1$. More quantitatively, start at any $x>1$ and set $h=\lceil12\ln(2x)\rceil$. Within the first $12h+1$ branch tests, the trajectory either halts or exhibits more than $11t+1$ distinct length-$t$ words for some $t\le h$.

This excludes, for example, every itinerary obtained by rotating a circle through a fixed angle and labelling at most eleven half-open intervals with $A$ and $B$. For a word of length $h$, the translated interval endpoints cut the circle into at most $11h$ half-open intervals on each of which the whole word is constant. This applies to both rational and irrational rotation angles. The condition is on the branch word of the reduced system.

## How repetition forces equality

A legal word of length $h$ with $b$ letters $B$ acts by an affine map with denominator $2^{2h+b}$ and odd slope numerator. Two integer starts reading the word are therefore congruent modulo $2^{2h+b}$. Both branches send a positive input $u$ to a value at most $(9/8)u$. In particular the first $11h+2$ starting positions, indexed from 0, have heights at most $x(9/8)^{11h+1}<4^h$. The last inequality follows from $\ln(4/(9/8)^{11})>1/12$ and the definition of $h$. Two different heights in this interval must read different length-$h$ words if both words exist.

The images of $A$ and $B$ are respectively 1 modulo 3 and 0 modulo 9, and each branch is injective. Thus a repeated height implies the start itself is periodic. In the absence of repetition, reading through position $12h$ gives the claimed distinct words or halts.

## A cycle is long enough for the same argument

We show that a nontrivial positive cycle of least height $m$ and primitive period $L$ would satisfy
$$
L>132\ln(2m)+12.                                                    \tag{1}
$$
Let $b$ count the $B$ branches on it. The product of the slopes is $R=3^{L+b}/2^{2L+b}$. The cycle must include an $A$, and multiplication of the actual height ratios gives
$$
0<1-R\le-\ln R=\sum_{x_i\text{ using }A}\ln(1+1/(3x_i))\le L/(3m).
$$
The real two-factor logarithm bound in degree one gives $\ln(1-R)>-2\cdot10^9(1+\ln(3L))$. Its height parameters can be 1 and 2 for bases 2 and 3, and the largest exponent is at most $3L$. [Bugeaud, Mignotte and Siksek, Theorem 9.4](https://annals.math.princeton.edu/wp-content/uploads/annals-v163-n3-p05.pdf)

Suppose (1) fails. Combining the inequalities yields $L<3\cdot10^{11}(1+\ln(3L))$, so $L<10^{14}$ by monotonicity of $(1+\ln(3L))/L$ for $L\ge1$. Put $\theta=\ln2/\ln3$. Whenever $p/q$ is reduced, $|q\theta-p|<1/q$, and $q>6L$, the nonzero integer $(2L+b)p-(L+b)q$ gives $(2L+b)\theta-(L+b)>1/(2q)$, using $R<1$ for the sign. Thus $-\ln R>1/(2q)$, and $1-R>1/(4q)$ by $1-e^{-t}\ge\min(t/2,1/2)$ for $t\ge0$. In particular $m<4qL/3$. The two rational approximations below suffice.

| Bound on $L$ | $p$ | $q$ | Consequence |
|---:|---:|---:|---|
| $10^{14}$ | 483615324366283 | 766512153894657 | $m<2^{98}$, hence $L<9200$ under the assumed failure of (1) |
| 9200 | 79335 | 125743 | $m<2^{31}$ |

The [checker](check_yah056_complexity.py) certifies the rational approximations by bounding the tails of the logarithm series. It also proves termination for every $1<x\le2^{31}$ directly. A legal prefix defines a class $x=r+2^H t$ on which its endpoint is $c+st$ with $s$ odd. For each next branch, exactly one residue of $t$ modulo 4 or 8 makes $c+st$ legal. Branch on these residues, keeping the least nonnegative representative of each class, and discard it if it exceeds the cutoff. Once $2^H$ exceeds the cutoff the class has at most one candidate. This leaves 3,071 positive candidates including 1. From each original candidate other than 1, an unavailable branch occurs within 20 tests. Thus (1) cannot fail. The numerical cutoff serves only to close this inequality.

For a cycle, now start at its minimum and take $t=\lceil12\ln(2m)\rceil$. By (1), its first $11t+2$ positions are distinct. They therefore give $11t+2$ different length-$t$ words. For the quantitative assertion from an arbitrary phase $x$, if a height repeats among the initial $11h+2$ positions, then $L\le11h+1$, $m\le x$, and $t\le h$. The first $L+t-1$ letters then include every length-$t$ word on the cycle. This completes the proof.

## A stronger obstruction if the expansion frequency exists

On an escaping orbit with limiting $B$-frequency $\beta$, put $\gamma=(1-\beta)\ln(3/4)+\beta\ln(9/8)$. Then $\gamma\ge0$. If $\gamma>0$,
$$
\liminf_{h\to\infty}\frac{p(h)}h\ \ge\ \frac{(2+\beta)\ln2}{\gamma}.
$$
If $\gamma=0$, the ratio tends to infinity. Indeed escape gives $x_i\to\infty$, so the average of the $A$-branch logarithmic corrections tends to zero, and $\ln x_i=\gamma i+o(i)$. For any fixed $C>0$, every length-$h$ window starting before $Ch$ contains $\beta h+o(h)$ expansions uniformly, by subtracting prefix counts. All starting heights in this range have logarithm at most $C\gamma h+o(h)$. When $C\gamma<(2+\beta)\ln2$, they are smaller than the modulus attached to any repeated word. All these windows must therefore differ. Let $C$ approach the stated ratio, or grow arbitrarily when $\gamma=0$.

## Positive periodic completions test the role of integrality

Extend the two branches to rationals of denominator coprime to 6, using the same input congruences. For every finite branch word $W$, bound $X>1$, modulus $M\ge1$ coprime to 6, and residue $r\bmod M$, infinitely many nonintegral positive rational cycles have the following three properties simultaneously: one phase starts $W$ in residue $r$, all heights exceed $X$, and every reduced denominator is coprime to $6M$.

To construct them, consider words $WP B^j A^k$ in chronological order. Here $P$ consists of $M-1$ pairs, each $AB$ or $BA$. The affine map of $WP$ has positive slope $s$ independent of the choices, and intercept $c_P\ge0$. The full slope is $R=s(9/8)^j(3/4)^k$. Prescribe $j,k$ modulo $\varphi(M)$ for $M>1$ so that total counts of $A,B$ are respectively 1 and 0 modulo $\varphi(M)$. For $M=1$ use no restrictions. For any fixed $0<\delta<1/2$, there are arbitrarily large $j,k$ in these classes such that $1-\delta<R<1-\delta/2$. Indeed $\ln(9/8)/\ln(4/3)$ is irrational by unique factorization, so multiples of the first logarithm are dense modulo the second, also after restricting both exponents to the prescribed progressions.

The fixed point at the initial phase is
$$
x=\frac{1-(3/4)^k+(R/s)c_P}{1-R}.
$$
For large $k$, this lies between $1/(2\delta)$ and $2(1+\max_P c_P/s)/\delta$. The finitely many prefixes of $WP$ have positive slopes, so choose $\delta$ small enough in advance to keep all these heights above $X$. The subsequent $B$ run increases and the $A$ run decreases to $x$, keeping the whole cycle above $X$.

For total counts $a,b$, every phase has denominator dividing $2^{2a+3b}-3^{a+2b}$ by the cyclic affine identity. This is coprime to 6 and is $4-3=1\pmod M$ under the prescribed counts when $M>1$. The equation at each step and the odd denominators force the correct input class modulo 4 or 8, so the prescribed branches are realised. Modulo $M$, each pair in $P$ acts by one of $(27x+9)/32,(27x+8)/32$. These are permutations with outputs differing by an additive generator. Thus at each pair the reachable set grows by at least one until full: a nonempty proper subset cannot be invariant under translation by a generator. We may choose $P$ to make the full composite send $r$ to $r$, since the suffix is invertible modulo $M$. Its fixed point is unique there because $1-R$ is a unit.

Finally $x-1=(3/4)^k(y-1)$ at the end of the $A$ run, with $y$ the starting height of that run. If $x$ were an integer, so would $y$ be, since the verified branches preserve integrality forwards. Thus $3^k\mid x-1$, impossible for large $k$ by the fixed upper bound on $x$ and $x>X>1$. No other phase can be integral either. As $k$ is unbounded while every word also contains a $B$, infinitely many distinct cycles are obtained. For a reproducible example, the checker realises all eight three-letter words, starts at residue 2 modulo 5, and stays entirely above 250.

**Remaining gap.** Every finite binary branch word occurs for arbitrarily large positive starts, by the residue-class construction above. In particular a finite itinerary can contain every one of the $2^h$ words of any specified length $h$. The theorem rules out low complexity for a counterexample. It supplies no upper bound on complexity for one integer trajectory that continues forever. CLS-056 remains open.

A subsequent argument bounds the number of indefinitely surviving integers below each height and excludes some itineraries containing every finite branch word. [Survivor count and proof](yah056_survivors.md)
