# Rising runs in a Kakutani cycle

For the positive Kakutani map, divide by 2 if possible, otherwise divide by 3 if possible, and otherwise take $5x+1$. A *core* is a positive integer coprime to 6. Its next core is $G(x)=(5x+1)/h$, where the *clock* $h$ is the entire factor of $5x+1$ supported on 2 and 3. A rising run is a maximal string of strictly increasing **core** steps. Erasing the divisions from a positive periodic orbit in this way gives a periodic core orbit. The known raw cycle $1,6,3$ gives the fixed core 1.

**Theorem.** Every other positive cycle has at least **38 rising runs** in one primitive period. More generally, if a finite path of $K>0$ core steps starts at $m\ge13$, stays at or above $m$, and has $J$ rising runs, then, with natural logarithms and $\alpha=\log 5/\log 4$,
$$
 K<12(\alpha^J-1)\log(410(m+1)).                                      \tag{1}
$$
The second statement holds without a computational premise. The first uses Matveev's theorem and the published verification of this particular map below $10^{16}$. [Oliveira e Silva's verification](https://sweet.ua.pt/tos/px%2B1.html) · [Matveev's real-field bound, Theorem 9.4](https://annals.math.princeton.edu/wp-content/uploads/annals-v163-n3-p05.pdf)

## Bounding the length for a prescribed number of runs

For $x>1$ only clocks 2 and 4 cause rises. A clock 2 is possible only at $x\equiv2\bmod3$, sends it to $1\bmod3$, and forces the next clock to be divisible by 6. Consequently every rising run is a string of clocks 4 and possibly a final 2. Let $R,Q,S$ count the clocks 4, clocks 2 and falls, respectively. Then $Q\le J$. The ratios of shifted heights $(G(x)+1)/(x+1)$ for these three cases are $5/4$, at most $5/2$, and at most $5/6+1/(3(x+1))\le6/7$. Comparing the two endpoints gives
$$
 (7/6)^S\le(5/4)^R(5/2)^Q,\qquad K\le(5/2)R+7J,
$$
since $(7/6)^3>(5/4)^2$ and $(7/6)^6>5/2$.

If a run starts at $u$ and has $r$ clocks 4, then $4^r\mid u+1$. Its peak, increased by 1, is at most $(5/2)(u+1)^\alpha$. Put $b=\log(5/2)/(\alpha-1)$. For the $i$-th run, numbered from zero, this gives
$$
 \log(u_i+1)+b\le\alpha^i(\log(m+1)+b).
$$
Indeed intervening falls decrease the height. Sum $r_i\le\log(u_i+1)/\log4$ to get
$$
 K\le\frac{5/2}{\log(5/4)}(\alpha^J-1)(\log(m+1)+b)
    +J\left(7-\frac{(5/2)\log(5/2)}{\log(5/4)}\right).
$$
The coefficient of $J$ is negative, the first prefactor is below 12, and $b<6<\log410$. This proves (1).

## Excluding a cycle with at most 37 runs

Start at its minimum $m$. Oliveira e Silva's verification gives $m\ge10^{16}$. If $J\le37$, (1) gives $K<3000\log(410(m+1))$. Write $A,B$ for the exponents of 2 and 3 in the product of the $K$ clocks. Multiplication around the cycle gives
$$
 0<L=A\log 2+B\log 3-K\log 5
   =\sum_{x\ {\rm on\ the\ core\ cycle}}\log(1+1/(5x))\le K/(5m).       \tag{2}
$$
The product of the clocks is at most $6^K$, so $K\le A\le3K$ and $0\le B\le2K$.

Apply Theorem 9.4 cited above to $\lvert 2^{-A}3^{-B}5^K-1\rvert=1-e^{-L}\le L$. Take degree 1 and height bounds $1,2,2$ for $2,3,5$. The real-field coefficient $1.4\cdot30^6\cdot3^{4.5}\cdot4$ is less than $10^{14}$. Thus
$$
 \log m < \log K +10^{14}(1+\log(3K)).
$$
It follows that $K<10^{20}$. Indeed $3000[\log(820K)+10^{14}(1+\log(3K))]/K$ decreases for $K\ge1$ and is below 1 at $10^{20}$.

The remaining reductions use three integer lattices. For $N=10^d$ write $p_i$ for the nearest integer to $N\log i$, for $i=2,3,5$. The lattice consists of $(a,b,ap_2+bp_3+cp_5)$ with $a,b,c\in\mathbb Z$. For $K\le U$ and $L\le\delta$, the vector $(A,B,Ap_2+Bp_3-Kp_5)$ is nonzero and has squared norm at most
$$
   (3U)^2+(2U)^2+(N\delta+3U)^2.                                      \tag{3}
$$
The nearest-integer error uses $(A+B+K)/2\le3K$.

| $d$ | $U$ | Excluded $L\le\delta$ | Consequence from (1) and (2) |
|---:|---:|---:|---|
| 70 | $10^{20}$ | $10^{-48}$ | $m<K10^{48}/5$, hence $K<500000$ |
| 20 | $500000$ | $10^{-14}$ | $m<K10^{14}/5$, hence $K<152000$ |

For each row the checker supplies integral basis vectors $u,v,w$, verifies membership and determinant $\pm p_5$, and compares (3) with the three squared orthogonal lengths
$$
 \|u\|^2,\qquad\|u\times v\|^2/\|u\|^2,\qquad p_5^2/\|u\times v\|^2.
$$
All three exceed (3). In any nonzero integer combination of the basis, project off the vectors preceding the last one with nonzero coefficient to get the asserted lower bound on its norm.

Finally take $d=17,\ U=152000$. From $m\ge10^{16}$ the three absolute coordinates are bounded by $3U,2U,5U$. Dotting this box with the three dual basis vectors bounds the absolute integer coefficients of $u,v,w$ by $1,1,1$. Among the 27 combinations, none meets the coordinate bounds and the necessary exponent bounds with $1\le K\le U$. This contradicts (2), proving the theorem. The certificate encloses the logarithms by rational series throughout. It runs in standard Python and does not invoke a lattice reduction library. [Exact certificate](check_kakutani_cycles.py)

## Finite continuations after long rising runs

Even a restricted family with one fixed cofactor realizes every legal finite list of subsequent clocks. More precisely, for $t\ge2$ put $r=2t-3$ and $n=6\cdot4^r-1$. Given any finite list of clocks that occurs from a positive core, arbitrarily large $t$ give a path from $n$ starting with $r$ clocks 4, then $2,6,6$, then the prescribed list. The heights during that prescribed list can all be taken greater than $n$.

After the clocks 4 the height is $6\cdot5^r-1$. The next two clocks $2,6$ give $3\cdot5^{r+1}-2$ and $(5^{r+2}-3)/2$. Their exact divisors follow by checking oddness and residues modulo 3. One more division factor of 6 gives the odd integer
$$
 W(t)=(25^t-13)/12=2F(t)-1,\qquad F(t)=(25^t-1)/24,
$$
whenever $3\nmid W(t)$. For $p=2,3$ and $t>s\ge0$, $v_p(F(t)-F(s))=v_p(t-s)$. Indeed $v_p(25^j-1)=v_p(24)+v_p(j)$ by the binomial theorem, using $25\equiv1\bmod4$ for $p=2$. Therefore $F$ permutes the residue classes at every modulus $2^a3^b$.

If the desired list starts at $z$ and its clocks have product $H$, solve $F(t)\equiv(z+1)/2\bmod 6H$. All $t$ in the resulting progression give $W(t)\equiv z\bmod6H$. In particular it is a core. At each subsequent step the difference from the reference path is multiplied by $5/h$ and stays divisible by 6 times the product of the remaining clocks. This proves exact replay. Finally $W(t)/n$ tends to infinity and every fixed prefix of the list acts by an affine map of positive slope. This proves the height assertion.

## A typical continuation on the same sparse family

Write $\lambda=2\log2+(6/7)\log3$. For every $0<\delta<1-\log5/\lambda$ (threshold about 0.30865), a proportion tending to one of the eligible integers $t$ have some $k=O(\log t)$ for which
$$
 G^k(W(t))\le W(t)t^{-\delta}.
$$
Eligibility is $t\equiv0,1\bmod3$, since $F(t)=1+25+\cdots+25^{t-1}\equiv t\bmod3$.

To prove this, use uniform measure on odd binary residues and independently on ternary unit residues, compatibly at every prime power. Conditional on the sign modulo 3, the valuations $a,b$ of 2 and 3 in the next clock have the following laws. In both signs $\Pr(a=j)=2^{-j}$ for $j\ge1$. From sign $-1$ one has $b=0$, and the next sign is $-1$ exactly for even $a$. From sign $+1$, $\Pr(b=j)=2/3^j$ for $j\ge1$; the output sign is equiprobable and independent of $a,b$. These laws apply after any preceding clocks and signs: on a branch with fixed $a,b$ and both signs, the inverse affine map $z\mapsto(2^a3^bz-1)/5$ is a bijection from the odd units of the output sign onto the input residue cylinder. It transports its normalized uniform measure.

The two-state chain has probabilities $1/3,1/2$ of next sign $-1$ from signs $-1,+1$, respectively, hence stationary $+1$ mass $4/7$. Its occupation fractions converge in probability. Conditional means are $2$ for $a$ and $(3/2)\boldsymbol1_{\{+1\}}$ for $b$, with uniformly bounded second moments. Subtracting these means gives martingale differences with mean-square average $O(1/k)$. Thus the totals $A,B$ of the valuations in $k$ steps satisfy $A/k\to2,\ B/k\to6/7$ in probability.

Choose $c$ with $c\lambda<1,\ c(\lambda-\log5)>\delta$ and let $k=\lfloor c\log T\rfloor$ on $T\le t<2T$. With a fixed sufficiently small $\varepsilon>0$, call a word typical when both mean valuations differ by less than $\varepsilon$ from their limits. The exact replay congruence above shows that membership in the union of typical words is determined modulo
$$
 M=2^{1+\lceil(2+\varepsilon)k\rceil}3^{1+\lceil(6/7+\varepsilon)k\rceil}=o(T).
$$
Modulo $M$, $F$ permutes all residues, so $2F-1$ hits each odd residue twice and restricting to the eligible $t$ gives equal multiplicity on the cores. Counting whole periods leaves an error at most $M$ on the interval. Thus all but $o(T)$ eligible $t$ have typical words. For each, all intermediate heights are at least $W(t)/H$, where $H=2^A3^B\le M$. The exact telescoping identity gives
$$
 \log(G^k(W(t))/W(t))=k\log5-\log H+O(kH/W(t)).
$$
The error tends to zero since $W(t)$ grows exponentially, and $\varepsilon$ can be chosen with $c(\lambda-\varepsilon\log6-\log5)>\delta$. Summing the exceptional counts on dyadic intervals proves the asserted relative natural density.

The cycle bound allows arbitrarily many rising runs. On this sparse family $W(t)/n(t)$ grows as a positive constant times $(25/16)^t$; the polynomial contraction proved here still leaves descent below the initial $n(t)$ open. [Finite checks for the clock identities](check_kakutani_orbits.py)

For paths confined to clocks 2, 4 and 6, the return at clock 2 has an exact inverse and a geometric law in natural density. Whether every core above 1 eventually uses a larger clock remains open. [Return map, survivor count and exclusions](kakutani_small_clocks.md)
