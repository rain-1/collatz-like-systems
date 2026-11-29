# Can the orbit of 8 have a last balance record?

For the permutation $T(3q)=2q$, $T(3q+1)=4q+1$, $T(3q+2)=4q+3$, put $x_i=T^i(8)$. The target is to prove that $H(x_i)$ is unbounded for $i\ge0$. This would prove that 8 escapes, since $H$ takes finitely many values on a finite integer cycle. The target remains open. We prove a quantitative record-renewal theorem for ordinary integer starting heights and exhibit a genuine record of 8 at which finite observations admit opposite outcomes on the rational extension.

A fall, from a multiple of 3, has score $+5$. A rise has score $-3$. Set $I(y)=1$ when every one of the first 128 partial scores from $y$ is strictly positive, and set $I(y)=0$ otherwise. Write $P_y(j)=\sum_{i=0}^{j-1}I(T^i y)$ and $b(y)=8-125I(y)$. For every integer $y\ge2$ the past maximum $H(y)=\max_{k\ge0}\sum_{i=1}^k b(T^{-i}y)$ is finite and satisfies
$$
H(Ty)=\max(0,H(y)+b(y)).
$$
In particular, $H(8)=425$. A forward record is a value strictly larger than every earlier value since the specified start. [Balance theorem](perm_1932_reflected_balance.md) · [Exact checks for this note](../checks/perm_1932_records.py)

## A necessary condition for the last record

If the forward balances from 8 are bounded, their integer maximum $R$ is attained. Let $r$ be its first occurrence. Since $H(11)=433>425$, we have $r>0$. Put $y=x_r$. For every $j\ge1$,
$$
  R\ \ge\ H(T^j y)\ \ge\ R+8j-125P_y(j).
$$
Thus $P_y(j)\ge\lceil8j/125\rceil$ for **every** future prefix. Also $y$ is an odd multiple of 3 and a strict local maximum of the integer heights. Indeed, $I(y)=1$ or the next balance would be $R+8$. The step from its predecessor increased the balance, so the predecessor had $I=0$. If that preceding step were a fall, its score $+5$ followed by the first 127 partial scores of a pass would make the predecessor pass too. So the preceding step was a rise, whose image is odd, and the next is a fall. These are necessary conditions. A later rise from a reset can still beat a record even if all the raw prefix balances from that record are nonpositive.

## Many records from most integer heights

**Theorem.** For $3^m\le y<3^{m+1}$ with $m\ge128$, put $n=m-127$. Outside a set $E$ with
$$
  \#(E\cap[1,X])\ll X^{1-\delta},
  \qquad \delta=\frac{\log_3 2}{8192},
$$
one has
$$
  H(T^n y)>H(y)+4n.
$$
In those $n$ steps there are more than $n/2$ strict record times, counting from the starting balance $H(y)$. If $y$ itself is an attained record of 8, these are also records of 8. Membership in $E$ can be tested from $y$ using only its first $m$ branch decisions.

**Proof.** Use $E=\{y:P_y(n)\ge n/32\}$ on each such shell. The $m$ decisions suffice even for the last 128-step window. Each length-$m$ ternary branch word occupies exactly one residue class modulo $3^m$, and each class occurs twice on the shell. We can therefore count shell integers by giving the $m$ digits the independent uniform distribution. For a single window its pass probability $p$ is below $1/100$. This is an integer comparison: start with one path at score zero, add 5 in one way or subtract 3 in two ways, and discard scores at most zero at every step. After 128 steps the surviving count times 100 is less than $3^{128}$. [Residue-word proof and exact count](perm_1932_fall_counts.md)

Split the $n$ window starts by their index modulo 128. Within one group the windows are disjoint and their indicators independent. If $Z_c$ counts the passes in group $c$, Hölder's inequality with 128 equal exponents gives
$$
  \mathbb E\,2^{P_y(n)/128}
  \le \prod_{c=0}^{127}(\mathbb E\,2^{Z_c})^{1/128}
  =(1+p)^{n/128}.
