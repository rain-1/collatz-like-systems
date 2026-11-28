# The negative basins of the contracting split maps

For each positive odd $d$, let $M_d$ halve even integers. At odd $n$ it takes the unique multiple of four among $n+d$ and $3n+d$. We combine that odd step and the next two halvings into one block. The census had established eventual periodicity on the integers, the positive cycles, and the negative basin at $d=9$. The remaining question was which negative integers reach zero when $3\mid d$. [Original question and special case](split_family.md) · [Positive classification](../deep/split_three_basins.md)

**Theorem.** Write $d=3^a w$, where $3\nmid w$. Define sets $C_a$ of positive integers by the following grammar. Put $C_0=C_1=\varnothing$. For $a\ge2$ put $D=3^a$ and take the seeds
$$
S_a=\{0<u<D:u\equiv D\pmod4\}
\ \cup\ \{0<u<D/3:u\equiv-D\pmod4\}.
$$
Then $C_a$ is the smallest set containing $S_a$ and every $4v+D/3$ with $v\in C_{a-1}$, and closed under $v\mapsto2v$ and $v\mapsto4v+D$.

For every $u>0$,
$$
-u\text{ reaches zero under }M_d
\quad\Longleftrightarrow\quad w\mid u\text{ and }u/w\notin C_a .
$$
Every other negative start eventually becomes positive. When $w=1$ and $a\ge1$, every negative start that becomes positive enters the cycle $(d/3,4d/3,2d/3)$. The other positive cycle $(d,4d,2d)$ has no negative starts in its basin. Together with the positive classification this identifies the eventual cycle of **every integer** for every $d=3^a$.

**Proof.** Modulo $w$, each raw step multiplies by a unit among $2^{-1},1,3$. Hence a start outside $w\mathbb Z$ cannot reach zero. While the input is negative, the next block either increases it strictly or crosses into the nonnegative integers. This follows from the formulas $n/2,(n+d)/4,(3n+d)/4$ for $n<0$. Thus every negative start outside $w\mathbb Z$ becomes positive. On $w\mathbb Z$, the identity $M_d(wn)=wM_{3^a}(n)$ follows from $w^2\equiv1\pmod4$. It suffices to treat $D=3^a$.

Start at $-u$. An even magnitude has next magnitude $u/2$. If $u\equiv D\pmod4$, the signed height after the block is $(D-u)/4$. If $u\equiv-D\pmod4$ and $a\ge1$, it is $3(D/3-u)/4$. In the latter case remove the factor 3 and continue at parameter $D/3$ by the same scaling identity. At $D=1$ and $D=3$, neither odd branch sends a negative integer to a positive one, as direct substitution of the smallest legal magnitudes shows. For $a\ge2$ the direct crossings are exactly $S_a$. Equality $u=D$ or $u=D/3$ at the corresponding branch gives zero. Before a crossing, the three inverse moves on magnitudes are precisely the two closure operations and the move from $C_{a-1}$ in the grammar. Each inverse image has the required parity and residue modulo four. Conversely the positive reduced magnitude decreases at every forward move, so tracing a crossing always ends at one of the listed seeds. This proves exact membership and also gives a test using $O(1+\log u)$ blocks, since a surviving positive magnitude is at most half the old one at each reduced move.

At the first positive block boundary in the original scale, the height lies strictly between 0 and $D$. That open interval is forward invariant at block boundaries, since $0<n<D$ implies $n/2,(n+D)/4,(3n+D)/4<D$. The earlier positive classification gives only the two listed cycles, and the cycle through $D$ has $D$ as its repeating block boundary. This proves the asserted destination.

**Example at $d=27$.** Here $C_2$ is generated from $1,5$ by $v\mapsto2v,4v+9$. The seeds at $d=27$ are $1,3,5,7,11,15,19,23$. Adjoin $4v+9$ for each $v\in C_2$, then close under $v\mapsto2v,4v+27$ to get $C_3$. Thus $-1$ reaches $(9,36,18)$, $-9$ reaches zero, and the formula decides every negative integer. For completeness, on a positive input the elementary block descent reaches $[1,27]$. A boundary at 27 selects $(27,108,54)$ and a boundary below 27 selects $(9,36,18)$. The same positive test with 27 replaced by $D$ works for all $a\ge1$.

**Size of the crossing set.** For every fixed $a\ge2$ and $X\to\infty$,
$$
\#(C_a\cap[1,X])=\Theta_a\!\left(X^{\log_2\varphi}(1+\log X)^{a-2}\right),
\qquad \varphi=(1+\sqrt5)/2 .
$$
To see this, start from a root in $S_j$, $2\le j\le a$, and read inverse moves outward. The doubling move has bit length one. The ordinary move $v\mapsto4v+D$ and the marked move $v\mapsto4v+D$ which also raises the current parameter from $D$ to $3D$ each have length two. There must be exactly $r=a-j$ marks. The output at total bit length $t$ lies between $2^t$ and $2D_{\max}2^t$, where $D_{\max}=3^a$. Indeed each normalized addition is at most $D_{\max}2^{-h}$ with a distinct cumulative length $h\ge1$. Distinct constructions at fixed final parameter give distinct outputs, since the forward residues recover the branch, parameter and first crossing uniquely.

Unmarked words have generating function $1/(1-x-x^2)$ by bit length. The words with $r$ marks have generating function $x^{2r}/(1-x-x^2)^{r+1}$, by splitting at the marks. Their coefficients have order $\varphi^t(1+t)^r$, since the pole at $1/\varphi$ has order $r+1$ and the other pole has greater modulus. Summing the counts up to $t=\lfloor\log_2 X\rfloor$ gives the upper bound. For the lower bound use the root 1 at parameter 9 and $r=a-2$ marks, with $t=\lfloor\log_2(X/(2D_{\max}))\rfloor$. In particular the fraction of negative inputs reaching zero is $1/w$ for every odd $d$. [Exact inverse-tree and raw-orbit checks](check_split_negative_basins.py)
