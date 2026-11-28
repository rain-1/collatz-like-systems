# Sharp cycle counts over two quadratic integer rings

The census asks whether a single residue orbit can carry more than three cycles over either $\mathbb Z[\sqrt2]$ or the Eisenstein integers $\mathbb Z[\omega]$, $\omega^2+\omega+1=0$. **Three is the sharp upper bound in both rings**, for every allowed nonzero parameter $c$. [Original question and map specifications](rings.md)

Write $R$ for the ring and $\pi$ for $\sqrt2$ or $1-\omega$, respectively. Assume $\pi\nmid c$. On a multiple of $\pi$ the raw map divides by $\pi$. Otherwise it adds $ec$, where the digit $e$ is uniquely chosen to make the sum divisible by $\pi$. With $e=0$ in the divisible case, the digit sets are $\{0,1\}$ and $\{-1,0,1\}$ respectively. Fold each addition together with the following division. In the normalized coordinate $x=z/c$ the folded map is $V(x)=(x+e)/\pi$. Folding gives a bijection between raw cycles and folded cycles. Modulo $c$ the unnormalized folded map multiplies by $\pi^{-1}$. Every cycle over a residue orbit visits each residue in it, and every residue orbit supports a cycle by eventual periodicity.

**Real quadratic case.** Write $x=A+B\sqrt2$. The rational coordinates have odd denominators since the norm of $c$ is odd. Define $H(t)=(t+e)/2$, with $e\in\{0,1\}$ chosen to make the numerator even in the rationals of odd denominator. Then
$$
V(A,B)=(B,H(A)),\qquad V^2(A,B)=(H(A),H(B)).
$$
Indeed divisibility by $\sqrt2$ tests the constant coordinate modulo 2. Each coordinate under $H$ enters $[0,1]$ in finite time. A value above 1 decreases strictly and a value below 0 increases strictly until it enters the interval, on a lattice of fixed odd denominator. Inside, the endpoints are fixed and the open interval is invariant. On the nonintegral residues of that lattice modulo 1, $H$ permutes residues by multiplication by $2^{-1}$. Hence every representative in the closed square with odd-denominator coordinates is periodic for $V$.

Fix a residue of $z$ modulo $c$. Its lifts to $x$ differ by arbitrary integer pairs. An integral coordinate has exactly two representatives in the square (0 and 1), and each nonintegral coordinate has exactly one. This gives the following exact rule for the entire residue orbit:

| Coordinates modulo 1 | Number of cycles | How to distinguish them |
|---|---:|---|
| Both nonintegral | 1 | A unique periodic lift per residue |
| Exactly one integral | 2 | The integral coordinate ends at 0 or 1 according as its initial value is nonpositive or positive |
| Both integral (zero residue) | 3 | The two equal corners are fixed, and the two mixed corners are interchanged |

The number of integral coordinates is invariant since $H$ preserves integrality in both directions. In the middle row the endpoint label follows its coordinate through each swap, so the two lifts cannot lie on the same cycle. This also gives the basin for each integer input in the ring.

**Eisenstein case.** Suppose four distinct periodic lifts have the same residue. Write their normalized positions as $x_0,\ldots,x_3$. Their differences $q=x_i-x_j$ lie in $R$ at every time. All four positions remain distinct since the folded map permutes periodic points. Each difference evolves by $(q+e_i-e_j)/\pi$. Taking the maximum over a common period gives $|q|\le2/(\sqrt3-1)$, and therefore
$$
1\le N(q)\le7,\qquad N(a+b\omega)=a^2-ab+b^2 .
$$
Up to translation, represent the four positions by their integer differences from the lexicographically least one, and sort them in coefficient order. This gives an unordered four-point configuration containing $(0,0)$. There are 215 possibilities satisfying the pairwise norm bounds. To make the elimination reproducible, the state and transition rules are:

1. Take three distinct lexicographically positive points of norm at most 7 and adjoin the origin. Keep the set if every pairwise difference has norm at most 7. The coefficient range $[-3,3]$ suffices since $N(a+b\omega)\ge3a^2/4,3b^2/4$.
2. Try each of the three digits $e_0$ for the point serving as origin. At a relative point $(a,b)$, the digit $e$ is forced by $a+b+e-e_0\equiv0\pmod3$. Add $e-e_0$ to the constant coordinate, then divide by $1-\omega$. The division of $(u,v)$ gives $((2u-v)/3,(u+v)/3)$. Translate the new set to its least point, sort, and retain it if it is a state.
3. Repeatedly discard every state without a successor among the remaining states. Their counts are $215,195,149,98,24,0$.

A periodic configuration would survive every deletion. Thus even four distinct periodic *points* over one residue are impossible, which implies the bound on cycles. Sharpness follows at residue zero for each $c$. The three normalized points $e/(\pi-1)$ for $e=-1,0,1$ lie in $R$ since $\pi-1=-\omega$ is a unit. Each is fixed by the folded map with the indicated digit. [Exact elimination and coordinate checks](check_ring_cycle_bounds.py)
