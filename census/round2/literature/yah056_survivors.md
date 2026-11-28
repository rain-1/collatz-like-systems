# How many positive integers can survive forever in CLS-056?

Write the reduced map as
$$
 A(x)=(3x+1)/4\quad(x\equiv1\pmod4),\qquad
 B(x)=9x/8\quad(8\mid x).
$$
All other inputs halt. Let $S$ be the set of positive integers that can continue forever. It contains the fixed point 1. The census question is whether $S=\{1\}$. The reduced coordinate at a Collatz input $n\equiv1\pmod8$ is $x=(n+7)/8$. [Census reduction](yah_avoid57.md) · [Yolcu, Aaronson and Heule, Conjecture 4.14 and Proposition 4.15](https://emreyolcu.com/research/rewriting-collatz.pdf)

Use natural logarithms and put
$$
 p=\frac{\ln(4/3)}{\ln(3/2)},\qquad
 s=\frac{-p\ln p-(1-p)\ln(1-p)}{(2+p)\ln2}
   =0.320851848794\ldots .
$$
The geometric mean of the two slopes is 1 at expansion frequency $p=0.709511291351\ldots$.

**Theorem.** There is an absolute constant $C$ such that, for every $X\ge2$,
$$
 \#(S\cap[1,X])\le C\,\frac{X^s}{\sqrt{\ln X}}.                    \tag{1}
$$
This counts all indefinitely surviving starting integers together, including all phases of all possible cycles. A prior finite-survival theorem gives an algorithm on every translated interval of length $X$, with count $O_\theta(X^\theta)$ for each $\theta>s$. Here the interval starts at 1 and the set is the infinite-survival set. These hypotheses let us compare the ordered heights before and after an injective time shift. Related work on ordinary Collatz also treats logarithmic improvements in interval compression. [Prior theorem for this map, Theorem 1 and Corollary 2](https://rstation.ai/problems/collatz/papers/62) · [Ordinary Collatz interval compression](https://rstation.ai/problems/collatz/papers/28)

## A word count at fixed binary cost

Give $A,B$ costs 2 and 3. For a word with $a,b$ copies of the respective letters write
$$
 D=2a+3b,\qquad R=(3/4)^a(9/8)^b,\qquad u=\ln R .
$$
Writing $v_+=\max(v,0)$, we claim
$$
 \sum_{w:\,D(w)=D}(1+u(w))_+\ll 2^{sD}/\sqrt D\qquad(D\ge2).     \tag{2}
$$
To prove this, choose $t=(\ln p+3s\ln2)/\ln(9/8)=2.7509377\ldots>0$. Then
$$
 (1-p)^a p^b=2^{-sD}e^{tu}.
$$
It suffices to check the two single letters. The identity for $B$ defines $t$. The $(1-p,p)$-weighted average of the two log identities holds by the definitions of $p,s$, proving the identity for $A$ as well. For the sign, subtract the two log identities to get $t\ln(3/2)=\ln(p/(1-p))+s\ln2>0$, since $p>1/2$.

Set $h=a+b$, so $D/3\le h\le D/2$. The binomial mass $\binom hb p^b(1-p)^{h-b}$ is at most $C_p/\sqrt h$ uniformly in $b$. Indeed the ratio of consecutive masses puts their maximum at $\lfloor(h+1)p\rfloor$, where Stirling's bounds give this estimate for fixed $0<p<1$. Thus the number of words for a single feasible pair $(a,b)$ is at most $C'2^{sD}e^{-tu}/\sqrt D$. At fixed $D$, the values of $u=(a+2b)\ln3-D\ln2$ lie on a lattice of spacing $\ln3$, with at most one pair per lattice point. The sum of $(1+u)_+e^{-tu}$ over that lattice is uniformly bounded in its translate, by summing a geometric series and its first moment on $u>-1$. This proves (2).

## Comparing heights on the same set of integer orbits

Let $c(x)\in\{2,3\}$ be the cost of the legal branch at $x\in S$. Replace each such state by $c(x)$ positions $(x,r)$, $0\le r<c(x)$, all of height $x$. One tick increments $r$, and the last tick sends $(x,c(x)-1)$ to $(F(x),0)$, where $F$ is the reduced map. Call this tick map $T$. The images of $A$ and $B$ are respectively 1 modulo 3 and 0 modulo 9. Each branch is injective, so $T$ maps the expanded set injectively into itself.

Take all expanded positions $P_X$ of height at most $X$ and let $K=\lceil\log_2 X\rceil+2$. Their images under $T^K$ are distinct. Since $P_X$ contains **all** positions of height at most $X$, replacing it by any set of the same size from the expanded survivor set can only increase the sum of log heights. In particular, with $y_z$ the height after $K$ ticks from $z$ of height $x_z$,
$$
 \sum_{z\in P_X}\ln(y_z/x_z)\ge0.                                  \tag{3}
$$
This argument includes short cycles and trajectories with no predecessor.

For $z=(x,r)$ and $T^Kz=(y,r')$, let $w_z$ record the complete branch transitions between heights, including the first transition even if $r>0$. Its binary cost is $D=K+r-r'\in[K-2,K+2]$. Its actual log height change is
$$
 \ln(y/x)=u(w_z)+E_z,\qquad
 E_z=\sum_{v\text{ at an }A\text{ transition in }w_z}\ln(1+1/(3v)).
$$
Each height crossed is at most $M=X(9/8)^K$, since each tick changes the height by a factor at most $9/8$. For a given height $v$, the only tick that completes its branch leaves position $(v,c(v)-1)$. At each of the $K$ offsets, injectivity gives at most one starting position that uses this tick. This counts multiplicities even when a path circles back. Hence
$$
 \sum_{z\in P_X} E_z\le \frac K3\sum_{v\le M}\frac1v
       \le\frac K3(1+\ln M)=O(K^2).
$$
By (3), $\sum_{z\in P_X}u(w_z)\ge-O(K^2)$.

Two integer inputs following the same word of cost $D$ are congruent modulo $2^D$. Their final difference is their initial difference multiplied by $3^{a+2b}/2^D$ and both endpoints are integers. Here $2^D\ge 2^{K-2}\ge X$, so the word identifies at most one height in $[1,X]$. That height has at most three expanded positions. Therefore
$$
 \begin{aligned}
 |P_X| &\le O(K^2)+\sum_{z\in P_X}(1+u(w_z))_+\\
 &\le O(K^2)+3\sum_{D=K-2}^{K+2}\sum_{w:\,D(w)=D}(1+u(w))_+
 \ll K^2+2^{sK}/\sqrt K .
 \end{aligned}
$$
For large $X$ the exponential term absorbs $K^2$. Increasing the constant covers bounded $X$. Each surviving height has a position in $P_X$, which proves (1).

## What this excludes

For an infinite trajectory with distinct heights let $M_N=\max_{0\le j\le N}x_j$. Its first $N+1$ heights are all in $S\cap[1,M_N]$, and $M_N\ge N+1$. Inverting (1) gives an absolute $c>0$ such that
$$
 M_N\ge c\,N^{1/s}(\ln N)^{1/(2s)}\qquad(N\ge2).                    \tag{4}
$$
Here $1/s=3.1167032503\ldots$ and $1/(2s)=1.5583516251\ldots$. In particular, even a path with $x_n=O(n^{1/s})$ cannot escape. Equation (4) concerns the highest point reached by time $N$.

There is also a bound on the frequency of small heights. For any fixed $B>0$,
$$
 \#\{2\le n\le N:x_n\le B n^{1/s}\}
 \le \#(S\cap[1,B N^{1/s}])
 \ll_B N/\sqrt{\ln N}.
$$
The first inequality uses distinctness. Thus the proportion of times satisfying this inequality tends to zero, for every fixed multiplier $B$.

In terms of the branch sequence, let $b_n$ count the $B$'s before time $n$ and let $d_n=b_n-pn$. Summing (1) over dyadic intervals gives $\sum_{x\in S}1/x<\infty$, since $s<1$. Along a distinct-height orbit,
$$
 \ln x_n=\ln x_0+\ln(3/2)d_n+E_n,
 \qquad 0\le E_n\le\tfrac13\sum_{x\in S}1/x .
$$
In particular $d_n\to+\infty$ on escape. More precisely, with $c_*=1/(s\ln(3/2))=7.6867360174\ldots$, (4) implies
$$
 \max_{j\le N}d_j\ge c_*\ln N+\tfrac12c_*\ln\ln N-O_{x_0}(1).
                                                                    \tag{5}
$$
Consequently no infinite integer itinerary has $d_n=c_*\ln n+o(\ln\ln n)$. Inequality (5) excludes a distinct-height orbit with that profile. Injectivity makes any orbit with a repeated height periodic from its start. A periodic word has $d_n$ equal to a linear function of $n$ plus a bounded term, which also precludes the profile.

This exclusion reaches words of the highest possible factor complexity. To see this, first take the binary increments of $\lfloor pn+c_*\ln(1+n/L)\rfloor$, where $L>c_* /(1-p)$. They are 0 or 1. Enumerate all finite nonempty binary words as $v_j$ in order of length, so $|v_j|\le j$. Take $N_j=2^{2^{(j+J)^2}}$ for a fixed sufficiently large integer $J$. In the disjoint windows of length $6j+12$ starting at $N_j$, put $v_j$ first and fill the remaining positions to preserve the original number of ones. This is feasible for every $j$. The log term changes by less than 1 on each window for large enough $J$, and rounding changes either count by at most 1. With $0.70<p<0.72$, each window contains at least $j$ of each letter. The prefix-count error is zero outside the windows and at most $6j+12$ in each window. This is $o(\ln\ln N_j)$. The resulting single word contains every finite binary word and has the excluded profile. Each of its finite prefixes separately occurs for some positive integer. Extending a word imposes one additional residue on its free parameter modulo 4 or 8, since the endpoint numerator multiplier is odd. [Finite-prefix construction](yah056_complexity.md)

The conjecture remains open. Estimate (1) allows isolated survivors and entire sufficiently sparse orbits. In (5) the extra term $(c_*/2)\ln\ln N$ is relevant at the critical logarithmic surplus. A linear surplus from a limiting expansion frequency greater than $p$ exceeds that requirement. For a cycle, (1) constrains its number of distinct heights below each cutoff and gives no contradiction when the heights are sufficiently large.

## Verification

The finite checker verifies the binomial multiplicities through word length 12 and the numerical constants. On a union of positive rational cycles with a common odd denominator, it checks the clock offsets, word multiplicities, correction products, injective ordering and the bound of one crossing per height per offset. Rational cycles give finite examples containing both branches and allow windows to wrap repeatedly. The proof of (1) is the argument above. [Checker](check_yah056_survivors.py)
