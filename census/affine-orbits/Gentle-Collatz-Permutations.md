# A Collatz permutation with arbitrarily small percentage steps

**Research note · 23 December 2026**  
Includes the specification and verification of the accompanying Python example.

## What is the smallest possible step?

A finite Collatz rule selects a rational affine formula using the input's residue modulo a fixed integer. We will use the special case

$$P(n)=r_{n\bmod M}\,n,\qquad n=1,2,\ldots,$$

with all multipliers positive rational. We require a bijection of the positive integers. A point is periodic if some positive iterate returns to it. Write $F_P$ for the set of periodic points.

**Theorem 1.** For every positive integer $k$ one can construct a fixed permutation of this form with

$$k|P(n)-n|<\min(n,P(n))$$

for every positive integer $n$, for which $F_P$ is many-one complete for the halting problem. The displayed bound applies to the inverse as well.

**Theorem 2.** For every permutation of the displayed purely multiplicative form, $F_P$ has a natural density $d$. This real is Turing equivalent to $F_P$. Its first $m$ binary digits admit a description of length $O(\log(m+2))$, with the constant allowed to depend on the rule. In particular the density of the universal example computes the halting problem but cannot be a Chaitin halting probability of a universal prefix-free machine.

The general undecidability phenomenon was already known. Eero Lehtonen's [An Undecidable Permutation of the Natural Numbers](https://doi.org/10.1007/978-3-642-04420-5_12) gives an example with five affine transformations. Here the number of rules is allowed to grow. The restrictions of interest are zero additive constants, a uniform two-sided percentage bound, and the density conclusion. These are independent derivations for this discussion. Historical originality has not been established.

## 1. The register machine and its forest

