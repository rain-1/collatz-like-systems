# Which blocks increase the weighted fall count?

Use the 1932 permutation $T(3m)=2m$, $T(3m+1)=4m+1$, $T(3m+2)=4m+3$. Set $x_i=T^i(8)$, $S_0=0$, and give each step score $S_{i+1}-S_i=5$ if $3\mid x_i$ and $-3$ otherwise. For a horizon $k\ge1$ put

$$
w_i=\max\bigl(0,\min_{1\le j\le k}(S_{i+j}-S_i)\bigr),\qquad W(N)=\sum_{i<N}w_i.
$$

The target uses $k=128$ and asks for arbitrarily large $N$ with $5W(N)-N<0$. This would prove the 40% statement and escape of 8. The target remains open. [Reduction to weighted counts](perm_1932_fall_counts.md)

## Exact accounting for overlaps

At a block boundary $i$, take the **first** $h\in[1,k]$ such that $S_{i+h}-S_i\le w_i$, then continue from $i+h$. Write $\delta=S_{i+h}-S_i$. When $w_i>0$, $\delta=w_i$ and all intermediate scores are strictly above the terminal score. When $w_i=0$, all intermediate scores are strictly above the initial score and $\delta\le0$. In either case **every interior position has weight zero** because its window sees the block endpoint. Thus a block contributes exactly $5w_i-h$ to the excess $5W-N$. Inside a block the weight is all paid on the first step and the excess subsequently decreases by one per step. Its minimum is attained at a boundary. Consequently the target holds if and only if arbitrarily late block boundaries have negative excess.

Adjacent passes cannot both be weak. If $w_i,w_{i+1}>0$, then step $i$ is a fall and all subsequent scores up to $i+k$ are at least $S_i+5$. Hence $w_i=5$. More generally, let $a,\ldots,b$ denote the first and last passing indices of a group in which successive passes are at distance at most $k$. Then the group's total weight is $S_b-S_a+w_b$. Indeed, for consecutive passes $i<j$ in the group, the minimum over $[i+1,j]$ equals $S_j$. If it were lower, its last occurrence before $j$ would be a pass, since all scores through $j+k$ after that occurrence are higher. The remaining scores through $i+k$ are also at least $S_j$. Thus $w_i=S_j-S_i$, and summing proves the formula.

**Five types.** Independently of $k$, the following are the only blocks that can increase $5W-N$. The third column counts raw falls; all other raw steps are rises.

| Length $h$ | Weight $w$ | Falls $f$ | Increase $5w-h$ | Multiplier before rounding |
|---:|---:|---:|---:|---:|
| 1 | 5 | 1 | 24 | $2/3$ |
| 2 | 2 | 1 | 8 | $8/9$ |
| 4 | 4 | 2 | 16 | $64/81$ |
| 7 | 3 | 3 | 8 | $2048/2187$ |
| 12 | 4 | 5 | 8 | $524288/531441$ |

Indeed $w>0$ implies $w=8f-3h\in\{1,2,3,4,5\}$. If $w=5$ the first step already attains the minimum, so $h=1$. Otherwise $5w>h$ and $3h+w\equiv0\bmod8$ give the displayed possibilities. All five actually occur on the orbit of 8 at $k=128$.

## Integer heights at the block boundaries

**Theorem.** On the orbit of 8, a block increases $5W-N$ if and only if its endpoint is strictly lower than its start. Every other block ends strictly higher. This holds for every horizon $k$. In particular a block with $5w=h$ increases the integer height.

For a block in the table write $d=2^{2h-f}/3^h<1$. Its endpoints $x,y$ satisfy

$$
y\le d x+(4/3)^{h-f}-1 .
$$

For an upper bound choose the plus sign on every rise. Moving a fall before a rise increases the affine constant, so all falls first gives the displayed bound. The largest of the five ratios $((4/3)^{h-f}-1)/(1-d)$ is $3449871/7153<483$, from the twelve-step block. Thus $y<x$ for $x\ge483$. For $1\le x\le482$ direct exact testing of the five raw signatures, including the strictly higher intermediate scores when $h>1$, gives just one failure of $y<x$: the block $3\to2\to3$ on the disjoint 2-cycle. This enumeration even allows any future after the endpoint.

