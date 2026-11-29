# How a return to 8 would have to cross each height

Let $T(3q)=2q$, $T(3q+1)=4q+1$, $T(3q+2)=4q+3$, and $x_i=T^i(8)$ for integer $i$. This permutation is the original orbit-of-8 problem. Give a step from a multiple of 3 score $+5$ and every other step score $-3$. A position passes, with indicator $I_i=1$, if all of its next 128 nonempty prefix scores are strictly positive. The reflected balance is the maximum of the past suffix sums of $8-125I_i$, including the empty suffix. It is finite on every positive integer orbit except the fixed point 1 and obeys $H_{i+1}=\max(0,H_i+8-125I_i)$. Call $x_i$ a **reset input** if $H_{i+1}=0$, including consecutive zeros. Equivalently $I_i=1$ and $H_i\le117$. In particular every reset step is a fall. [Lagarias's statement of the problem](https://www.ams.org/bookstore/pspdf/mbk-121-prev.pdf) · [Balance theorem](perm_1932_reflected_balance.md)

**Theorem 1.** If there is a future reset from 8, its first input exceeds $2^{123620076}$. If 8 cycles, then for every real $X$ with
$$
 2^{70}\le X\le 2^{123620076}
$$
there are consecutive reset inputs $u,v$ in the forward lap, after or starting at that first reset, such that
$$
 \tfrac23X\le v<X\le u<\tfrac32X.
$$
The segment from $u$ to $v$ takes fewer than 17,550 raw steps. At most four units of slack in the sliding-minimum inequality, defined below, occur in the entire segment. The lap contains at least **211,316,250 distinct decreasing transitions between reset inputs** before the inputs first fall below $2^{70}$ following the first reset.

### What can happen between two resets

The following statement applies on every positive orbit other than the fixed point 1. Set $S_{i+1}-S_i=8\mathbf1_{3\mid x_i}-3$ and $m_i=\min_{i\le h<i+128}S_h$. An increase in $m$ requires a pass and is at most 5. Thus the integer
$$
 s_i=5I_i-(m_{i+1}-m_i)
$$
is nonnegative. At a pass, $m_i=S_i$. A position contributes slack if a pass raises the minimum by less than 5 or the minimum drops. All these quantities use finite windows. [Sliding-minimum identity](perm_1932_critical_weight.md#proof-of-theorem-1)

**Theorem 2.** Let $u=x_a$ and $v=x_b$ be consecutive reset inputs, $n=b-a$, and $K=\sum_{i=a}^{b-1}s_i$. If $u\ge2^{70}$ and $v\le u$, then
$$
 v\ge \tfrac23u,\qquad H_b+25K+n/150<117 .
$$
In particular $K\le4$, $n<17550$, and the reset at $v$ strictly truncates the balance. Equality $v=2u/3$ occurs exactly when $n=1$. The upper bound of four units is attained on the actual backward orbit of 8.

**Proof.** Write $F,P$ for the falls and passes on $[a,b)$. The step at $a$ contributes $-117$ and leaves balance zero. No step from $a+1$ through $b-1$ truncates. Also $m_a=S_a$ and $m_b=S_b$. Therefore
$$
 8n-125P=H_b-117,\qquad K=5P-8F+3n,
 \qquad 200F=83n+117-H_b-25K. \tag{1}
$$
For $d=\log_2(4/3)-83/200>1/28000$, the branch multipliers give
$$
 \log_2(v/u)=dn+(H_b+25K-117)/200+E, \tag{2}
$$
where $E$ sums the rounding errors $\log_2(1\pm1/(4x_i))$ on rises. Falls have zero rounding error.

Here is why every intermediate input is large enough to control $E$. Write $D_i=S_i-m_i\le381$. On an interval of $j$ distinct inputs with endpoints $z,w$, the past-balance estimate gives
$$
 8j-125P < 25D_{\rm end}+376+200\log_2(w/z)-j/280. \tag{3}
$$
The inputs on $[a,b)$ are distinct. On a periodic orbit a repeated input within that interval would repeat the reset at $a$ before $b$. The raw balance on every nonempty prefix of this interval is at least $-117$, since after the first step reflection is inactive. Applying (3) to each prefix gives $\log_2(x_{a+j}/u)>-(117+25\cdot381+376)/200>-51$. Thus each input exceeds $2^{19}$ or is the starting input $u\ge 2^{70}$. A negative rounding error has magnitude at most $1/((4x_i-1)\ln 2)<10^{-6}$. [Distinct-input estimate (2) and the logarithm bound](perm_1932_reflected_balance.md#proof-of-finiteness)

It follows that $dn+E>n/30000$. Substituting in (2) proves the second inequality whenever $v\le u$. For $n\ge2$ we also have $dn+E> d$, because $d>2\cdot10^{-6}$. Equation (2) then gives $\log_2(v/u)>d-117/200=\log_2(2/3)$. For $n=1$ the one step is a fall, giving equality. This proves Theorem 2. In particular the factor $2/3$ also bounds transitions with $v>u$.

### A finite congruence test for the next decrease

**Corollary.** Among reset inputs $u\ge 2^{80}$, the property “the next reset input exists and is lower than $u$” depends only on $u\bmod 3^{17677}$. For every residue answering yes, the test also gives the number of steps to that decrease. Its input is a known reset input. Establishing that $u$ resets uses the past balance.

**Test.** Read 17,677 branch digits from the residue, treating it as any integer representative. The word is the same for every lift, since a difference divisible by $3^h$ remains divisible by $3^{h-1}$ after one common branch. These digits decide the pass flags at offsets 0 through 17,549. Start the reflected balance at zero just after the step at $u$. Look for the first subsequent reset input in that range. If there is none, Theorem 2 excludes a lower next reset input at any later time. If there is one at offset $n$, count falls $F$ in the first $n$ steps. The answer is yes exactly when
$$
 31867 F>13226 n.
$$
Thus the decreasing transitions between large reset inputs are described by a finite union of arithmetic progressions on that domain. The test evaluates an individual residue directly.

**Why the integer comparison suffices.** Write $\alpha=\log_2(4/3)$. Integer powers give $32927/79335<\alpha<13226/31867$, and the cross products of these fractions differ by one. For $1\le n\le17549$ and integer $F$, $13226n-31867F$ is a nonzero integer. Moving from $13226/31867$ to $\alpha$ preserves the sign of $n\alpha-F$ relative to that comparison and leaves
$$
 |n\alpha-F|>(1-17550/79335)/31867>1/45000 .
$$
Throughout a transition in this range the preceding proof gives $x_i>2^{29}$ when $u\ge2^{80}$. The magnitude of the total rounding error, including both rise signs, is less than $17550/((4\cdot2^{29}-1)\ln2)<1/45000$. Hence $\log_2(v/u)=n\alpha-F+E$ has the claimed sign. [Implementation and exact rational comparisons](../checks/perm_1932_reset_returns.py)

### Using the exact endpoint 8

Let $N=2{,}621{,}440{,}000$ and $M=N+127$. The stored forward and reverse calculations give $H_N=18{,}119{,}717{,}175$ without a reset since time zero, and $x_M$ has bit length 214,218,670. As each step can cost at most 117 or gain at most 8, the balance stays positive through $M$, and $117<H_M\le H_N+8\cdot127$. If $x_b$ is the first future reset input, $b>M$. From $M$ to $b$ the raw balance equals $H_b-H_M\ge-H_M$. The inputs are distinct even in the periodic case, as this interval is inside the gap from the preceding reset input to $b$. Since $D_b=0$, (3) gives
$$
 \log_2 x_b>214218669-(18119717175+8\cdot127+376)/200
 =123620076.165 .
$$
This part also holds if the orbit is infinite. [Verified checkpoint and endpoint bit length](perm_1932_pass_renewal.md#a-reverse-check-through-2621440000-positions)

The last reset before time zero had output $x_{-100}=1428$, hence input $x_{-101}=2142$. On a cycle this very reset repeats in the first forward lap. Starting at the large first reset input and ending at 2142, take the first input $v<X$. Its predecessor among reset inputs has height $u\ge X$, and Theorem 2 gives $2X/3\le v<X\le u<3X/2$. To count decreases, stop just after first crossing below $2^{70}$. Every preceding downward transition loses at most $\log_2(3/2)<117/200$ bits, and the total loss exceeds $123620076-70$ bits. This proves the count and Theorem 1. [The last zero before 8](perm_1932_reflected_balance.md#an-exact-identity-with-finite-lookback)

### The last crossing at any one scale is computable from 8

For every $X$ in Theorem 1, start at the reset input 2142, read the **actual backward orbit**, and stop at the first preceding reset input $u_X\ge X$. This procedure terminates unconditionally. Its next reset input in forward order, $v_X$, is below $X$. On a cycle this exact pair must give the last downward crossing before the lap reaches 2142 again.

To see termination, every integer height on this orbit has a reset input in its past. Indeed a suffix attaining the past maximum $H$ starts at balance zero, since a positive balance there would extend to a larger suffix sum. A zero is the output of a reset step. Repeating gives reset inputs at arbitrarily negative times. If the orbit never returns, those inputs are distinct positive integers, so eventually they exceed any fixed $X$. If it returns, Theorem 1 already supplies a reset input above $X$ on the repeating lap. Individual reset tests terminate by the finite lookback for $H$. The first high input found is followed only by inputs below $X$ from $v_X$ through 2142, proving the last-crossing assertion.

For $X=2^{256}$ the pair occurs at times $-3240,-3236$. Its four branches have digits $0,0,2,1$, so $v_X=(64u_X+9)/81$. These two falls followed by two rises use one unit of slack. Hence on a first return at time $L$ the last crossing by reset inputs before $x_{L-101}=2142$ must occur at times $L-3240,L-3236$. The checker certifies the complete subsequent list of reset inputs up to 2142.

### A sharp example and the remaining question

The inputs at times $-5220$ and $-5172$ are consecutive reset inputs on the backward orbit of 8. Both have 461 bits, and the second is smaller. Their 48-step segment has 20 falls and four passes. Formula (1) gives $K=4$. All four units occur at offset 17. The incoming balances at the two inputs are 8 and 1. The checker certifies the balances from the past-balance upper bound at time $-20000$ and exact iteration until the upper and lower bounds agree. This verifies that four units can occur on an integer segment which actually leads to 8. [Exact checker](../checks/perm_1932_reset_returns.py)

For a fixed $X$ in Theorem 1 the possible crossings form a finite, computable set. For each multiple of 3 in $[X,3X/2)$ one can compute its balance and, if it resets, test the next 17,549 steps for its next reset input below $X$. On the positive orbit from 8, excluding every such crossing at even one scale after its first reset would rule out a return. In fact it would suffice to exclude the specific last crossing $u_X\to\cdots\to v_X$ from that forward lap. The backward construction proves that at each required scale an arithmetically valid crossing leading to 8 already exists. What remains open is whether the positive-time orbit can reach it.
