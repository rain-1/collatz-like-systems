# How many core heights can one Kakutani orbit visit?

Let $G(x)$ strip all factors of 2 and 3 from $5x+1$, for positive $x$ coprime to 6. Let $x_i=G^i(x_0)$, $h_i=(5x_i+1)/x_{i+1}$, and $H_{i,k}=\prod_{j=0}^{k-1}h_{i+j}$. A raw orbit reaches such a core by its initial divisions. Define $V(X)$ as the number of **distinct** $x_i\le X$, counting each value once even on a cycle.

**Theorem 1.** For all positive orbits, $s>1$ fixed and $X\ge3$,
$$
 V(X)\ll_s (\log X)^2 + X^{\theta(s)}/\sqrt{\log X},\qquad
 \theta(s)=1+\log_5\rho(A_s),
$$
where $\rho$ denotes the spectral radius and
$$
 A_s=5^{s-1}
 \begin{pmatrix}
 (4^s-1)^{-1} & ((2^s-1)(3^s-1))^{-1}\\
 2^s/(4^s-1) & ((2^s-1)(3^s-1))^{-1}
 \end{pmatrix}.
$$
In particular $\rho(A_2)=(13+\sqrt{649})/48$, so $\theta(2)<0.863$. The implied constant is independent of the starting value, the length of a transient and the period of a cycle.

**Proof.** Put $k=\lceil\log_5X\rceil$. Let $I$ contain the first occurrence of each core height at most $X$. For every $j$, shifting these indices forward by $j$ produces at most $j$ repetitions beyond the number of distinct images. This is immediate on a nonrepeating orbit. Otherwise the shift permutes cycle states, while transient states that stay transient have distinct images. Only the last $j$ transient states can cross into the cycle.

For $F(z)=\min(\log(z/X),0)$, the sum of $F$ over the distinct images is at least its sum over $I$, since $I$ includes every negative term. Each repetition contributes at least $-\log X$. Since $x_i\le X$ for $i\in I$, this gives
$$
 \sum_{i\in I}\log(x_{i+k}/x_i)\ge -k\log X.
$$
Write $u_i=k\log5-\log H_{i,k}$. The difference between the $i$-th summand and $u_i$ is $\sum_{j<k}\log(1+1/(5x_{i+j}))$. For each $j<k$, the distinct $x_{i+j}$ are at most $3^kX$, and at most $j$ extra occurrences cost at most 1 each in the reciprocal sum. Summing the harmonic bound over $j$ shows the total difference is $O(k^2)$. Hence
$$
 V(X)\le O(k^2)+\sum_{i\in I}(1+u_i)_+.
$$

For a given word of $k$ clocks with product $H$, one has $Hx_{i+k}=5^k x_i+b$ for an integer $b$ determined by the word. Thus $x_i$ belongs to one residue class modulo $H$. Only $H<e5^k\le5eX$ contributes to the positive part. The number of starting heights for this word is at most $1+X/H\le(1+5e)X/H$.

To count words, follow the states $-x\bmod6$, labelled $1,5$, **backwards**. A candidate clock $h=2^t3^v$, with $t\ge1$ and $v\ge0$, sends $a$ to $(ha+1)/5\bmod6$; retain it when the result is a unit. For $v\ge1$ the destination is 5. For $v=0$ the destination is 1 for even $t$ from 1 or odd $t$ from 5; the other parities yield a nonunit. Summing the weights $5^{s-1}h^{-s}$ over each transition gives exactly $A_s$. Every genuine word occurs in this count.

Fix the initial state in this backwards reading, the value of $v$ and the parity of $t$ at each step. In this enlarged collection of words, increasing any $t$ by 2 preserves both states. Write $t=t_0+2q$, $t_0\in\{1,2\}$. Under normalized product weights on the fixed choices the $q$'s are independent geometric variables with ratio $r=4^{-s}$. Their sum has largest point mass $O_s(k^{-1/2})$. Indeed the squared modulus of the characteristic function of one variable is
$$
 (1+2r(1-\cos t)/(1-r)^2)^{-1}\le e^{-c_s t^2}\quad(-\pi\le t\le\pi)
$$
for some $c_s>0$, so Fourier inversion gives the claim. Only this enlarged collection uses independence.

Set $f(u)=(1+u)_+e^{-(s-1)u}$. For every translate of the lattice $(\log4)\mathbb Z$, the sum of $f$ over the translate is uniformly bounded: it vanishes below $-1$ and has exponential decay above 0. The variable $u=k\log5-\log H$ ranges over such a translate as the sum of the $q$'s varies. Its conditional expectation of $f$ is therefore $O_s(k^{-1/2})$. Using
$$
 H^{-1}(1+u)_+=5^{(s-1)k}H^{-s} f(u)
$$
and summing yields a bound $O_s(\boldsymbol1^\mathsf{T} A_s^k\boldsymbol1/\sqrt{k})$ for the weighted word sum. Comparing $\boldsymbol1$ with a positive Perron eigenvector bounds the numerator by $O_s(\rho(A_s)^k)$. The choice of $k$ proves the theorem.

## Restrictions on a hypothetical escape

