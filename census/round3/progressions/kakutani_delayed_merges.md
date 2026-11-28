# How long can descent by a smaller merging orbit be delayed?

Use the positive Kakutani map $T$, which halves if possible, divides by 3 if possible next, and otherwise applies $5x+1$. Its core map $G$ strips every factor of 2 and 3 from $5x+1$ when $x$ is coprime to 6. Fix any infinite positive arithmetic progression $P$.

**Theorem.** There are infinitely many $m\in P$ for which no smaller $w\in P$ ever visits any vertex of the initial raw orbit of $m$ through its $B$-th core transition, inclusive. This time includes the initial stripping of $m$. The following two choices are possible.

1. For any prescribed core $a$ coprime to 5, the witnesses $m$ can all be chosen to visit $a$, with $B\ge\log_5\log m-O_{P,a}(1)$. For every fixed $B$ there are already infinitely many such $m$. In particular this holds among starts known to reach 1.
2. Without prescribing the eventual orbit, $B\ge(\log_5m)/10-O_P(1)$ for infinitely many $m$.

One may also take the minimum among **all positive cores** and compare against all smaller positive cores. In that version every sufficiently large witness is $5\bmod6$. Taking $P$ to be all positive integers gives the unrestricted raw-competitor version. The comparison time on $w$'s side has **no upper bound**. [Prior result with bounded time on both sides](kakutani_global_descent.md)

## A barrier in an inverse tree

For $L,u\ge1$ put $x=6\cdot4^L u-1,\ y=6\cdot5^L u-1$. Then
$$
 G^i(x)=6\cdot4^{L-i}5^i u-1\quad(0\le i\le L).
$$
All steps have division factor 4. Suppose $G^k(w)=y$ for a positive core $w$, with $k\le L$. Read its clocks $h_i$ backwards from $y$, and apply the same inverse steps $v\mapsto(h_iv-1)/5$ to $-1$. Since $y\equiv-1\bmod5^L$, the two values continue to agree modulo $5^{L-i}$ after $i$ steps. All the negative values are therefore integers, say $-a_i$ with $a_0=1$. The identity $h_i a_{i-1}=5a_i-1\ge4a_i$ gives $H=\prod h_i\ge4^k a_k$. Subtracting the two affine paths now shows
$$
 w=(H/5^k)(y+1)-a_k\ge (5/4)^{L-k}(x+1)-1.                     \tag{1}
$$
In particular every short path to $y$ needs a large starting core.

When $5\nmid x$, the uniform affine construction in Lemma 2 of the progression paper gives a raw ancestor $z\in P$ of $x$ with $z\le C_P x$, for one constant $C_P$ independent of $x$. Take an integer $d$ with $(5/4)^d>C_P$ and put $B=L-d\ge1$. Let $m$ be the least raw ancestor of $y$ in $P$. It exists and $\operatorname{core}(m)\le m\le z\le C_P x$. By (1) the first visit to $y$ from $\operatorname{core}(m)$ is later than $B$ core transitions. Every vertex through that time has $y$ ahead of it. A smaller member of $P$ joining there would be another ancestor of $y$, contradicting minimality. For the version on cores, minimize over core ancestors and use $z=x,\ C_P=1$. Then $G(m)\ge m$, excluding $m=6v+1>1$ since $G(m)\le5v+1<m$. [Progression paper](paper/mixed_divisor_ancestors.pdf)

## Prescribing the eventual target

First consider the known path $11\to7\to1$ in core steps. Choose arbitrarily large $j$ such that $11\cdot2^j\equiv-4\bmod 5^{L+2}$. These $j$'s form one class modulo $4\cdot5^{L+1}$ since 2 has order 4 modulo 5 and $5$ divides $2^4-1$ exactly once. In particular $4\mid j$. Put $y=(11\cdot2^j-1)/5$. Then $y+1$ is divisible by $6\cdot5^{L+1}$, giving the required form of $y$ with $5\mid u$ and hence $5\nmid x$. Also $G(y)=11$. The different large $y$'s have disjoint sets of ancestors since none can occur on another's subsequent core path $11,7,1,1,\ldots$. Their minima $m$ are distinct and reach 1. Choosing a $j$ in $[5^{L+2},5^{L+2}+4\cdot5^{L+1})$ for each $L$ gives distinct markers and $m\le C_P y\le \exp(O_P(5^B))$. This proves the stated log-log delay.

To prescribe any eligible core $a$, first choose arbitrarily large $s$ with $3\cdot2^s a\equiv11\bmod25$. Then $a'=(3\cdot2^s a-1)/5$ is a core, $1\bmod3$, $2\bmod5$, with $G(a')=a$. If $a$ is cyclic choose $a'$ larger than every point on that cycle. Next choose arbitrarily large $r$ with $2^r a'\equiv6\bmod25$. This forces $r$ odd, so $v=(2^r a'-1)/5$ is a core, $2\bmod3$, $1\bmod5$, with $G(v)=a'$. Both congruences have solutions because 2 generates the units modulo 25. The core $v$ cannot lie on a cycle, since such a cycle would also contain $a'$ and $a$. Replace 11 by $v$ in the construction. Distinct direct predecessors of this noncyclic $v$ have disjoint ancestor trees. The same estimates hold with constants depending on $a$.

## Logarithmic delay

Set $L=\lfloor(\log_5X)/10\rfloor$. There are $\gg X/5^L\gg X^{0.9}$ integers $y=6\cdot5^L u-1$ in $[X/2,X]$ such that $5\nmid x=6\cdot4^L u-1$: only one residue class of $u\bmod5$ is excluded. Every $y$ is a core. The uniform orbit occupation theorem gives $O(X^{0.863})$ possible distinct cores below $X$ on the orbit of any one raw start. Hence all the starts below $X^{0.02}$ together visit $O(X^{0.883})$ such cores, at any future time. For all sufficiently large $X$, some marker $y$ is missed. [Orbit occupation theorem](kakutani_occupation.md)

Its chosen least ancestor therefore satisfies $X^{0.02}\le m\le C_P X$. The lower bound gives infinitely many $m$ and the upper bound gives $B=L-d\ge(\log_5m)/10-O_P(1)$. This proof does not specify the final orbit of those witnesses. Each delay concerns a finite initial segment of a different possible start. It leaves global convergence open.
