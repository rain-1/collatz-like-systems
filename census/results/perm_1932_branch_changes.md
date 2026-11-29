# Changes of branch on the orbit of 8

Let $T(3m)=2m$, $T(3m+1)=4m+1$ and $T(3m+2)=4m+3$. Write $x_n=T^n(8)$ and $d_n=x_n\bmod 3$. Thus $d_n$ specifies which of the three branches is used at time $n$. Put $\lambda=\log_3(4/3)=0.2618595\ldots$.

**Theorem.** Fix a positive integer $q$ with $T^q(8)\ne8$, and a real number $c>\lambda$. In the interval $[n,n+\lfloor cn\rfloor)$ count the indices $i$ for which $i+q$ is also in the interval and $d_i\ne d_{i+q}$. This count tends to infinity as $n\to\infty$. In particular the number of ordinary branch changes ($q=1$) tends to infinity in every such window, and so does the number of edits needed to turn the window into any word of period $q$. The conclusion applies simultaneously to every $1\le q\le65{,}536$ by the finite return check below.

The total number of disagreements with the $q$-step shift in the first $N$ digits, divided by $\log N$, also tends to infinity. Indeed the count in each dyadic window $[2^j,2^{j+1})$ tends to infinity, and there are $\lfloor\log_2 N\rfloor$ complete such windows. For the editing claim, changing one digit can correct at most two of the original disagreements.

**An explicit bound from the very first step.** At every time $n\ge0$, among the next $\lfloor\lambda n\rfloor+3$ branch digits there is a change. To see this, write $c=0,1,-1$ for the respective fixed centers of branches $0,1,2$. A run of $k$ identical branches beginning at $x_n$ gives $3^k\mid x_n-c$, because $3^k(x_{n+k}-c)=2^{ak}(x_n-c)$ with $a=1$ or 2. Every $x_n$ is at least 8 because all smaller positive integers are on disjoint cycles. Thus $3^k\le x_n+1\le 9(4/3)^n$, proving the bound. The initial digits $2,2,0$ show that three digits really are needed at $n=0$.

For a general lag $q$ with $T^q(8)\ne8$, if the digits starting at $n$ and $n+q$ agree for $k$ places, applying the same $k$ affine branches to both starts shows $3^k\mid x_{n+q}-x_n\ne0$. Hence $k\le\log_3|x_{n+q}-x_n|\le2+\lambda(n+q)$. The main theorem strengthens this single unavoidable disagreement to arbitrarily many disagreements in each sufficiently late proportional window.

## The bound for a finite segment

Consider a segment of $h$ steps starting at a positive integer $x$ with $T^q(x)\ne x$. Read the branch digits in aligned packets of $q$, initially taking $q\mid h$. Group identical consecutive packets into runs. For fixed $q,J$ and every $\eta>0$, any segment with at most $J$ runs satisfies

$$
3^h\ \le\ C_{q,J,\eta}(x+1)^{1+\eta}. \tag{1}
$$

The leading exponent one is sharp over all starts. If $q\mid h$ and $x=3^h$, the first $h$ steps all use branch zero. The proof of (1) uses Evertse's finiteness theorem and supplies no numerical starting time for the asymptotic assertions.

On a packet $w$, the affine formula is $(2^{a_w}x+b_w)/3^q$, with $q\le a_w\le2q$. Its fixed point is $\xi_w=b_w/(3^q-2^{a_w})$. Its denominator is coprime to 6. Choose a common positive denominator $\Delta$ for all the $\xi_w$, coprime to 6.

We need to distinguish the centers of two different packets $w,v$. The positive starting integers for $w$ form a residue class modulo $3^q$: at each step the slope numerator is invertible modulo 3 and exactly one lift selects the prescribed next digit. Consequently its outputs fill, above a threshold, the class $3^q y\equiv b_w\bmod 2^{a_w}$. The output classes for $w,v$ are disjoint because $T$ is injective. Each $\xi_w$ belongs to its own output class when its odd denominator is inverted. It follows that $\xi_w\ne\xi_v$ and

$$
v_2\big(\Delta(\xi_w-\xi_v)\big)<\min(a_w,a_v). \tag{2}
$$

If a segment endpoint equals a center belonging to its first or last packet, then it is fixed by $T^q$. For the first endpoint this follows directly from its branch formula. For the last endpoint, the unique affine preimage under its last packet equals the center itself, hence the actual input to that packet was the same center. Injectivity then propagates periodicity back to $x$. Thus the endpoint differences below are nonzero.