$$
Since $(101/100)^{64}<2$, Markov's inequality gives $\Pr(P_y(n)\ge n/32)\le 2^{-n/8192}$. Multiply by the shell size $2\cdot3^m$ and sum the geometric bounds over shells up to $X$. This gives the stated power saving. Off $E$, reflection gives $H(T^n y)-H(y)\ge8n-125P_y(n)>131n/32>4n$. Each increase of the running maximum is at most 8, proving the record count. ∎

**Consequence for the particular orbit.** If the forward balances of 8 have a finite cap $R$, every forward height $y$ with $4(\lfloor\log_3 y\rfloor-127)>R$ belongs to $E$. Hence the number of **distinct** forward heights at most $X$, including arbitrarily late returns below $X$, is $O_R(X^{1-\delta})$. The sum of their reciprocals converges, by summing the bound on dyadic intervals. In fact the same $O_R(X^{1-\delta})$ bound holds for the union of all positive integer cycles on which $H$ is everywhere at most $R$ and the argument applies to every individual bounded-balance forward orbit. The exponent is independent of the cap. The theorem gives a condition on all sufficiently large heights of such an orbit, but does not establish that the orbit of 8 leaves $E$ at arbitrarily large heights.

## A record shared with periodic rational orbits

**Theorem.** At time $r=715$ the integer orbit of 8 sets a strict record $H(x_r)=5{,}895$. The next record is $5{,}899$ at time 778. For every $\varepsilon>0$ there is a positive periodic rational orbit, of denominator coprime to 6 and with every height greater than 8, with all of the following properties.

1. Its marked heights are within $\varepsilon$ **from above** of the corresponding integer heights at times $-111$ through 715. Its branches agree during the steps from $-111$ through 714.
2. Its past-defined reflected balances agree **exactly** with those of 8 at all times from 0 through 715, including $H=425$ at the marked start.
3. The maximum reflected balance on its **entire cycle** is exactly $5{,}895$.

There are also positive-density sets of **positive integer** starts matching the indicated branch history and balances, for which the wait to exceed that same record is longer than any prescribed finite deadline. They can be chosen to exceed it eventually. These integer examples can be far from 8 in ordinary absolute value.

**The integer witness.** Let $W$ be the actual word from $z=x_{-111}=3861$ to $x_{715}=509484692246492362593$. The last 111 increments ending at 8 sum to 13 and their maximum suffix sum, including the empty suffix, is 425. Thus any reflected balance in $[0,384]$ entering $W$ gives exactly 425 at time zero, provided these pass indicators agree. Forward iteration gives the two claimed record times. For the raw cumulative fall scores $S_i$ one further exact check gives
$$
 S_{715}\le\min_{715-127\le i<715} S_i.
$$
Consequently a window starting in the final 127 steps of $W$ has already failed by time 715. Every earlier window in $W$ has its entire lookahead there. All pass decisions for steps in $W$ are therefore fixed independently of its continuation. [Integer and rational checker](../checks/perm_1932_records.py)

**Two words that control the balance.** Write $D(x)=2x/3$ and $U(x)=(4x+1)/3$, with digits 0 and 2 respectively. In chronological order let
$$
 A=0002222,\qquad J=00222 .
$$
Their partial raw scores from the start of the word are respectively $(5,10,15,12,9,6,3)$ and $(5,10,7,4,1)$. In a concatenation of these words followed by at least 128 falls, the start of **every** complete word is a pass. The first step there subtracts 117 with reflection. The remaining at most six steps can add at most 48. From entering balance $h$, the balance anywhere in that word is at most $\max(h,48)$. This lets us concatenate the words arbitrarily often while preserving a previously attained record of at least 48.

Their real affine maps are
$$
 A(x)=\frac{2048x+4725}{2187},\qquad
 J(x)=\frac{256x+333}{243}.
$$
The first contracts towards $p=4725/139$. The second has slope $\lambda=256/243>1$ and satisfies $J(x)+d=\lambda(x+d)$ with $d=333/13$. Thus the bound on the balance permits both real contraction and expansion.