For the converse we prove a fact about **all intervals on the orbit of 8**, independently of the parser. If at most two fifths of the steps of a nonempty interval are falls, its endpoint is strictly higher. To see this, let $R$ be the number of rises and $f\le2R/3$ the number of falls. The unrounded multiplier is at least $(256/243)^{R/3}$. The correction on a rise from $z$ is $1\pm1/(4z)$, and the minus sign requires $z\equiv1\bmod3$. Every height on the orbit is at least 8. In a group of five to nine successive rises the input heights are distinct, since the first nine rises from 8 contain no return and the map is injective. The product of the corrections on any group of $r$ such rises is at least

$$
\prod_{j=0}^{r-1}\left(1-\frac{1}{4(10+3j)}\right)>(243/256)^{r/3}.
$$

For $r=5$ the left side is $12578895/13697024$ and cubing verifies the inequality. The factors increase, so their geometric mean is nondecreasing. Every $R\ge5$ splits into groups of five to nine. This proves strict growth. If $R<5$, there are at most six raw steps. If all input heights are at least 15, $(59/60)^3(256/243)>1$ proves growth directly. Otherwise the start is $T^{-j}(v)$ with $v<15$ and $0\le j\le5$. Outside the small cycles through 1, 2 and 4 there are 17 such candidates. The exact checker finds no exception. For every block outside the table $\delta\le w\le h/5$, so $f=(3h+\delta)/8\le2h/5$, proving the theorem.

**A single uninterrupted string of the five types is bounded.** At $k=128$ let $x$ be its first height and $\alpha=\log_2(4/3)$. Its length in raw steps on the orbit of 8 is at most

$$
14+\frac{\log_2(\max(1,x-483))}{5/12-\alpha}.
$$

For each of these blocks $y-483\le d(x-483)$ and $f/h\ge5/12$, so $d\le2^{-(5/12-\alpha)h}$. While endpoints remain at least 484, multiply these inequalities and use $y-483\ge1$. At most twelve further steps can lead below 484. Of the starts up to 483 only 3 and 111 pass the actual 128-step test for a block in the table. The orbit of 8 excludes 3; the block at 111 has length two and ends at 99, which fails the same test. Repeated strings separated by rising blocks are not bounded by this argument.

## A bound on the combined weight of separated clusters

For each group of passes defined above, take the interval $[a,r)$ starting at the first pass and ending at the endpoint of the block from its last pass. These intervals are disjoint. At any block boundary $N$ sum over the groups in $[0,N)$. Write $H$ for the sum of the interval lengths and $D=\sum_{[a,r)}\log_2(x_a/x_r)$ for their total logarithmic loss in height, allowing gains to cancel losses. Then, with $\alpha=\log_2(4/3)$,

$$
W(N)\ \le\ (8\alpha-3)H+8D+16+N/4096. \tag{1}
$$

Indeed each interval carries weight $S_r-S_a=8F_{[a,r)}-3(r-a)$. The exact branch product gives this as $(8\alpha-3)(r-a)+8\log_2(x_a/x_r)+8E_{a,r}$, where $E_{a,r}$ is the sum of the base-two logarithms of the rounding corrections. Only inputs $z\equiv2\bmod3$ contribute positively. In any 65,536 consecutive raw steps the heights on the orbit of 8 are distinct by the [previous finite return check](../checks/perm_1932_smooth_rises.py). The sum of all positive corrections, even after selecting any subset, is less than two bits in such a chunk. In natural logarithms it is at most

$$
\frac1{32}+\frac1{12}\log(1+3\cdot65536/8)<1.
$$

This follows by summing $1/(4z)$ over distinct $z\ge8$ congruent to 2 modulo 3, and $1/\log 2<2$. Applying this bound to chunks of the **whole prefix** proves (1) with no error per cluster.

Consequently, if $N\ge4096$, $H\le3N/5$, and the product of cluster endpoint heights is at least the product of their starting heights, then $W(N)<N/5$. Here $D\le0$ and $\alpha<27/65$ follows by integer powers. At the boundary $N=9969$ the 20 clusters occupy 1,776 steps and their endpoint-to-start product exceeds $2^{13}$.

The same estimate on one cluster shows that if its average weight is at least $1/3$, its length is less than $800(\log_2(x_a/x_r)+2)$. Indeed the interval then has fall fraction at least $5/12$, and $5/12-\alpha-1/32768>1/800$. This bound allows arbitrary mixtures of rising and falling blocks inside the cluster.

## The remaining excess

At the last complete block boundary before step 10,000, which is step 9,969, the five types have occurred respectively 60, 43, 2, 5 and 1 times. They add 1,864 units to $5W-N$. All other blocks together subtract 9,513. The remaining 31 positions have weight zero, giving $W(10000)=464$. These are exact counts for this prefix.