**Corollary 2.** The sum of reciprocals of the distinct core heights on any one orbit is bounded by a universal constant. On an infinite orbit without repetitions put $D_n=n\log 5-\log H_{0,n}$. Then $\log x_n-D_n$ has a finite limit and $D_n\to+\infty$. With $\theta=\theta(2)$,
$$
 \max_{j\le n}D_j\ \ge\ \theta^{-1}\big(\log n+\tfrac12\log\log n\big)-O_{x_0}(1).
$$

Indeed the reciprocal sum converges uniformly by summing Theorem 1 on dyadic intervals. The telescoping logarithmic identity gives the limit $\log x_0+\sum_i\log(1+1/(5x_i))$. Distinct positive integers eventually leave every bounded interval. Finally $n+1\le V(\max_{j\le n}x_j)$ gives the displayed bound.

**Theorem 3.** On any such infinite orbit, the number $p(\ell)$ of distinct consecutive words of $\ell$ clocks, possibly infinite, satisfies
$$
 p(\ell)\ \ge\ \frac{\log\sqrt{12}}{\log(5/\sqrt{12})}\ell-O_{x_0}(1).
$$
The coefficient is about 3.38557. The conclusion holds on each tail as well. In particular a Sturmian itinerary, for which $p(\ell)=\ell+1$, cannot occur on an escaping orbit. If $\log x_n=o(n)$, then $p(\ell)/\ell\to\infty$. If $g=\lim_{n\to\infty}n^{-1}\log x_n>0$ exists, then $\liminf_{\ell\to\infty}p(\ell)/\ell\ge(\log5-g)/g$.

**Proof.** Every clock 2 forces the next clock to be divisible by 6. Pair these two clocks within a word, leaving at most its final 2 unpaired. All other unpaired clocks have size at least 4. Thus every word of length $\ell$ has product at least $(2/\sqrt{12})(\sqrt{12})^\ell$. Corollary 2 and the telescoping identity give $x_j\le C_{x_0}(5/\sqrt{12})^j$. If $p(\ell)$ is finite, two equal words begin among positions $0,\ldots,p(\ell)$. Their common product divides the nonzero difference of their starting heights by the word congruence above. Comparison with the height upper bound proves the first assertion. In the subexponential case the maximum of $\log x_j$ for $j\le C\ell$ is $o(\ell)$, which excludes every subsequence with $p(\ell)\le C\ell$. If $g>0$ exists, $\log H_{0,i}=i(\log5-g)+o(i)$; hence uniformly for $i\le C\ell$, $\log H_{i,\ell}=\ell(\log5-g)+o(\ell)$. Applying the same repeated-word argument along any subsequence with bounded $p(\ell)/\ell$ proves the last claim.

## Repeated words at a fixed shift

For $q,N\ge1$, let $M_q(N)$ count $0\le i<N$ where $h_i\ne h_{i+q}$, and let $\gamma=\log(5/\sqrt{12})/\log\sqrt{12}$. On a nonrepeating orbit there is a constant $C$ depending only on the initial core such that
$$
 N+q\le(q+C)(1+\gamma)^{M_q(N)+1}.
$$
Indeed, a block of $\ell$ agreeing clocks at positions $i,i+q$ gives $(2/\sqrt{12})(\sqrt{12})^\ell\le |x_{i+q}-x_i|\le C_1(5/\sqrt{12})^{i+q}$, as above. Thus $\ell\le\gamma(i+q)+C_2$. Pass to the next block at $i'=i+\ell+1$, counting one extra step after the final block. Choosing $C\ge(C_2+1)/\gamma$ gives $i'+q+C\le(1+\gamma)(i+q+C)$. Iterating over the $M_q(N)+1$ blocks proves the inequality.

This excludes every clock itinerary obtained by coding an irrational circle rotation of unbounded partial quotients with a finite interval partition. For two consecutive convergents of the rotation angle $\alpha$, let $q_n,q_{n+1}$ be their denominators and $\delta_n=\|q_n\alpha\|$ the distance to the nearest integer. The first $q_{n+1}$ rotation points have mutual circular distance at least $\delta_n$. To see this, write any integer vector $(t,p)$, $0<t<q_{n+1}$, in the unimodular basis of the two convergents' denominator–numerator vectors. Its first coefficient is nonzero. Its second is either zero or of opposite sign to the first. Since the convergent errors alternate in sign, $|t\alpha-p|\ge\delta_n$ for all sufficiently large $n$.

Translation by the signed displacement $q_n\alpha\bmod1$ can change the label only on one closed arc of length $\delta_n$ at each cut of the partition. Each such arc contains at most two of these points. With $b$ cuts this gives $M_{q_n}(q_{n+1})\le 2b$. The shift inequality then bounds $q_{n+1}/q_n$, contradicting unbounded partial quotients.

High-complexity sparse orbits still satisfy the necessary conditions. Whether any positive orbit escapes is open. The proof adapts the census's occupation method for partial maps and the reverse congruence count for this map. [Exact checks](check_kakutani_orbits.py) · [Earlier reverse-clock matrix](kakutani_global_descent.md) · [Consequences for induction on progressions](kakutani_delayed_merges.md)