Use a fixed deterministic universal register machine with eight registers, instructions to increment or conditionally decrement, and a halt label. The precise table used in the code is [Figure 2 here](https://doi.org/10.3390/molecules23061307), a version of Korec's machine. [Abel and Hendrickson, Figure 5 and page 7](https://doi.org/10.4230/LIPIcs.FUN.2024.1) give background on strong universality. With $R_1=g(i)$, $R_2=b$ and other registers zero, the machine halts just when program $i$ halts on input $b$, for a computable encoding $g$.

At instruction $q$, represent the register data and a clock by

$$x=23^t\,2^{R_0}3^{R_1}5^{R_2}7^{R_3}11^{R_4}13^{R_5}17^{R_6}19^{R_7}.$$

A further inert cofactor coprime to all nine primes is harmless. Regard $(q,x)$ as a vertex. Draw a directed edge to the next configuration. An increment of the register for prime $p$ multiplies $x$ by $23p$. A successful decrement multiplies it by $23/p$ and requires $p\mid x$. A zero branch multiplies it by $23$ and requires $p\nmid x$. Halt has no successor.

Each vertex has at most one outgoing edge. Every edge raises the 23-adic valuation by one. The underlying undirected graph is a forest, since a vertex of least clock on an undirected cycle would have two outgoing edges. For any one instruction branch, the candidate predecessor can be recovered uniquely by dividing by the branch multiplier, checking integrality, and checking the original guard.

**The component of a vertex is finite exactly when its computation halts.** If the computation runs forever, the increasing clock produces infinitely many distinct vertices. If it halts, all vertices connected to it eventually reach the same halted vertex. That vertex has finite clock, and each vertex has only finitely many immediate predecessors. The tree below the halted vertex is therefore finite. This argument also handles machine states reached from several different predecessors.

## 2. How to make a one-way computation reversible

At each vertex keep one port for the outgoing edge and one port for each possible incoming instruction branch targeting that state. Leave a port present even when its edge is absent. Choose a cyclic order on these ports. The whole table has 23 outgoing port types and 35 incoming port types.

Let $S$ exchange the two ports of every actual edge, fixing unused ports. Let $R$ rotate the ports of each vertex one position. Then

$$Q=R\circ S$$

is a permutation. A step crosses an edge if possible, then turns to the next port.

On a finite tree this gives one cycle through all its ports. To see it, start with no edges, when each vertex is a cycle. Adding a tree edge swaps the successors of two ports in different cycles, joining them into one.

On an infinite connected tree no port is periodic. If a finite orbit existed, keep the finitely many edges it crosses and their visited vertices, taking just the starting vertex when there are no crossings. This finite subtree has the same orbit because no step of that orbit uses a removed edge. By the finite result the orbit visits every port in the subtree. At least one of these ports faces an edge leaving the subtree, a contradiction.

Thus every port is periodic exactly when its original computation halts. No reversible universal register machine is needed.

## 3. Encoding the turn and slowing every step

Let $D=2\cdot3\cdot5\cdots19\cdot23$ denote the product of the nine data primes. Give each port type a different positive label $h$ coprime to $D$, and encode a port with data $x$ as $hx$. Choose the 58 port labels very close to a common large scale $B$. Unused-port rotations automatically have small relative displacement.

Each genuine directed crossing of $Q$ is a guarded transition

$$hx\longmapsto h' (a/b)x,$$

where $a/b$ is the data multiplier or its reciprocal, and $h'$ already includes the rotation. The guard determines whether that edge exists. There are 70 directed crossings. For each, take fresh integer labels $h_1,\dots,h_s$ coprime to $D$ and replace the step by

$$hx\ \to\ h_1x\ \to\ h_2x\ \to\ \cdots\ \to\ h_sx\ \to\ h'(a/b)x.$$

Use a sufficiently fine geometric subdivision from $h$ to $h'a/b$. The data change only on the last step. On an intermediate label the original guard can still be checked because the old data are present. Fix the point if that guard is false.

**Existence of labels.** Work first in units of $B$ with port labels near 1. The finitely many target ratios are positive. Choose finitely many intermediate real waypoints so that all relative inequalities hold strictly, with slack. Multiply by a sufficiently large $B$ and round to distinct integers coprime to $D$. Even using only integers congruent to 1 modulo $D$ would give bounded rounding error for a fixed number of waypoints. The slack absorbs it.

The code uses a greedy implementation. Move by approximately $1/(2k)$ of the current label toward the target, using $1/3$ when $k=1$, until the last step satisfies the strict bound. Round upward to the first unused integer coprime to $D$. Restart at twice the scale if the bound or progress test fails. For fixed $k$ the ideal fractional step is strictly smaller than $1/(k+1)$, so there is slack even when moving downward. For sufficiently large scale the rounded steps are within a fixed small tolerance of the ideal fractions for any fixed finite number of steps. A bounded number of such moves suffices to get within the stopping threshold for every target, since the nonterminal steps decrease the logarithmic distance by a positive amount bounded away from zero and cannot overshoot. Thus the restart procedure terminates.

**Why the description is finite.** Let $T$ be the product of all labels, ports and waypoints included. Use label $h$ only when $n=h x$ and $\gcd(x,T)=1$. This is equivalent to $\gcd(n,T^2)=h$, so parsing is unambiguous. Every data multiplier uses only primes coprime to $T$. Unrecognised labels are fixed. The resulting permutation simply subdivides selected arrows of $Q$ with otherwise disjoint chains. This preserves periodicity and bijectivity.

All guards on $x$ involve only divisibility by products of the data primes. In the table used here, $D^2$ suffices for forward and reverse checks. For example a reverse zero branch checks that $23\mid x$ and $p\nmid x/23$. Thus $M=T^2D^2$ is a valid, deliberately loose modulus. Each step is multiplication by a fixed fraction selected by the residue modulo $M$. The code factors out common powers as an optimisation. The mathematical rule needs only the indicated finite tests.

Writing $h_0$ for the exit label at state zero, we have

$$h_0\,3^{g(i)}5^b\in F_P
\quad\Longleftrightarrow\quad
\text{program }i\text{ halts on input }b.$$

The other reduction follows by searching for a return. This proves Theorem 1. Taking $i$ to be an interpreter already gives a hard family of starts $C\,5^b$ for a single constant $C$.

## 4. A density that knows every orbit

The next argument applies to every purely multiplicative finite rule of the stated form. Take the finite set $S$ of primes dividing the modulus $M$ or any reduced numerator or denominator of a multiplier. Split a positive integer uniquely as

$$n=u\prod_{p\in S}p^{e_p},\qquad \gcd(u,\prod_{p\in S}p)=1.$$

A type consists of the vector $(e_p)$ and the unit residue $u\bmod M$. The residual factor $u$ never changes. The type determines the current residue, the next ratio, and the next type. A return to the original exponent vector is a return to the original number. Thus periodicity is constant throughout each type.

Each type is a periodic set of integers of computable positive rational density

$$w(e,u)=\frac{1}{\varphi(M)}
       \prod_{p\in S}(1-1/p)p^{-e_p}.$$

Indeed the exact valuations have the displayed product distribution by the Chinese remainder theorem, and the unit residues of the stripped factor are equidistributed. Primes of $S$ outside the modulus impose independent coprimality conditions. For $M=1$ use one unit class.

The integers omitted by truncating all exponents to $e_p<L$ have upper density at most $\sum_{p\in S}p^{-L}$. This tends effectively to zero. Consequently any union of types has a density equal to the sum of its weights. In particular

$$d=\sum_{\text{periodic types }\tau} w(\tau).$$

Given a periodicity oracle the truncations compute $d$. Conversely, enumerate periodic types by parallel searches for a return, counting each only once. To decide a type of weight $w$, use a density oracle to obtain a rational upper bound $U$ with $U-d<w/2$. Accumulate the weights of the discovered types until the sum exceeds $U-w$. At that stage any still missing type of weight $w$ is nonperiodic. The search terminates because the sum tends to $d$. This proves both reductions.

**How compressible are the digits?** For $m$ target bits take $L=m+O(1)$ large enough to put the omitted weight below $2^{-m-2}$. There are at most $\varphi(M)L^{|S|}$ truncated types. Supply $m$ and the number of those types that are periodic. Both integers together use $O(\log(m+2))$ bits for this fixed rule. Dovetail until exactly that many types have returned, then add their weights. The resulting interval meets at most two binary prefix cells of length $m$. One more bit selects the correct prefix. Use the terminating expansion for dyadic rationals and handle $d=1$ separately.

The description need not be obtainable effectively from $m$. This is precisely where noncomputability survives the compression. For background on algorithmically random halting probabilities see [Barmpalias, Aspects of Chaitin's Omega](https://arxiv.org/abs/1707.08109).

**A further consequence.** All periodicity answers for $1,\ldots,N$ together have a description of length $O(\log\log(N+2))$ **given $N$**. Every occurring exponent is at most $\lfloor\log_2 N\rfloor$. Supply the number of periodic types in this box and wait for that many returns. This does not give a computable time bound.

## 5. The original 1932 permutation and the sharp boundary

For any finite affine permutation of the positive integers with slopes $a_r$ on residues modulo $m$, each input class has an image of density $1/(ma_r)$. The images are disjoint and cover everything. Hence

$$\frac1m\sum_r\frac1{a_r}=1,\qquad
\frac1m\sum_r\log a_r\ge0.$$

The second assertion follows from concavity of the logarithm and is strict unless every slope equals one. This is a uniform-residue average. It does not predict the frequencies along any particular orbit.

If $|P(n)-n|=o(n)$, taking a limit on each residue forces all slopes to equal one. On each residue the rule is then a translation by a fixed integer. For a permutation the induced map on residues is a permutation, since two image tails in the same class would overlap. Each residue cycle therefore acts after one turn by a fixed translation. A nonzero translation cannot be a bijection of a one-sided arithmetic progression to itself. Thus every point is periodic, and the whole permutation has finite order. In the purely multiplicative case it is the identity.

The original map $G(3j)=2j,\ G(3j+1)=4j+1,\ G(3j+2)=4j+3$ has slopes $2/3,4/3,4/3$. Its mean log slope is $\log(32/27)/3$. If a positive cycle of length $t$ contains $z$ multiples of 3, its actual step ratios differ from these slopes by factors $1$ or $1\pm1/(4n)$. For minimum element $m$ this yields

$$\left|\frac zt-\log_2(4/3)\right|
 \le \frac{-\log(1-1/(4m))}{\log 2}.$$

Indeed multiply all step ratios around the cycle and take logarithms. A cycle high above zero must therefore have a tightly constrained fraction of multiples of three. This is a necessary condition only. The construction above does not decide the original orbit of 8.

## 6. Reproducing the example

Use Python 3.10 or later. No third-party packages are needed.

~~~bash
python3 gentle_collatz.py --check --raw --limit 400000
python3 gentle_collatz.py --input 1 1
python3 gentle_collatz.py --integer 10000007
~~~

The default $k=100$ construction uses 58 port labels and 39,801 intermediate labels. Its largest two-way relative change is $98924/10000169$, about 0.9892233%. The default trace skips intermediate points and counts the exact length of each chain. The raw option performs every step. The check option tests both inverse identities and the step bound, traverses each directed route on a valid example, and checks the ordinary register computation for input $(1,0)$.

| Inputs | Starting point | Result |
|---|---:|---|
| $(0,0)$ | 10,000,007 | Infinite, by the repeating computation below |
| $(1,0)$ | 30,000,021 | First return after 398,738 individual steps |
| $(1,1)$ | 150,000,105 | First return after 302,448 steps, counted by whole chains |
| $(5,0)$ | 2,430,001,701 | First return after 2,084,145 steps, counted by whole chains |

The second row reaches an 88-digit maximum before returning. The underlying machine halts after 57 instructions. The contour walk also visits predecessor branches and the long chains implementing small movements.

For the first row, after 22 machine instructions the state is 0 and the register vector is $(1,0,0,0,0,0,1,0)$. From $(a,0,0,0,0,0,1,0)$ at state 0, the instruction path

$$0,2,3,4,5,6,8,9,10,11,12,15,20,0$$

restores that form with $a$ replaced by $a+1$. None of these branch decisions depends on $a$. This proves nonhalting by induction and hence an infinite orbit. The finite run limit in the program is never used to infer nonhalting.