For arbitrary boundaries the same accounting is exact. The cost of the five types must be outweighed by the total saving $\sum(h-5w)_+$ along arbitrarily long prefixes to prove the weighted target. On the known cycle through 44 the parsed boundaries run $105\to111\to99\to105$, with lengths $5,2,5$ and weights $1,2,1$. The two five-step blocks raise the height and contribute zero to the excess, while the two-step descent contributes eight.

**Classification of the 44-cycle pattern with variable branches.** Suppose the entire forward itinerary of a positive integer can be partitioned into packets of one to twelve raw steps, each containing at least $5/12$ falls as a fraction of its length. Exactly the points on the cycles through 2 and 44 have this property. In particular one two-step descent followed each time by at most two neutral five-step blocks cannot continue indefinitely from any point of the orbit of 8. This permits arbitrary choices of rise branches and varying packet lengths.

For a packet of length $h$ the preceding affine estimate applies with $f\ge\lceil5h/12\rceil$. Its fixed-height upper bound $((4/3)^{h-f}-1)/(1-d)$ decreases with $f$; the twelve integer tests at $f=\lceil5h/12\rceil$ give the same maximum $3449871/7153$. Above 483 the shifted height contracts at least as fast as $2^{-(5/12-\alpha)h}$, so an infinite itinerary must eventually have a packet endpoint at most 483. All subsequent endpoints stay there. Make a directed edge from each $x\le483$ to $T^h(x)$ for every permitted packet, weighted by its raw length $h$. After removing the points on the two stated cycles the finite graph is acyclic and the longest path is exactly 64 raw steps, attained from 440. The checker constructs all edges and verifies these facts by topological recursion. Injectivity of $T$ precludes entry into either cycle from outside it. Conversely a lap of either cycle is a permitted packet. On the orbit of 8 this also bounds every finite such stretch from $x$ by $76+\log_2(\max(1,x-483))/(5/12-\alpha)$ raw steps, including the packet that first crosses the cutoff.

**Three or more neutral five-step blocks per two-step descent.** In the opposite direction, suppose a path can be written as infinitely many groups, each consisting of a two-step block of weight 2 followed by at least three five-step blocks of weight 1. Every positive integer realization would escape, although the excess $5W-N$ gains eight per group. Both conclusions permit arbitrary choices of rise branches and either ordering of the falls allowed in each five-step block.

Write $0$ for a fall and $1$ for either rise in this paragraph. The two-step mask is $01$, and the five-step masks are $00111$ and $01011$, as follows by checking the first attainment of the terminal score. For the first 17 steps of a group there are eight masks and seven falls. The affine formula is $(2^{27}x+c)/3^{17}$. For each mask, maximize $|c|$ by taking every rise with a plus sign. Starting at $c=0$, step $j$ (indexed from zero) sends $c$ to $2c$ for a fall or $4c+3^j$ for a plus rise. The maximum over the eight masks is $610150269$, less than $121(2^{27}-3^{17})$. Direct checking of $1\le x\le121$ finds no integer following even one of the eight masks. Thus $x>121$ and the endpoint $y$ satisfies

$$
y-121\ \ge\ (2^{27}/3^{17})(x-121),\qquad 2^{27}/3^{17}>1.
$$

Each extra neutral five-step block likewise increases the shifted height by a factor at least $256/243$: its absolute affine constant is bounded by $3^2(4^3-3^3)=333<121(256-243)$. The group endpoints consequently grow at least geometrically in the number of groups. The heights during a long group also tend to infinity, since the neutral endpoints increase and the intervening stretches have bounded length. At group boundaries both $5W-N$ and $5F(N)-2N$ increase, by eight and one respectively. Along an infinite concatenation the temporary variation within each neutral five-step block is bounded, so both proposed strict prefix tests would eventually fail even as the integer heights escaped.

Any finite number of these groups, with padding for the last 128-step window, can be realized at positive integer starts by the ternary residue-word property, including after a prescribed finite prefix of 8 at other starts. No single positive integer is shown to realize infinitely many groups. In particular, the actual orbit of 8 has not been placed in this class, nor have the five costs been controlled on arbitrarily long prefixes from 8. [Exact checker](../checks/perm_1932_weighted_clusters.py)

Counting the decreases of the same sliding minimum gives an escape criterion at the exact critical weight. The packet classification also extends to 146 steps, with an expanding example at 147. [Critical weight and packet classification](perm_1932_critical_weight.md)
