# Can a positive Kakutani orbit avoid division factors of 8 or more?

A core is a positive integer coprime to 6. On cores write $G(x)=(5x+1)/h$, where $h=2^{v_2(5x+1)}3^{v_3(5x+1)}$ is the entire division factor, or clock. We ask whether every core $x>1$ eventually uses $h\ge8$. This first-exit question remains open. The results below give an exact forward and reverse return map, exclude families of infinite itineraries, and prove a uniform sub-square-root bound for possible exceptions.

The only smaller clocks are $2,4,6$. From a core $-1\bmod3$, clock 4 preserves the sign and clock 2 changes it to $+1$. From $+1\bmod3$ only 6 is allowed, and either output sign is possible. From an unrestricted positive orbit that reaches 1 for the first time, the last clock must be at least 8: the only small-clock predecessor of 1 is 1 itself. Thus a counterexample would already disprove global convergence. Conversely a proof of first exit would force these larger clocks infinitely often on every orbit avoiding 1. The growth between those clocks would still need to be controlled. [Previous Kakutani results](kakutani_rising_runs.md)

## 1. Forward and reverse returns

An infinite small-clock orbit other than 1 must use 2 infinitely often. With only 4 and 6 left, once a state is $-1\bmod3$ every subsequent clock is 4. Then $4^j\mid x+1$ for every $j$, since clock 4 multiplies $x+1$ by $5/4$. Staying at $+1\bmod3$ forever would instead give $6^j\mid x-1$ for every $j$, since clock 6 multiplies $x-1$ by $5/6$. This forces $x=1$.

A source of clock 2 is exactly $x\equiv5\bmod12$. From it a completed return to the next such source has clock list $2$, then $s\ge1$ sixes, then $r\ge0$ fours. Put
$$
 s=v_3(5x-1),\qquad v=\frac{5x-1}{4\cdot6^s}.
$$
The return exists precisely if all three tests hold:

1. $v$ is an integer.
2. $2\cdot5^s v\equiv1\bmod3$.
3. $v_2(1+5^s v)$ is even, say $2r$.

In that case
$$
 w=1+2\cdot5^s v,\qquad
 x'=2\cdot5^r\frac{1+5^s v}{4^r}-1.                                      \tag{1}
$$
Here $w$ is the first negative-sign core after the sixes and $x'$ is the next source of clock 2. In particular $v$ is positive, coprime to 15 and $v\equiv1\bmod5$.