Suppose the segment has $r\le J$ runs of packets $w_1,\ldots,w_r$ with respective multiplicities $k_i$. Let $t_i=q\sum_{j\le i}k_j$, $A_i=\sum_{j\le i}a_{w_j}k_j$, $A=A_r$, $y=T^h(x)$, and write $\xi_i=\xi_{w_i}$. On run $i$ the displacement from $\xi_i$ is multiplied by $2^{a_{w_i}k_i}/3^{qk_i}$. Consequently the following quantities are nonzero integers:

$$
U=\Delta(x-\xi_1)/3^{t_1},\qquad V=\Delta(y-\xi_r)/2^{a_{w_r}k_r}.
$$

For $r=1$, integrality of $U$ gives (1) directly. For $r\ge2$ put $b=a_{w_r}k_r$ and $D_i=\Delta(\xi_i-\xi_{i+1})$. Composing the runs and clearing denominators gives

$$
3^{h-t_1}V
 =2^{A-b}U+
 \sum_{i=1}^{r-1}D_i\,3^{t_i-t_1}2^{A-A_i-b}. \tag{3}
$$

On the right the powers of 2 dividing the terms strictly decrease from left to right. Indeed $v_2(D_i)<a_{w_i}\le a_{w_i}k_i$ by (2), and $U$ is integral. In every nonempty subsum of that side the last chosen term has a unique smallest valuation. Thus (3), written as a signed zero sum, has no proper nonempty vanishing subsum.

The common divisor of its terms is bounded in terms of $q$ alone. The first interior term bounds its 3-part by the 3-part of $D_1$, the last bounds its 2-part by the 2-part of $D_{r-1}$, and the part coprime to 6 divides $|D_1|$. All jumps $D_i$ come from a finite list depending only on $q$.

Let $S$ contain 2, 3 and the prime divisors of every nonzero jump in that list. For an integer $z\ne0$ let $|z|_{\bar S}$ be the positive part supported outside $S$. Evertse's Corollary 1 implies that a primitive nondegenerate signed zero sum of fixed length and maximum absolute term $H$ satisfies $\prod |z_i|_{\bar S}\gg H^{1-\delta}$ for every $0<\delta<1$. This follows by absorbing the finitely many exceptions to his inequality (12) into the constant. A bounded common divisor changes only the constant. In (3) the interior terms contribute one to the product, so with $H$ the maximum absolute term of (3) we have

$$
3^{h-t_1}|V|\le H\ll |UV|H^\delta,\qquad
3^h\ll_q (x+1)H^\delta,
$$

where the implied constants also depend on $J,\delta$. Each interior term has size $O_q(4^h)$ since $3^{t_i}2^{A-A_i}\le4^h$. The two endpoints give $H\ll_q4^h(x+1)$, using $T(z)+1\le(4/3)(z+1)$. Hence $(3/4^\delta)^h\ll(x+1)^{1+\delta}$. Letting $\delta$ be sufficiently small for the prescribed $\eta$ proves (1), uniformly in all multiplicities and packets. [Evertse, *On sums of S-units and linear recurrences*, Corollary 1, p. 227](https://www.numdam.org/item/CM_1984__53_2_225_0.pdf)

## Application to the actual forward orbit

Suppose a window of $\lfloor cn\rfloor$ digits has at most $M$ disagreements with its $q$-step shift. Discard its final incomplete packet of fewer than $q$ digits. Every change between adjacent complete packets gives a disagreement at a different index, so the remaining $h=cn+O_q(1)$ digits have at most $M+1$ runs. By injectivity $T^q(x_n)\ne x_n$, and $x_n+1\le9(4/3)^n$. Inequality (1) now gives $cn\le(1+\eta)\lambda n+O_{q,M,\eta}(1)$. Choose $\eta$ with $(1+\eta)\lambda<c$. This bounds $n$ for every fixed $M$, proving the theorem in both the periodic and escaping cases.

The [arithmetic checker](../checks/perm_1932_branch_changes.py) tests the packet congruences and the signed identity with exact arithmetic. The [smooth-rise checker](../checks/perm_1932_smooth_rises.py) verifies more than 65,536 steps without a return to 8. The asymptotic argument is the proof above.