**Closing the word near the given integer segment.** Use the cyclic word $W A^u J^s D^t$. Regard $W$ temporarily as its assigned real affine map. Write $V=A^u\circ W$, with slope $a>0$. Take $u$ large enough that $V(0)+d>0$ and $Q_0a<1$ for $Q_0=z/(V(z)+d)$. This is possible since $a\to0$ and $V(z)\to p$. Put $Q_{s,t}=\lambda^s(2/3)^t$. The fixed point at the beginning of $W$ is
$$
 z_{s,t}=\frac{Q_{s,t}(V(0)+d)-(2/3)^t d}{1-Q_{s,t}a}.
$$
The ratio $\log\lambda/\log(3/2)$ is irrational. An integer relation $(2^8/3^5)^v=(3/2)^w$ forces $8v+w=5v+w=0$ by prime factorization, hence $v=w=0$. By density of irrational rotation, for any $Q>0$ there are positive integers $s,t$ tending to infinity with $Q_{s,t}\to Q$. The limiting fixed point $Q(V(0)+d)/(1-Qa)$ equals $z$ at $Q_0$ and is strictly increasing nearby. Choose $Q$ slightly above $Q_0$ and then $s,t$ sufficiently large. This makes $z_{s,t}$ arbitrarily close to $z$ from above. All the finitely many partial maps on $W$ have positive slopes, giving the same one-sided approximation on the whole marked segment.

At each cyclic phase the fixed point has denominator dividing $|3^L-2^e|$, where $L$ is word length and $2^e$ the multiplier numerator. This is coprime to 6. Reducing each successive branch equation modulo 3 forces its assigned input digit, so these are genuine orbits under the rational extension. On $W$ all heights exceed their integer counterparts. The end of $W$ exceeds $p$; successive $A$ block starts remain above $p$, and their lowest intermediate height is at least $8p/27>8$. Each $J$ block grows from start to end and its two initial falls leave at least $4p/9>8$. The final falls descend to $z_{s,t}>3861$.

**The global maximum on the rational cycle.** For large $s,t$ the raw lap balance is negative. Each $A$ contributes at most $-117+48=-69$ and each $J$ at most $-117+32=-85$. In the last $t$ falls, the first $t-48$ positions pass: 49 initial falls keep every partial score positive even if all the remaining steps of a 128-window are rises. The unchanged finite word $W$ cannot offset these losses. The past maximum defining $H$ is therefore finite on the rational cycle and is the unique periodic reflected solution. Indeed, deleting a whole negative lap increases any suffix balance, and iterating the reflection for many laps erases any finite initial value.

Start the recurrence at $W$ with any value in $[0,384]$. Its maximum before the marked 8 is at most $384+8\cdot111=1272$. On the rest of $W$ it agrees with the integer trace, ending at its record 5,895. No $A$ or $J$ block exceeds this. Taking $t\ge128$ gives at least 80 consecutive passes at the start of the final falls, enough to reach zero. The last at most 48 positions return a value at most 384, independent of the original entry. This gives the periodic reflected solution and proves the maximum claim. An explicit example takes $(u,s,t)=(1024,4538,573)$. Its 31,257-step word closes exactly and its marked starting height lies in $(8,8.001)$. The checker reads all branch digits back from the rational heights and computes the maximum from a whole lap.

**Finite delays on integers.** After $W$ prescribe sufficiently many copies of $A$ to cover the desired delay plus the 127-step lookahead. Then prescribe at least 738 consecutive rises. Throughout the delay the block bound keeps the balance at most 5,895. The rises add $8\cdot738>5895$ even from zero. The integer continuation theorem supplies a positive-density set of representatives of the prescribed history with the exact entry balance 425 at the marked seed. The suffix-score check at time 715 keeps the preceding record unchanged. This proves the integer assertion. [Integer continuation theorem](perm_1932_reflected_balance.md#why-fixing-the-balance-still-allows-every-finite-continuation)

The rational construction also applies at any later integer record $r$ with $H(x_r)>1272$, $x_r\ge34$, and $S_r\le\min_{r-127\le i<r} S_i$. Take $t$ long enough to drain the attained record. The result does not assume there are infinitely many such times. To complete the induction on the integer 8 one still needs to exclude a first global maximum whose height satisfies the all-prefix condition. Sparsity among starting integers and agreement of a finite segment, even with exact reflected balances and arbitrarily precise real heights, leave that possibility open.
