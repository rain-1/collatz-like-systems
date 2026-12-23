# Three multipliers on one integer, or two linear maps on a pair

**Research note · 23 December 2026**

A rule here means a distinct affine update. A selector may use any fixed finite table of congruences. Counting the table entries as rules would give a much larger count. The companion program implements the table by a short calculation on residues, and defines what to do on every input.

## 1. Scalar theorem

There is a fixed map of the positive integers into themselves whose only possible updates are

$$A(n)=6^{5138}n,\quad X(n)=n/2^{13},\quad Y(n)=n/3^{13}.$$

The selection is periodic in $n$. On inputs where a division is chosen it is exact. Each of the following sets is many-one complete for the ordinary halting problem.

- Starts ever hitting the single integer $T=2^{100139}3^{100178}$.
- Starts having only finitely many distinct forward iterates.

The map need not be injective. For the finite-orbit question, three is minimal among positive rational multipliers on a single positive integer under this definition of the selector. Section 6 gives the lower bound. Section 5 gives a two-coordinate reduction with exactly two linear updates.

These are independently derived arguments. I have not established priority or formally verified them.

## 2. A fixed two-counter machine

Use the eight-register universal program in [Figure 2 here](https://doi.org/10.3390/molecules23061307), a modification of Korec's universal machine. See also [Abel and Hendrickson, Figure 5](https://doi.org/10.4230/LIPIcs.FUN.2024.1). On input $R_1=g(i)$, $R_2=b$, others zero, it halts iff program $i$ halts on $b$ for a computable encoding $g$. Its table is the tuple U in the implementation.

Compile it into two counters $u,v$. At each simulated instruction boundary,

$$u=23^t\prod_{j=0}^7 p_j^{R_j},\qquad v=0,$$

where $p_j$ are the primes from 2 through 19 and $t$ is elapsed instruction count. Multiply $u$ by 23 before executing the instruction. To increment register $j$, multiply $u$ by $p_j$. To conditionally decrement, divide exactly by $p_j$ if possible, otherwise leave $u$ unchanged and take the zero branch.

For multiplication by $p$, consume $u$ one at a time, adding $p$ units to $v$ for each, then transfer $v$ back. For conditional division, transfer one unit to $v$ per full group of $p$ units removed from $u$, remembering the remainder in finite control. If the remainder is zero transfer $v$ back directly. Otherwise restore the remainder, and add $p$ units to $u$ per unit of $v$. All loops terminate on finite counters.

At halt, empty both counters and enter a stationary instruction at the label called stop. At nonhalting instruction boundaries $u\ge23^t$, so the run is unbounded. The resulting program has 1,167 states and 1,401 labelled edges, including zero branches. A transition $e$ from $i$ to $j$ has counter change $(d_x,d_y)$ equal to zero or one positive or negative coordinate unit. A negative step is selected only at a positive counter.

## 3. Converting the program into three arithmetic moves

Write $n=2^x3^y$ on the simulated inputs. The three moves on the exponent pair are

$$A:(x,y)\mapsto(x+L,y+L),\quad X:(x,y)\mapsto(x-K,y),\quad Y:(x,y)\mapsto(x,y-K),$$

where $K=13$, $W=2569$, $L=2W=5138$, and $H=KW=33397$.

Give each state $i$ a distinct column $c_i$. Immediately to its right put one consecutive column $s_e$ for every edge **entering** that state. Allocate these groups in the insertion order of the program, then assign each edge a distinct row $r_e$ by enumerating the edges from zero. The order used is the one in the source. There are $W-1$ allocated columns. In particular $0\le c_i<s_e<W$ for an edge entering $i$.

Encode a state and its counters by

$$x=K(L+Wu+c_i),\qquad y=K(L+Wv+W-1).$$

For a universal input with register values $R_1=a,R_2=b$, use state zero, $u=3^a5^b$, $v=0$. This is a computable encoding. Its cost can be enormous.

### The routing procedure

A transition uses thirteen layers $t=0,\ldots,12$. Use coordinates $a',b'$ defined by $(x,y)=K(a',b')+t(L,L)$. An $X$ or $Y$ subtracts one from a coordinate. An $A$ advances the layer, leaving the coordinates unchanged except on the wrap from 12 to 0, where it adds $L$ to both. The selector sees only the layer, the two coordinates modulo $W$, and two zero flags.

1. At layer 0 read the state column and choose edge $e$ using the counter zero test if necessary. Move down with $Y$ from row $W-1$ to row $r_e$ within the same tile. The original state column and zero flags stay valid throughout. Then advance by $A$.
2. On layers 1, 2, 3, 4 move left with $X$ by a total of $c_i+L-d_xW-s_e$ units, advancing by $A$ at the end of each layer. The row residue identifies $e$.
3. On layers 5, 7, 9, 11 move down with $Y$ by a total of $r_e+L-d_yW-(W-1)$ units. The column residue $s_e$ identifies the edge. Advance by $A$ at the end of each layer, including the idle layers 6, 8, 10.
4. On layer 12 move left while in an incoming-edge column. This lands at the destination column $c_j$ because its group is consecutive. Apply $A$ to wrap the layer.

In steps 2 and 3 split the total greedily into four lengths of at most $W-1$ each. The program checks these bounds for every edge. For a chunk starting at residue $z$ with length $d<W$, keep moving precisely while $(z-\text{current residue})\bmod W<d$. The first failure occurs after exactly $d$ moves, including a zero-length chunk. This is a finite residue test.

Before the wrap, the coordinates are $W(u+d_x)+c_j$ and $W(v+d_y)+W-1$. They are nonnegative, so the two decreasing parts have never attempted an illegal division. The wrap restores the required encoding of the destination. This proves the simulation by induction.

For the stop label and two zero counters the encoding gives the stated $T$. The stationary transition has length $K+2L=10289$ raw steps. The verifier checks the first return. A nonhalting input cannot reach this cycle because its values at instruction boundaries are unbounded. Conversely a halting input reaches the cycle through the cleanup routine. Both target reachability and finiteness of the set of iterates are semidecidable by simulation, completing the reductions.

## 4. Checking that the selector really is periodic

The exponent picture is for proving the simulation. The scalar implementation never needs an unbounded factorisation or a bit-length test. Here is why.

In the two moduli $r=200383$ and $s=601147$ we use these finite identities, checked by the source.

| Modulus | Base of order $H$ | Identity |
|---|---:|---|
| $r$ | $64=2^6$ | $3^6\equiv64^{28630}$ |
| $s$ | $262144=2^{18}$ | $3^{18}\equiv262144^{12279}$ |

Tabulate the $H$ successive powers of each base, verifying that they are distinct and return to 1. The table positions of $n^6\bmod r$ and $n^{18}\bmod s$ are respectively $x+28630y$ and $x+12279y$ modulo $H$. Their difference determines $y$ because $28630-12279$ is coprime to $H$. It then determines $x$ as well, both modulo $H$. If an entry is missing, choose $A$.

The layer is $t=xL^{-1}\pmod K$. If the $y$ residue disagrees, choose $A$. Subtract $tL$ from both residues, divide by $K$ and reduce modulo $W$ to get the routing coordinates. At layer zero a zero first counter has $x<3H$, and a positive one has $x\ge3H$. So the flag is precisely failure of divisibility by $2^{3H}$. The other flag uses $3^{3H}$. If the selected division is not exact, choose $A$.

Consequently the entire scalar choice depends only on the residue modulo

$$M=200383\cdot601147\cdot6^{100191}.$$

This upper bound is deliberately loose. The complexity of the construction resides in its finite selector.

## 5. Exactly two linear updates on a pair

Write $a=6^{5138}$, $b=2^{13}$ and $c=3^{13}$. On pairs of nonnegative integers use

$$U(x,y)=(y,ax),\qquad V(x,y)=(x/b,y/(ac)).$$

Use $V$ only if $b\mid x$ and $ac\mid y$ and one of the following holds.

- $r\nmid x$, $r\mid y$, and the scalar selector on $x$ requests $X$.
- $r\mid x$, $r\nmid y$, and the scalar selector on $y/a$ requests $Y$.

In every other case use $U$. These tests are periodic in both coordinates, for example modulo $abcMr$. They ensure exact division on all inputs. On simulated axis states the positive value is a product of powers of 2 and 3, hence coprime to $r$. The relevant arithmetic on a state $(n,0)$ is as follows, in chronological order.

| Requested scalar update | Pair updates | Result |
|---|---|---|
| $X$ | $V$ | $(n/b,0)$ |
| $A$ | $U,U$ | $(an,0)$ |
| $Y$ | $U,V,U$ | $(n/c,0)$ |

The last $U$ in the third row needs a check. At $(0,n/c)$, if $ac\nmid n/c$ it is automatic. Otherwise the tested scalar argument is $n/(ac)$. Its layer is one before that of $n$, since dividing by $a$ decrements the layer and dividing by $c$ leaves it unchanged. Only layers $0,5,7,9,11$ ever select $Y$, and no two of them are consecutive modulo 13. Hence $V$ cannot be chosen here. This is the reason for the idle layers.

Thus $(T,0)$ is reachable on the encoded inputs exactly in the halting case. An infinite computation is unbounded on the axis, and a finite computation produces a finite orbit. The same two decision problems are halting-complete.

## 6. Why two multipliers cannot do this on one integer

Consider any fixed choice of two **positive rational multipliers**, selected by a finite modulus, giving an integer on every positive input. The following argument concerns finiteness of the forward orbit. A finite orbit must repeat, so on its periodic part the product of used multipliers is exactly one.

If neither multiplier equals 1, a cycle requires one multiplier above 1 and one below, with a positive product relation between their integer powers. With no such relation every orbit is infinite. If a relation exists, the two multipliers can be written as $w^u$ and $w^{-v}$ for positive integers $u,v$ and a rational $w>1$. This follows by reducing their proportional integer vectors of prime exponents to a primitive vector.

If $w$ has a denominator greater than one, the integer points $n w^j$ with $j$ integral lie in a bounded exponent interval for each fixed $n$, by integrality at the numerator and denominator primes. Every orbit is then finite. If $w$ is an integer, write $n=m w^j$ with $j\ge0$ maximal. Iteration just moves $j$ by $+u$ or $-v$. For fixed $m$ the sequence $m w^j$ modulo the selector modulus is effectively eventually periodic by finite-state iteration. Above that threshold, a repeated exponent residue with positive net displacement along an excursion certifies unbounded growth. Zero displacement gives a repeated state. Negative displacement forces a return to the finite lower region if it keeps repeating. Equivalently, simulate until a state repeats or a higher matching residue is found on one excursion above the threshold. On an infinite distinct orbit the lower region is eventually left forever and the latter certificate must occur.

If one multiplier is 1, choosing it fixes the point. Repeating the other multiplier with a nontrivial denominator can only go on for finitely many steps by prime divisibility. For an integer multiplier its residue sequence repeats, so it is decidable whether the identity is reached. Both identity multipliers are immediate.

The same lower bound applies to positive-slope rational affine formulas with a common rational fixed point: translate by that point, clear its denominator and keep the sign separately. The selector remains periodic in the scaled coordinate. The proof does not cover affine branches with different fixed points.

## Reproduction

Run the standard-library Python program with assertions enabled.

~~~sh
python3 affine3.py
~~~

The checks traverse all 1,401 edge types with representative counters, covering 12,623,208 individual exponent updates. They compare 18 actual integer steps with the corresponding pair paths, check the exact period of the designated target in exponent coordinates, and run 162 register-instruction tests. Correctness for arbitrary counter values rests on the argument above. The raw scalar orbit is impractically large even for many small inputs.

