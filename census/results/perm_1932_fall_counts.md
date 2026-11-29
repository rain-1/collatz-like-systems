# The 40% fall-count question for the orbit of 8

Let $T(3m)=2m$, $T(3m+1)=4m+1$, $T(3m+2)=4m+3$. Put $x_i=T^i(8)$ and let $F_x(n)$ count inputs divisible by 3 in $x,T(x),\ldots,T^{n-1}(x)$. Write $F(n)=F_8(n)$. The target is $F(n)\le 2n/5$ for infinitely many $n$. This would exclude a return to 8 by the [cycle-frequency classification](perm_1932_s8.md#deciding-rational-thresholds-for-leading-digit-frequencies). The target remains open.

## What failing the target would force

Define the set of positive integers

$$
\mathcal H=\{x: F_x(j)>3j/8\ \text{for every }j\ge1\}.
$$

**Theorem 1.** If $F(n)>2n/5$ for all sufficiently large $n$, then for every sufficiently large $N$, at least $N/25$ of the first $N$ positions of the orbit of 8 belong to $\mathcal H$, counting visits with multiplicity. Yet $\mathcal H$ has natural density zero. More precisely, with $\gamma(t)=\log_3(t^{-t}(2/(1-t))^{1-t})$,

$$
|\mathcal H\cap[1,X]|\ll X^{\gamma(3/8)}(\log X)^{-3/2},
\qquad \gamma(3/8)=0.9965119\ldots .
$$

There is also a test using only 128 steps. Let $\mathcal H_{128}$ require the same inequalities for $1\le j\le128$. It occupies $0.87162\ldots\%$ of all residue classes modulo $3^{128}$. To prove the target it would suffice to find arbitrarily large $N$ for which fewer than $N/25$ of the first $N$ positions belong to $\mathcal H_{128}$. In the first 10,000 positions there are 144 such visits. The arithmetic density and this finite observation do not bound the frequency on later prefixes.

**Proof of the forced visits.** Set $W_i=8F(i)-3i$. Under the hypothesis $W_i>i/5$ eventually. The integer $m_i=\min_{j\ge i}W_j$ exists, $m_0\le0$, and $m_N>N/5$ for large $N$. An increment $m_{i+1}-m_i>0$ occurs exactly when $W_j>W_i$ for all $j>i$, which says $x_i\in\mathcal H$. Each increment is at most 5, since $W_{i+1}-W_i$ is 5 or $-3$. Telescoping gives the asserted count. The density estimate is proved below.

For the finite test, every length-$k$ branch word occurs in exactly one residue class of starting integers modulo $3^k$. Indeed lifting a start by $3^k$ preserves its first $k$ branches and changes its $k$th image by a power of 2, invertible modulo 3. To count the surviving words start at score zero, add 5 for digit zero or subtract 3 for either other digit, and keep only strictly positive scores after each step. At depth 128 the count is $102765705687446058833582230899723628003317514858213539149279$. Dividing by $3^{128}$ gives the stated percentage.

**A looser test for escape alone.** A cycle through 8 would visit $\mathcal H_{128}$ on **more than 6.38%** of its steps. Indeed its period $L$ would exceed 65,536 by the [previous return check](../checks/perm_1932_smooth_rises.py). Its mean fall frequency $f$ satisfies $|f-\log_2(4/3)|\le(1+\log L)/(3L\log2)$ by the cycle multiplier identity. This is less than $10^{-4}$ for $L\ge2^{16}$, using $1/\log2<2$ and monotonicity. Also $\log_2(4/3)>83/200$ by integer powers. Thus $f>0.4149$. The future minimum increases by exactly $(8f-3)L$ per lap, so the fraction of visits to $\mathcal H$ is at least $(8f-3)/5>0.0638$. Infinitely many prefixes with $\mathcal H_{128}$ frequency at most $6.38\%$ would therefore rule out a cycle. The stronger $4\%$ test addresses the original 40% target.

There is a concrete limitation on a proof by checking an initial residue word. On the known 12-cycle through 44, exactly three starts, $105,111,99$, belong to $\mathcal H$. One lap from each position suffices because the full-lap score $8F-3L$ is 4, so later laps cannot lower the minimum. Thus a set occupying less than 1% of residue classes in the 128-step test is visited on exactly 25% of this cycle. After any prescribed finite branch prefix of 8 one can append arbitrarily many copies of the 44-cycle word and realize the extended word from other positive integer starts. This gives arbitrarily long segments with the same 25% test frequency up to an endpoint error. A bound for the particular integer 8 needs more than its membership in an initial residue class.

## A finite-window inequality and its exact arithmetic mean

For $1/3<t<1$ and $k\ge1$ define

$$
A_{t,k}(x)=\max\left(0,\min_{1\le j\le k}(F_x(j)-tj)\right).
$$

For any finite path with $N\ge k$ steps, starting at any positive $x$, one has

$$
 F_x(N)-tN
 \ \le\ \sum_{i=0}^{N-k}A_{t,k}(T^i x)+(k-1)(1-t). \tag{1}
$$

Indeed set $V_i=F_x(i)-ti$ and take $m_i=\min_{i\le j\le N}V_j$. Then $m_N-m_0\ge V_N$. Each increment is bounded by the corresponding $A_{t,k}$ while a complete window remains and by $1-t$ afterwards.

The arithmetic mean of $A_{t,k}$ over a complete system of residues modulo $3^k$ is exactly

$$
\frac1k\mathbb E[(B_k-tk)_+],\qquad B_k\sim\mathrm{Binomial}(k,1/3). \tag{2}
$$

To prove this, repeat any branch word of length $k$ periodically. Write $u$ for its number of zeroes minus $tk$. If $u\le0$ every cyclic shift has $A_{t,k}=0$. If $u>0$, the minimum over the infinite future exists at each position. The increment of this minimum is exactly $A_{t,k}$, since each subsequent full lap adds $u$. The sum over the $k$ rotations is therefore $u$. Averaging over *all words* is invariant under rotation, which proves (2), including words of smaller primitive period.

For $t=3/8$, the integer weight $8A_{t,k}$ also admits an exact decomposition along the orbit. Exactly five block types can push its cumulative sum over the budget of one unit per five raw steps, and these are precisely the blocks on which the integer height decreases on the orbit of 8. [Cluster accounting and the remaining over-budget patterns](perm_1932_weighted_clusters.md)

For $k=\lfloor\log_3 X\rfloor$ and $t$ in a compact subinterval of $(1/3,1)$, (2) implies

$$
\sum_{1\le x\le X} A_{t,k}(x)
\ \ll\ \frac{X^{\gamma(t)}}{(\log X)^{3/2}}. \tag{3}
$$

Each word occurs at most three times in this range. The number of words with $f$ zeroes is $b_f=\binom{k}{f}2^{k-f}$. For $f\ge\lceil tk\rceil$, the ratios $b_{f+1}/b_f=(k-f)/(2(f+1))$ are at most a constant strictly below 1. Thus $\sum_{f>tk}(f-tk)b_f\ll b_{\lceil tk\rceil}$. Stirling's bounds give $b_{\lceil tk\rceil}\ll 3^{k\gamma(t)}/\sqrt{k}$. The factor $1/k$ in (2) supplies the other logarithm. For $x\in\mathcal H$, $A_{3/8,k}(x)\ge1/8$, proving the estimate in Theorem 1.

## How many distinct steps can stay below a given height?

**Theorem 2.** Put $\alpha=\log_2(4/3)$ and $\gamma_*=\gamma(\alpha)=0.98679466\ldots$. If $x_0,\ldots,x_{N-1}$ are distinct and all $x_0,\ldots,x_N$ are at most $X$, then for $X\ge3$

$$
N\ll (\log X)^2+\frac{X^{\gamma_*}}{\sqrt{\log X}}. \tag{4}
$$

The same bound holds for the **total number of positive integers on all cycles with maximum at most $X$**, with each integer counted once. In particular, before a first return of 8, the largest height reached by time $N$ is $\gg N^{1/\gamma_*}(\log N)^{1/(2\gamma_*)}$ for large $N$. Here $1/\gamma_*=1.0133820\ldots$. The bound also applies to a complete first lap if 8 returns.

**Proof.** The exact multipliers give

$$
\log_2(x_N/x_0)=\alpha N-F_{x_0}(N)+E,\qquad
|E|\le\frac1{\log 2}\sum_{i<N}\frac1{4x_i-1}\ll\log(2X).
$$

The last inequality uses distinctness. Thus $F_{x_0}(N)\ge\alpha N-O(\log X)$. For large $X$ take $k=\lfloor\log_3 X\rfloor$ and $t=\alpha-1/\log X$, where unmarked logarithms are natural. If $N<k$, (4) already holds. Otherwise (1), distinctness and (3) give

$$
N/\log X\ll \log X+X^{\gamma(t)}(\log X)^{-3/2}.
$$

Here $t$ stays in a compact subinterval of $(1/3,1)$ for sufficiently large $X$. Boundedness of $\gamma'$ there gives $X^{\gamma(t)}\ll X^{\gamma_*}$. This proves (4). Its stated inverse follows from $X\ge N$ and eventual domination of $(\log X)^2$ by the other term.

For the union of cycles, summing the exact logarithmic identity over all cycles cancels the endpoint logarithms and uses each integer at most once in the rounding error. On a cycle with mean fall frequency above $t$, the infinite-future minimum used in (2) has total increment $F(L)-tL$ per lap of length $L$. Each increment is at most $A_{t,k}$ for every $k$. On any other cycle $F(L)-tL\le0$. Therefore the entire union satisfies the same sum bound without an end-of-window error per cycle. Applying (3) once to the union proves the claim.

**A deficit in the fall count itself.** For the seed 8, up to and including a first return, (4) implies

$$
\max_{1\le j\le N}\bigl(\alpha j-F(j)\bigr)
\ \ge\ \left(\frac1{\gamma_*}-\frac1{12}\right)\log_2 N
 +\frac1{2\gamma_*}\log_2\log N-O(1).
$$

Indeed take the first $j$ at the maximum height through $N$ (for large $N$ it exceeds 8). Only inputs congruent to 2 modulo 3 give a positive rounding term in the logarithmic identity. In natural logarithms this contribution is at most $\sum(4x_i)^{-1}$ over those inputs. They are distinct, so it is at most $\frac14\sum_{r=0}^{N-1}(2+3r)^{-1}\le\frac1{12}\log N+O(1)$. Subtract this from the logarithm of the record-height lower bound. In particular the coefficient of $\log_2 N$ exceeds 0.93.

**Remaining gap.** At a 40%-good prefix $j$ the required deficit is at least $(\alpha-2/5)j$, which grows linearly in $j$. For an escaping orbit the logarithmic identity has $E=O(\log(2N))$, since the first $N$ heights are distinct. Thus infinitely many such prefixes would force $\limsup_{N\to\infty}\log_2(x_N)/N\ge\alpha-2/5=0.01503749\ldots$. Conversely, exceeding that growth rate along a subsequence by any fixed positive margin suffices on an escaping orbit. The logarithmic deficit bound and the arithmetic density of $\mathcal H$ do not establish the required frequency for 8. [Exact finite checks](../checks/perm_1932_fall_counts.py)
