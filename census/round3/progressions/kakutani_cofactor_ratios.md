# Which primes must change between Kakutani returns?

For the positive Kakutani map, divide by 2 if possible, otherwise by 3 if possible, and otherwise take $5x+1$. A core is a positive integer coprime to 6. Its next core is $(5x+1)/h$, where $h$ is the entire factor of $5x+1$ supported on 2 and 3. A *return* here starts at a source of clock 2 and ends at the next such source, using only clocks 2, 4 and 6. A complete return has one 2, then $s\ge1$ sixes, then $r\ge0$ fours. Its cofactor is the positive integer $v=(5x-1)/(4\cdot6^s)$. [Exact return tests](kakutani_small_clocks.md)

**Theorem 1 (sharp classification).** Among **all pairs of consecutive complete returns**, exactly one pair has its cofactor ratio, in lowest terms, supported on primes at most 19. The two returns and their cofactors are

| Start | End | Sixes | Fours | Cofactor |
|---:|---:|---:|---:|---:|
| 49,421 | 71,501 | 3 | 0 | 286 |
| 71,501 | 148,961 | 1 | 0 | 14,896 |

The ratio is $7448/143=(2^3 7^2 19)/(11\cdot13)$. Thus 19 is the smallest possible largest prime in a reduced ratio. From 148,961 the next two clocks are 2 and 384, so this pair cannot occur on an infinite small-clock path. On any hypothetical such path above 1, **every** adjacent ratio must involve a prime at least 23. The numerator or denominator can supply it.

For *any* prescribed finite set of primes, the corresponding list of pairs is finite and effectively computable. Both cofactors may have arbitrarily large common factors in the question being decided. A fixed set of allowed primes gives a finite algorithm for checking whether an entire cycle has all its cofactor ratios supported there.

## 1. The comparison over several returns

Index return starts by $x_i$, and use $s_i,r_i,v_i$ for their return data. For a comparison from $v_0$ to $v_J$, the returns at indices $0,\ldots,J$ must all exist. From the return formula,
$$
 q_i v_{i+1}=p_i v_i+c_i,\qquad
 p_i=5^{1+s_i+r_i},\quad q_i=2\cdot4^{r_i}6^{s_{i+1}},\quad
 c_i=5^{r_i+1}-3\cdot4^{r_i}>0.                                      \tag{1}
$$
Write $N=\sum_{i<J}(1+s_i+r_i)$, $P=5^N$, $D=\prod_{i<J}2\cdot6^{s_i}4^{r_i}$ and $Q=\prod_{i<J}q_i=D6^{s_J-s_0}$. Put $W=\min_{i<J}5^{s_i}v_i$. The exact comparison is
$$
 0<\log\frac{Qv_J}{Pv_0}
 =\sum_{i<J}\log\left(1+\frac{1-(3/5)(4/5)^{r_i}}{5^{s_i}v_i}\right)
 <J/W.                                                                  \tag{2}
$$

**Effective recurrence bound.** If $v_J/v_0$ is supported on a fixed finite prime set $S$, then $W\le C_S(1+N)^{K_S}$ with effectively computable constants *independent of $J$*. Enlarge $S$ to contain $2,3,5$. Then $R=Qv_J/(Pv_0)>1$ is a rational $S$-unit. At the end of the sixes realizing $W$ the core equals $1+2W$. A core step increases the height by at most a factor 3. Hence $x_J\le 3^N(1+2W)$ and
$$
 Pv_0<Qv_J=(D/6^{s_0})(5x_J-1)/4\le (5/4)6^N 3^N(1+2W).