Indeed, immediately after clock 2 the height is $z=(5x+1)/2$. During the sixes, the shifted heights are $z_j-1=(5/6)^j(z-1)$. At a successful exit from the sixes $z_s-1$ is even and is $1\bmod3$, so $s=v_3(5x-1)$ and the first two tests are necessary. Conversely these tests give $z_j=1+2\cdot6^{s-j}5^jv$, a core at every $0\le j\le s$, with precisely the required signs. During the fours the shift $w+1=2(1+5^s v)$ is multiplied by $5/4$ on each step. A clock-2 source has $v_2(x'+1)=1$. This proves the third test and the exact return, including $r=0$. Failure of any test forces a larger clock before the next return by the sign rules and the preceding infinite-tail argument.

**Unique reverse decoding.** A single allowed predecessor of $y$ must be $(hy-1)/5$. Modulo 5 the three clocks have distinct nonzero residues, so there is at most one. At a return endpoint $x'$ the entire preceding pair of runs, if present, is determined by
$$
 r=v_5(x'+1),\qquad w=4^r\frac{x'+1}{5^r}-1,\qquad
 s=v_5(w-1),\qquad v=\frac{w-1}{2\cdot5^s},\qquad
 x=\frac{4\cdot6^s v+1}{5}.
$$
These formulas follow from (1), since $v$ is a 5-unit and $w+1\equiv2\bmod5$. For an arbitrary proposed endpoint one checks $s\ge1$, integrality and the forward tests before accepting the predecessor.

## 2. Excursions that cannot persist

Subtraction in (1) gives the exact sign test
$$
 \frac{5\cdot4^r}{2}(x'-x)=
       (5^{r+s+1}-2\cdot4^r6^s)v+5^{r+1}-3\cdot4^r.                      \tag{2}
$$
In particular:

- If $s\le5$, then $x'>x$ for every $r$: already $(5/2)(5/6)^5>1$, and the final difference in (2) is positive. Thus every additional cycle using only the small clocks must contain at least six consecutive sixes. On such a cycle each rising run ends with exactly one clock 2. The earlier 38-run theorem therefore also requires at least 38 clock-2 sources in its primitive period.
- If $s\ge2r+6$, then $x'<x$. Indeed
  $$
   \frac{x'+1}{x+1}
      < (5/2)(5/4)^r(5/6)^s(1+5^{-s})
      \le (5/2)(5/6)^6(1+5^{-6})(125/144)^r<1 .
  $$
  An infinite tail of such returns is impossible by strict descent in the positive integers. This covers variable run lengths without any upper bound on either length.

There is also a local obstruction on the cofactor $v$. When two successive returns exist, the first $v$ must be $2$ or $3\bmod4$. If $v\equiv1\bmod4$, the third forward test fails. If $4\mid v$, then $r=0$ and $x'=1+2\cdot5^s v$; now $5x'-1\equiv4\bmod8$, so the next cofactor cannot be integral. Since $v\equiv1\bmod5$, a power of 2 would have exponent divisible by 4 and is excluded in both cases.

**A forced prime divisor.** For any two consecutive complete returns, at least one of their two cofactors has a prime divisor congruent to $3\bmod4$. Such a prime is at least 7 since the cofactors are prime to 15. In particular a path whose cofactors have only 2 and primes $1\bmod4$ as factors cannot complete two consecutive returns, even when the set of such primes is unbounded.

To see this, write $v,u$ for the two cofactors. An odd cofactor of a completed return must be $3\bmod4$ by the third forward test, proving the assertion whenever either is odd. If both are even then the first $r$ is zero and (1) gives $2\cdot6^t u=5^{s+1}v+2$, where $t\ge1$ is the second six-run length. The left side is divisible by 8. Multiplication by 5 fixes every even residue modulo 8, so $v\equiv6\bmod8$. Its odd part $v/2$ is $3\bmod4$ and therefore has the asserted prime divisor.

## 3. Consecutive cofactors and prime divisors

**Theorem.** Fix a finite set $S$ of primes. There are only finitely many distinct positive return starts $x$ for which two successive returns exist and both their cofactors have all prime factors in $S$. In particular on a nonrepeating infinite small-clock orbit, eventually at least one cofactor in **every consecutive pair** has a prime divisor outside $S$. On an infinite path with all cofactors supported on one fixed $S$, a cycle is the only possible behavior.

**Proof.** Write $(s,r,v)$ for the first return and $(t,r',u)$ for the second. Expressing $x'$ in both sets of variables gives
$$
 2\cdot4^r6^t u+3\cdot4^r=5^{r+1}+5^{r+s+1}v.                           \tag{3}
$$
If $u,v$ are supported on $S$, all four terms are units in the rational multiplicative group generated by $S\cup\{2,3,5\}$. Both terms on the right are divisible by 5 and $3\cdot4^r$ is a 5-unit. A vanishing proper subsum of the signed identity could only equate two terms on opposite sides, forcing equality of the complementary pair as well. This is impossible at 5. After division by $3\cdot4^r$, (3) is a nondegenerate three-variable unit equation with fixed coefficients. The Evertse–Schlickewei–Schmidt theorem gives finitely many normalized triples. The first right-hand ratio $5^{r+1}/(3\cdot4^r)$ determines $r$. The ratio of the two right-hand terms is $5^s v$, whose 5-adic valuation determines $s$ and hence $v$. Thus the triple determines $x$. A nonrepeating path visits each of these finitely many $x$ at most once. The finiteness theorem is an external input; this argument supplies no numerical cutoff for the possible heights. [Evertse, Schlickewei and Schmidt, Theorem 1.1](https://annals.math.princeton.edu/2002/155-3/p04)

## 4. Exact survival law and a uniform interval estimate

Let $B_k(I)$ count the positive cores in an interval $I=[a,a+X)$, $a\ge1$, whose first $k$ clocks all belong to $\{2,4,6\}$. With rows and columns ordered by sign $-1,+1\bmod3$, set
$$
 A(t)=\begin{pmatrix}4^{-t}&2^{-t}\\6^{-t}&6^{-t}\end{pmatrix}.
$$
Let $d$ be the unique positive root of $(1-4^{-d})(1-6^{-d})=12^{-d}$. It is approximately $0.49519323$ and strictly smaller than $1/2$. Uniformly in $a$, $X\ge1$ and $k\ge0$,
$$
 B_k(I)=\frac X3\left[\frac{15}{14}\,2^{-k}
              -\frac1{14}(-1/12)^k\right]+O(X^d).                        \tag{4}
$$
In particular only $O(X^d)$ cores in **any** interval of length $X$ can avoid a larger clock forever. The same bound applies after just $\lceil(1-d)\log_2 X\rceil$ steps.

**Proof.** A legal sign path of length $k$, including both endpoint signs, has clock product $H$. It gives exactly one starting class modulo $6H$. Indeed iteration gives $Hy=5^kx+b$ with $b$ determined by the clocks. Requiring the final $y$ to be a prescribed unit modulo 6 determines one class of $x\bmod 6H$. Conversely starting from this class, integrality at each intermediate step follows from the final numerator congruence modulo the partial clock product (5 is invertible at 2 and 3). Reading the recursion backwards modulo 6 recovers the prescribed sign of every intermediate core. Thus all the listed clocks remove the full factors at 2 and 3. The classes for different paths are disjoint.

The exact natural density conditional on being a core is $(1/2)\boldsymbol1^\mathsf{T}A(1)^k\boldsymbol1$. The eigenvalues are $1/2,-1/12$ and the first two probabilities are $1,13/24$. This yields the bracket in (4).

To control finite intervals, the spectral radius of $A(t)$ decreases continuously from 2 to 0 and equals 1 at $d$, by its characteristic equation. At $t=1/2$ the defining left side exceeds the right because $\sqrt6>1+\sqrt2$, proving $d<1/2$. Take a positive eigenvector $v_*$ of $A(d)$ with eigenvalue 1. For each initial sign, split unit mass among sign paths, assigning each child with clock $h$ the fraction $h^{-d}v_{*,\mathrm{end}}/v_{*,\mathrm{start}}$ of its parent's mass, where the signs refer to the single edge. Stop when the depth reaches $k$ or $H\ge X$, whichever comes first. Each stopped path has $H\le6X$ and mass bounded below by a fixed multiple of $(6X)^{-d}$. There are therefore $O(X^d)$ leaves. For a depth-$k$ leaf its count in $I$ differs from $X/(6H)$ by at most 1. For a leaf cut early, its whole class contains at most one start in $I$ and its descendants' total density is at most $1/(6H)$. This again costs at most 1 in the comparison to the exact depth-$k$ density. Summing proves (4).

### The law at a source of clock 2

Among $x\equiv5\bmod12$, the exact natural density of having **at least $j$ complete returns** is $(2/15)^j$. More precisely, prescribing $j$ consecutive pairs $(s_i,r_i)$ with $s_i\ge1,\ r_i\ge0$ gives exactly one class modulo $12H$, where $H=\prod_i 2\cdot6^{s_i}4^{r_i}$. To see this, prescribe the terminal source $x'\equiv5\bmod12$ and solve the same affine congruence backwards. The intermediate signs are forced, the starting clock is 2, and the terminal residue ensures that the next clock is also 2. The relative density of the class is $1/H$. In particular **every finite sequence of return lengths occurs at arbitrarily large positive integer starts**.

Summing over one pair gives
$$
 \sum_{s\ge1,\ r\ge0}\frac{1}{2\cdot6^s4^r}=\frac{2}{15}.
$$
For $j$ pairs the sum factors. The passage from finite to countable unions is justified by first truncating the total clock length at $k$. All omitted starts must survive $k$ small clocks, whose upper relative density tends to zero by (4). Conditional on completing $j$ returns, their $s_i,r_i$ are independent in this natural-density law, with probabilities $5/6^{s_i}$ and $(3/4)4^{-r_i}$ respectively. This is a statement about varying integer starts at fixed $j$.

### Growth required of an individual escaping path

Let $\beta=\log_5 2$. On any finite or infinite segment made entirely of small clocks, the number of **distinct** core heights in any interval of length $X\ge2$ is $O(X^\beta)$, with a uniform constant. Set $k=\lceil\log_5 X\rceil$. Apart from the initial $k$ positions, each height has a $k$-step small-clock past. There are at most $2^{k+1}$ legal sign paths including both endpoints. The identity $Hy=5^kx+b$ for a fixed path places its final $y$ in one class modulo $5^k$, since $H$ is a unit at 5. This class contributes at most one integer in the interval. Thus the count is at most $k+2^{k+1}$, as claimed.

Consequently a nonrepeating small-clock path through time $n$ must reach a height $\gg n^{\log_2 5}$ by that time. This excludes every path whose running maximum is $o(n^{2.321928\ldots})$, where the exact exponent is $\log_2 5$.

### Excluding variable returns chosen by an irrational rotation

In particular, no **aperiodic** infinite return sequence produced by labelling at most three half-open intervals of an irrational circle rotation by fixed pairs $(s,r)$ occurs at a positive integer start. The lengths of those pairs may be arbitrarily large. This includes every Sturmian ordering of two distinct return types. Here a rotation coding means recording the label containing $\xi+j\alpha\bmod1$ at each return index $j$, with $\alpha$ irrational.

For a return type write $H=2\cdot6^s4^r$ and $P=5^{1+s+r}$. Let $h,p$ be the means of $\log H,\log P$ under interval length. Over every $\ell$ consecutive positions, the sums are $h\ell+o(\ell)$ and $p\ell+o(\ell)$ uniformly in the starting position. Indeed, the normalized geometric sums for each nonconstant Fourier mode of the rotation tend to zero uniformly in the initial phase. Approximation of each interval indicator above and below by continuous functions and then by trigonometric polynomials gives the claimed uniform averages.

An aperiodic return sequence forces all its core heights to be distinct by determinism. The orbit interval bound just proved, summed over dyadic intervals with weight $1/x$, gives $\sum 1/x<\infty$ on such a path. Thus the additive correction $\sum\log(1+1/(5x))$ across all clocks is bounded. Telescoping at return endpoints gives $\log x_j=(p-h)j+o(j)$. A negative $p-h$ is impossible.

With $b\le3$ interval endpoints there are at most $b\ell$ different words of length $\ell$: the first $\ell$ inverse translates of the endpoints cut the phase circle into at most that many half-open arcs. Two equal words therefore start among the first $b\ell+1$ positions. The product of their clocks divides the nonzero difference of the two starting integers, by the word congruence. Its logarithm is $h\ell+o(\ell)$, whereas the logarithm of the absolute difference is at most $b(p-h)\ell+o(\ell)$. This would require $h\le3(p-h)$. But each block has $H\ge(\sqrt{12})^{1+s+r}$, so $H^4/P^3\ge(144/125)^{1+s+r}>1$. Averaging gives $h>3(p-h)$, a contradiction.

For a Sturmian binary coding one can see the two ingredients directly: a mechanical word of slope $\alpha$ has $\ell\alpha+O(1)$ occurrences of its second type in every length-$\ell$ block and at most $\ell+1$ such blocks. Periodic sequences with many variable returns and aperiodic sequences of higher complexity remain possible in this test.

## 5. What finite congruences miss

Consider the word consisting of a 2 and then $s$ sixes, repeated. Its fixed point in the original core coordinate is
$$
 q_s=\frac{2\cdot6^s-5^s}{2\cdot6^s-5^{s+1}} .
$$
For $s\le5$ the affine map of the word has slope greater than 1 and a positive additive constant, so it has no positive fixed point. For $s=6,7,8$ the fixed points in lowest terms are respectively $77687/15187$, $481747/169247$, and $2968607/1406107$. For $s\ge9$ one has $1<q_s<2$, since $q_s=1+4/(2(6/5)^s-5)$. Each $q_s$ for $s\ge6$ is a positive rational core in the sense that its numerator and denominator are units at 2 and 3. The word really occurs there: $q_s$ has negative ternary sign, its clock 2 is exact, and if $z=(5q_s+1)/2$, then $z-1$ is $6^s$ times a rational number of 2-adic valuation 2 and 3-adic valuation 0. Indeed $z-1=4\cdot6^s/(2\cdot6^s-5^{s+1})$. Intermediate sixes have positive-sign core input and the final state is $q_s$ again.

No positive integer repeats this single word forever. For a fixed point $q_s$ the difference from another starting value after $j$ repetitions is multiplied by $(5^{s+1}/(2\cdot6^s))^j$. Since the denominator of $q_s$ is prime to 6, keeping all these iterates 2-adically integral forces the original difference to be zero. The same reasoning applies when the rational fixed point is negative.

Nevertheless **for every modulus $M$** there is an $s\ge9$ for which the positive rational cycle is defined modulo every power of $M$. Choose $s$ divisible by $p-1$ for each prime $p\mid M$ outside $\{2,3,5\}$. Its displayed denominator is then $2-5=-3\bmod p$ and is always coprime to 30. Given any repetition count $j$ and precision $M^b$, arbitrarily large positive integer starts congruent to $q_s$ modulo $6 M^b(2\cdot6^s)^j$ follow $j$ exact repetitions, maintaining the congruence modulo $M^b$ throughout. This explains how positive integer paths can pass arbitrarily long local tests for a contracting periodic pattern which no positive integer can follow forever.

**Status.** The unclassified cases include a nonrepeating path with unbounded prime divisors in its return cofactors and an additional integer cycle with variable returns. Equation (4) bounds the number of possible starts without forcing that number to vanish. The proofs and the exact checker cover the stated partial results. [Reproduce the checks](check_kakutani_small_clocks.py)

A subsequent exact classification finds a single pair of consecutive returns whose reduced cofactor ratio is supported on primes at most 19. It also gives a finite procedure for any fixed allowed prime set and restrictions on arbitrary intervening runs. [Cofactor-ratio proof and certificate](kakutani_cofactor_ratios.md)
