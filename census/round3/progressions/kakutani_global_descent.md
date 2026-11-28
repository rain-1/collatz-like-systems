# Can progression sufficiency prove global convergence for the mixed 5n+1 map?

Divide by 2 if possible, else by 3 if possible, else apply $5x+1$. Write $G(x)=\operatorname{core}(5x+1)$ on cores, the positive integers coprime to 6, where $\operatorname{core}$ strips all factors of 2 and 3. One core step has the form $x\mapsto(5x+1)/h$, with $h=2^i3^j$, $i\ge1$, $j\ge0$. The conjecture that every start reaches 1 is the Kakutani $5n+1$ conjecture. The census asks the weaker question of eventual periodicity for every start. Both questions remain open here. Every merging class meets every infinite arithmetic progression. We test induction on the members of one progression by comparing intersecting forward paths. [Census progression theorem](mixed_divisors.md) · [Briscese and Calogero, §3](https://ocnmp.episciences.org/12933/pdf)

**Theorem.**

1. For every $K\ge1$ there is a core $x$ coprime to 5 in $[60^K,60^K+6\cdot20^K)$ such that $G^t(x)\ne G^k(w)$ for **every** positive core $w<x$ and every $0\le t,k\le K$. Both paths may use any legal division factors.
2. On every infinite arithmetic progression $P$ and for every fixed raw-step budget $B$, arbitrarily large $z\in P$ have no smaller member of $P$ whose orbit meets theirs within $B$ raw steps on each side.

Part 1 precludes a universal comparison budget $o(\log x)$ in core steps. Part 2 applies to induction that stays in a progression, even when a comparison can reduce a starting value by a fixed additive amount. For example, 374218751 passes the six-step obstruction on both sides and reaches 1 after 22 core steps (94 raw steps).

## Why the two path lengths matter

Put $n\equiv-1\pmod{6\cdot4^T}$. For $0\le t\le T$ its successive cores are
$$
 x_t=(5/4)^t(n+1)-1.
$$
Indeed the displayed coordinates are all $-1\bmod6$ and $5x_{t-1}+1=4x_t$. Now consider any path of $k$ core steps joining $x_t$, read backwards from $x_t$. Each reverse step is $z\mapsto(hz-1)/5$ with an even 2,3-smooth $h$. Apply its first $j\le\min(k,t)$ steps also to the reference value $-1$. This gives *negative integers* $-m_j$, since $x_t\equiv-1\pmod{5^t}$ and each reverse step consumes one power of 5. These integers are cores since $x_t\equiv-1\pmod6$ and 5 is invertible modulo 6. Starting with $m_0=1$, write $H_j$ for the product of their clocks. Then
$$
 h_j m_{j-1}=5m_j-1\ge4m_j,qquad H_j\ge4^j m_j.                 \tag{1}
$$
If $k\le t$, the resulting positive start is $(H_k/5^k)(x_t+1)-m_k\ge m_k n\ge n$. This holds at every length.

If $k>t$, the first $t$ steps lead to a core of the form
$$
 b_m(n+1)-m,\qquad b_m=H_t/4^t\ge m,\quad m=m_t.
$$
For each possible $m$, $b_m$ is unique. In the negative reference path, the next magnitude going forward from $m_i$ must be the 2,3-free part of $5m_i-1$, determining the clock as well. After first reaching 1 this map stays at 1 with clock 4, so padding does not change $b_m$. For $m=1$ we have $b_1=1$. For $m>1$, $m\ge5$ and
$$
 b_m=m\prod_{i=1}^t\frac{5-1/m_i}{4}\ge (6/5)m.                \tag{2}
$$
Only the final factor with $m_i=m$ is needed for this improvement.

## Blocking arbitrarily many extra reverse steps

We construct compatible residues of $n$ at powers of 5 for which none of the excess reverse paths produces an affine function of $n$ of slope less than 1. Choose $u\in\mathbb Z_5$ uniformly, meaning each residue modulo $5^d$ has mass $5^{-d}$. For a given $m$, the value $b_m(u+1)-m$ is uniform too, since $b_m$ is a 5-adic unit. Any prescribed word of $d$ reverse clocks is integral at 5 on one class modulo $5^d$. This follows by composition, since the clock product is a unit modulo 5 and exact divisibility of the last numerator forces each shorter division to be exact.

The state recording the magnitude of the negative reference modulo 6 starts at $m\bmod6$. It remains meaningful for the excess steps as a rational with denominator a power of 5. For a clock $h$ at state $a$ the new state is $(ha+1)/5\bmod6$ and must be 1 or 5. Sum $5/h^2$ over the clocks for each transition. With row and column order $1,5$ the matrix is
$$
 A=\begin{pmatrix}1/3&5/24\\4/3&5/24\end{pmatrix}.
$$
The multiples of 3 give the second column by two geometric series. For the first column, $h$ is a power of 2 with positive even exponent from state 1 and odd exponent from state 5. Set $v=(1,9/4)$ and $q=77/96$. Then $Av\le qv$ coordinatewise.

Assign an edge $i\to j$ with clock $h$ the weight $(5/h^2)v_j/v_i$. The sum of outgoing weights is at most $q<1$. Consequently a collection of nonempty words, none a prefix of another, has total product weight at most $q$ from any starting state. This follows first for finite depth by induction, then by taking increasing limits.

Consider the words that first make the slope $b_m H/5^d$ less than 1, where $H$ is the excess clock product. These words are prefix-free. The mass $5^{-d}$ of each word's residue is at most $b_m^{-2}v_i$ times its product weight, since that upper bound equals $5^{-d}v_j(b_m H/5^d)^{-2}$. We may add the estimates even if different words code the same residue.

For $m=1$ the only first-step crossing is the clock 4. It costs actual mass $1/5$ and has weight $5/16$. All the remaining first edges require at least one further edge. Their total crossing mass is at most $q(q-5/16)$. For $m>1$ the bound for the whole tree is $qb_m^{-2}v_i$. Using (2), $v_i\le9/4$ and $\sum_{j\ge0}(5+2j)^{-2}\le1/25+1/10$, the sum over all such $m$ is at most $7q/32$. The mass of the union of contracting paths, over **every** anchor and **all** excess lengths, is therefore at most
$$
 1/5+q(q-5/16)+7q/32=8849/11520<4/5.
$$
The units have mass $4/5$. Fix a unit $u$ outside the union. For any given finite word, matching the relevant finitely many digits of $u$ suffices for the exclusion. A positive integer need not match them all.

## Returning to positive integers

Use CRT to take $n\equiv-1\pmod{6\cdot4^K}$ and $n\equiv u\pmod{5^K}$ in the interval in part 1. The moduli are coprime. Suppose $w<n$ reaches $x_t$ in $k\le K$ core steps, and let $H$ be the full reverse product. The case $k\le t$ was excluded in (1). Otherwise $w=a(n+1)-\beta$, with $a=H5^t/(5^k4^t)$ and $-\beta$ the result of this reverse word on $-1$. Our choice of $u$ gives $a\ge1$, and $k>t$ gives $a\ne1$ by its 5-valuation. Hence $a-1\ge1/(5^k4^t)$.

Along the actual positive forward path from $w$, each ratio is at most $6/h$. Therefore $H\le6^k w/x_t<6^k$. If $H_i$ are the successive reverse prefix products, the recurrence $\beta_i=(h_i\beta_{i-1}+1)/5$, $\beta_0=1$, gives
$$
 \beta=\frac{H}{5^k}\left(1+\sum_{i=1}^k 5^{i-1}/H_i\right)\le 3^k,
$$
using $H_i\ge2^i$ and $1+\sum_{i=1}^k 5^{i-1}/2^i\le(5/2)^k$. Since $n\ge60^K$, $(a-1)n\ge3^k$. This contradicts $w<n$ and proves part 1.

## Induction within a progression

Take the preceding sequence $n_K$ with the same $u$ for all $K$. Call a rational affine form $an+b$ attainable if, along an infinite subsequence, its positive integer values merge with $n_K$ within some fixed number of raw steps. The bound may depend on the form. Finite sequences of bounded comparisons can be concatenated by extending two meeting paths along their common trajectory to the later meeting point. Passing to a subsequence fixes the finitely many raw branch words.

We need two facts about attainable forms. Every slope is at least 1, and at any one fixed slope there are only finitely many possible intercepts. To see this, first normalize the two meeting paths to cores. A fixed forward raw word from $n_K$ follows the raw cycle of $-1$ at the reference input for large $K$. Reading any fixed legal reverse word there gives a strictly negative rational, so the exponents of 2 and 3 in that value are finite. The exponents at the corresponding positive integers stabilize because $n_K\to-1$ at 2 and 3. Thus stripping the meeting point and the other start introduces only fixed division factors after restriction to a subsequence. The resulting pair of core paths has fixed clocks, with $t$ steps from $n_K$ and $k$ from the other core.

For the normalized form, slopes below 1 are excluded by (1) and the choice of $u$. For $k\le t$ a form of slope $a$ equals $a(n+1)-m$ with $1\le m\le a$ by (1). For $k>t$, the excess $d=k-t=-v_5(a)$ is fixed by the slope. Writing $H'$ for the excess clock product gives $a=b_mH'/5^d$. Hence $H'\le a5^d$, $m\le b_m\le a5^d$, and there are finitely many excess words and possible intermediate forms. This proves finiteness of the intercepts for cores. Restoring the stripped factor multiplies the form by a positive 2,3-smooth integer. For a fixed raw slope $a$ this factor is at most $a$, because the core slope is at least 1. The two facts follow for raw forms as well.

Now fix a progression $P$. Steps 1–3 of the [mixed-divisor progression theorem](mixed_divisors.md) give a finite list of affine constructions that place an actual ancestor of each $n_K$ in $P$. For fixed $P$ these also have a uniform raw-step bound. In the construction the initial value is a bounded smooth multiplier times the root. Each further smooth scaling changes that multiplier by a fixed factor. Every inverse expansion outputs a core and resets the smooth multiplier. Thus each such output expands and strips to the previous core in bounded time. The final replay has fixed length. Choose one construction used infinitely often, giving an attainable form in $P$.

If part 2 failed, every sufficiently large member of $P$ would admit a smaller member of $P$ by a pair of raw words from a fixed finite list. Applying this repeatedly and taking infinite subsequences yields attainable forms of slopes at least 1 at every stage. Each substitution is a fixed affine map with slope at most 1 because it decreases unbounded inputs. If its slope equals 1 its intercept is strictly negative. Slopes below 1 come from a finite list and hence can occur only finitely often before the attained slope would fall below 1. Thereafter the attained slope stays fixed and the intercept strictly decreases at every step. This contradicts finiteness of intercepts at that slope, proving part 2.

**Status.** This is an obstruction to a bounded comparison proof of global behavior. It supplies neither an unbounded orbit nor a proof that all starts eventually cycle. The witnesses for part 1 vary with $K$; imposing $n=-1$ at arbitrary 2-adic precision would force an ordinary integer to be $-1$. The argument has not had independent review. [Exact arithmetic and a finite orbit example](check_kakutani_global_descent.py)