$$
All prime exponents of $R$ in lowest terms have absolute value $O(N+\log(2W))$. The rational real-field case of Matveev's theorem gives $R-1\gg_S(2+N+\log(2W))^{-k_S}$ with effective constants. If $J\ge W$ the claimed bound follows from $J\le N$. Otherwise (2) gives $R-1<2J/W$. Combining and separating $\log(2W)\le N$ from $\log(2W)>N$ proves the polynomial bound; in the latter case $W$ itself is effectively bounded by an inequality $W\ll_S(1+\log(2W))^{k_S+1}$. [Matveev's bound in Bugeaud, Mignotte and Siksek, Theorem 9.4](https://annals.math.princeton.edu/wp-content/uploads/annals-v163-n3-p05.pdf)

For $J=1$, $W=5^s v$, $4^r\mid1+W$ and $s\le\log_5 W$, so $N=1+s+r=O(\log(2W))$. The effective recurrence bound thus gives a computable upper limit on $W$. Enumerating the finitely many $s,v$ underneath it determines every possible pair. For cycles, use the resulting directed edges between actual integer return starts and test the finite graph for cycles.

Finiteness is effective even at any prescribed separation $J$, with arbitrary intervening cofactors. Indeed, writing $W_i=5^{s_i}v_i$, one has $6^{s_i}v_i\le W_i^{\log_5 6}$, $4^{r_i}\le1+W_i$ and $x_{i+1}+1=2(5/4)^{r_i}(1+W_i)$. These give effective two-sided comparisons between $\log(2+x_i)$, $\log(2+W_i)$ and $\log(2+x_{i+1})$. Iterating them across fixed $J$ gives $N\ll_J\log(2+W)$. With arbitrary $J$, a repetition of an outside-$S$ cofactor value during a segment staying above height $X$ requires at least a positive power of $X$ core steps, since $1+2W\ge X$.

## 2. The exact certificate for primes through 19

Take $J=1$, write $u=v_1$, $t=s_1$, and set $S=\{2,3,5,7,11,13,17,19\}$. Assume $u/v$ is an $S$-unit. Let $w=\log W$. By (1), $0<R-1<1/W$ and $0<\log R<1/W$. The numerator and denominator of $R$ in lowest terms are at most $5^{r+1}(1+W)\le5(1+W)^3<W^5$, using $4^r\le1+W$ and $W\ge5$. Thus its exponent bound is $B<8w$. In Theorem 9.4 use degree 1, eight bases and logarithmic height bounds 3. The coefficient is less than $2\cdot30^{11}8^5 3^8<10^{26}$. Therefore
$$
 w<10^{26}(1+\log(8w)),\qquad w<10^{29},\qquad B<10^{30}.
$$
The middle bound follows by evaluating at $10^{29}$ and using monotonic decrease of $(1+\log(8w))/w$ above that point.

The following three lattice certificates successively exclude the indicated small positive values of $\log R$.

| Scale $T$ | Exponent bound | Excluded $\log R\le$ | Consequence |
|---:|---:|---:|---|
| $10^{280}$ | $10^{30}$ | $10^{-250}$ | $W<10^{250}$, $B<4700$ |
| $10^{40}$ | $4700$ | $10^{-36}$ | $W<10^{36}$, $B<670$ |
| $10^{32}$ | $670$ | $10^{-29}$ | $W<10^{29}$ |

For $S$ in increasing order let $b_j$ be the nearest integer to $T\log p_j$. If $\log R=\sum e_j\log p_j$ falls in $(0,\delta]$, the nonzero lattice vector $(e_1,\ldots,e_7,\sum b_je_j)$ has squared length at most $7B^2+(T\delta+4B)^2$. The checker constructs the $b_j$ from enclosing rational series, finds an integer change of basis, and checks that its determinant is $\pm1$. For the resulting Gram matrix it computes every successive ratio of leading principal determinants. These squared orthogonal lengths all exceed the proposed upper bound. Projecting a nonzero integer combination off the basis vectors preceding its last nonzero coefficient proves the exclusion. The reduction software selects a basis; the inequalities certifying it are exact.

It remains to enumerate $W<10^{29}$. For any positive integer $n$, write $n_{\bar S}$ for the result of stripping the primes in $S$. Then $g=v_{\bar S}=u_{\bar S}$ divides $c=5^{r+1}-3\cdot4^r$ by (1). There are only 49 possibilities $0\le r\le48$. Factor each $c$ with primality proofs and enumerate all its divisors coprime to $S$. The first cofactor in a pair is $2$ or $3\bmod4$, is $1\bmod5$, and is coprime to 15. It is even exactly when $r=0$. Consequently enumerate $v=2ga$ when $r=0$, otherwise $v=ga$, with $a$ supported on $\{7,11,13,17,19\}$. For each $5^s v<10^{29}$ the final tests are $5^s v\equiv2\bmod3$ and $v_2(1+5^s v)=2r$. These are the exact first-return tests. The checker reconstructs the second return and keeps precisely $u_{\bar S}=g$. It checks 194,656 first returns and yields the single pair in Theorem 1. Direct replay gives clocks $2,6,6,6,2,6,2,384$ ending at 4,849. [Exact Python and PARI/GP checker](check_kakutani_cofactor_ratios.py)

## 3. A bound on the product of clocks across arbitrary intervening runs

Fix $J\ge1$ and include $2,3,5$ in $S$. For every $\epsilon>0$ with $\epsilon<1$,
$$
 (v_0v_J)_{\bar S}\gg_{S,J,\epsilon} (Qv_J)^{1-\epsilon}.               \tag{3}
$$
For any fixed $J$, this implies the two bounds
$$
 D\ll_{J,\eta} x_0^{1+\eta},\qquad 5^N\ll_{J,\eta} x_J^{1+\eta}
 \quad(\eta>0).                                                         \tag{4}
$$
Both exponents 1 are sharp. In a single return take $v=26$, let $s$ range over positive even integers, and take $r=0$. This gives $x_0=(104\cdot6^s+1)/5$ and $x_1=1+52\cdot5^s$. Arbitrarily large even $s$ also make the next return complete, as checked below.

To prove (3), expand (1) over the $J$ returns:
$$
 H=Qv_J=Pv_0+\sum_{i<J}(U_i-V_i),\quad
 U_i=5^{r_i+1}Q_{<i}P_{>i},\quad V_i=3\cdot4^{r_i}Q_{<i}P_{>i}.
$$
Here $Q_{<i}$ and $P_{>i}$ are products of $q$'s before and $p$'s after $i$. Put $k_i=\sum_{l>i}(1+s_l+r_l)$, summing only through $J-1$. The 5-valuations of $V_i,U_i$ are $k_i,k_i+1+r_i$. From the last return backwards these interlace strictly, and the valuation of $Pv_0$ is $N$, larger than them all. No nonempty subset on the right sums to zero by its unique least 5-valuation. A proper vanishing subsum involving $H$ would give a vanishing complementary subset. The tuple is primitive: $U_0$ is a pure power of 5, and $V_{J-1}$ is a 5-unit. Its largest absolute coordinate is $H$, since every $U_i>V_i$ and $U_i/(Pv_0+\sum_{l<i}(U_l-V_l))=1/(5^{s_i}v_i)$ when all terms are transported to the final scale.

Evertse's Corollary 1 says that for a primitive nondegenerate signed zero sum of fixed length, the product of the outside-$S$ parts of its terms is $\gg \|\mathbf{x}\|_\infty^{1-\epsilon}$. Only the terms $Pv_0$ and $Qv_J$ can contribute outside $S$. This proves (3). Apply the same corollary to $C=H-Pv_0=\sum_i(U_i-V_i)>0$. The same distinct valuations and primitive pair prove nondegeneracy and primitivity. It follows that $[C]_S=C/C_{\bar S}\ll C^\epsilon$. These uses of the corollary are ineffective in height. [Evertse, *On sums of S-units and linear recurrences*, Corollary 1, p. 227](https://www.numdam.org/item/CM_1984__53_2_225_0.pdf)

From (3), $Q\ll v_0H^\epsilon$ and $P\ll v_JH^\epsilon$. Thus $D\ll x_0H^\epsilon$ and $P\ll x_JH^\epsilon$. Since $H\le(5/4)Dx_J$, $x_J\le3^Nx_0$, $2^N\le D\le6^N$, one can absorb the powers of $H$ by choosing $\epsilon$ sufficiently small. This gives (4). For sharpness, $s=2$ gives a second complete return at 1,301 of type $(1,1)$. Choose $s=2+2k\,\mathrm{ord}_{576}(5)$. Then $x_1\equiv1301\bmod576$, and $576=12(2\cdot6\cdot4)$ is the starting modulus for that second return. This supplies infinitely many examples for both sides of (4).

## 4. Consequences for irregular infinite paths

The remainder concerns a hypothetical nonrepeating orbit with all clocks small. Its integer heights tend to infinity. In every window of core steps $[n,2n)$ the number of clock-2 steps tends to infinity. Consequently the number of returns up to step $n$, divided by $\log n$, tends to infinity. Indeed the running height at step $n$ is at most $C(5/\sqrt{12})^n$: every clock 2 forces a 6, giving a lower bound $(2/\sqrt{12})(\sqrt{12})^n$ for the product, and the sum of reciprocal heights is finite by the previous occupation theorem. If a window had boundedly many clock-2 steps, extend it to the preceding and following return starts. It then spans a bounded number of returns. Its clock product is at least $(2/\sqrt{12})(\sqrt{12})^n$, whereas (4) bounds it by $O((5/\sqrt{12})^{(1+\eta)n})$ for any $\eta>0$. These bounds contradict one another for small $\eta$. Summing over dyadic windows proves the consequence. [Occupation and growth estimates](kakutani_occupation.md)

There is a stronger prime-divisor conclusion than merely requiring the appearance of new primes. For any fixed finite $S$ and any $\delta>0$, at all return indices except a set of **upper Banach density zero**,
$$
 (v_i)_{\bar S}\ \ge\ x_i^{1-\delta}.                                   \tag{5}
$$
Here zero upper Banach density means the exceptional proportion tends uniformly to zero over long intervals of return indices. Three details prove this assertion.

1. Fix a number $J$ of returns. Eventually $D\le x_0^2$ on every such window by (4), with indices translated to its start. Every intermediate return height is at least $x_0^{1/2}$: on a prefix of the window with clock product $D'$, its height is at least $x_0(D')^{\log_6 5-1}$, and $\log_6 5>3/4$. Thus at most $4/\alpha$ indices in this window can have individual clock product at least $x_i^\alpha$. This bound is independent of $J$. Taking arbitrarily large fixed $J$ proves zero upper Banach density of such indices, in particular for those with $6^{s_i}\ge x_i^\alpha$.
2. Fix a prime $p\in S$. Positions with $p^{v_p(v_i)}\ge x_i^\alpha$ have gaps tending to infinity. Otherwise two such positions recur at a fixed positive separation $J$. Their common $p$-power divides $C=Qv_J-Pv_0$. But $[C]_S\ll C^\epsilon$, and (4) and the elementary size bounds above give $C<H\ll_J\min(x_0,x_J)^8$. Choosing $\epsilon<\alpha/8$ contradicts growth of both heights. A finite union of sets with gaps tending to infinity has zero upper Banach density.
3. Now $v_i=(5x_i-1)/(4\cdot6^{s_i})\ge x_i/6^{s_i}$. Take $\alpha<\delta/(1+|S|)$ in the first two steps and strip the $S$-part from $v_i$ to obtain (5). Enlarging $S$ by $2,3,5$ at the outset only strengthens the statement.

**Remaining question.** The finite classification does not bound the primes in the quotients on an arbitrary integer path. In fact every prescribed finite return word can exhibit distinct arbitrarily large prime divisors at all its cofactors. The allowed starting progression for the word has modulus $12$ times its clock product. On this progression each cofactor is affine in the progression parameter with nonzero slope supported on $2,3,5$. Choose a different large prime for each cofactor, avoiding the finitely many positive constants $C$ for subsegments in (1). The Chinese remainder theorem makes each cofactor zero modulo its designated prime. The identity $Qv_j-Pv_i=C$ ensures that none of the other cofactors shares that prime. Thus the finite-word tests admit arbitrary prime changes. Whether an actual positive orbit can realize such changes indefinitely while avoiding clock 8 and every larger clock remains open.
