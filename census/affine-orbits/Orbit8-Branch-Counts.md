# How closely can branch counts detect a return to 8?

**A partial result for the 1932 Collatz permutation · 23 December 2026**

This is a computer-assisted bound on a difference of two counts. It does not prove that the orbit of 8 is infinite. Its main point is to separate a true return from other possible causes of cancellation in that difference. No claim of historical priority is intended.

## Statements

On the positive integers use $G(3q)=2q$, $G(3q+1)=4q+1$, $G(3q+2)=4q+3$. The inverse is $B(n)=3n/2$ for even $n$ and $B(n)=\lfloor(3n+2)/4\rfloor$ for odd $n$. Write $f_j=G^j(8)$ and $b_j=B^j(8)$, and define

$$D_k=\sum_{j=0}^{k-1}\left(\mathbf1_{3\nmid f_j}-\mathbf1_{2\nmid b_j}\right).$$

This is the count of odd values at times $1,\ldots,k$ minus the count at times $0,-1,\ldots,-k+1$, since $G(n)$ is odd iff $3\nmid n$.

**Theorem.** The following statements hold.

1. For $1\le k\le 2\cdot10^{12}$, either $G^k(8)=8$ and $D_k=0$, or $D_k>0$.
2. For $1\le k\le10^{20}$, if $D_k\le0$, then $G^{2k+j}(8)=8$ for some integer $j$ with $|j|\le18$ and $2k+j>0$. More precisely, if the least period is $L$, then $2k$ is within 18 of a positive multiple of $L$. In particular such a discrepancy certifies finiteness.
3. For any $k>343$ with no repeat among the $2k$ points at times $-k,\ldots,k-1$, put $K=2\cdot10^{12}$. With natural logarithms,

$$\boxed{\left|\ln\frac{f_kb_k}{64}-D_k\ln 2\right|
 < 1.112+0.058\max(0,\ln(k/K)).} \tag{1}$$

The upper limit on $k$ in parts 1 and 2 comes from the constants in part 3. No orbit of length $10^{20}$ was computed. For the background question see the Klamkin entry in [Lagarias's bibliography](https://websites.umich.edu/~lagarias/doc/3x%2B1bib.pdf).

## Reducing to a simple orbit segment

If 8 has least period $L$, then $D_{k+L}=D_k$ and $D_{L-k}=D_k$ for $0\le k\le L$. The first identity follows by summing over a period. The second follows by complementing the two arcs of length $k$ in a full period. Thus we can replace $k$ by the distance $r$ to the nearest multiple of $L$. For an infinite orbit use $r=k$. At $r=0$ we have a return. For $1\le r\le343$ direct integer calculation gives $D_r>0$.

For larger $r$ the segment from time $-r$ to time $r-1$ is simple, including when $2r=L$. Both endpoints $f_r,b_r$ are at least 14. Indeed 1, 2, 3, 4, 5, 6, 7, 9 belong to the three cycles with minima 1, 2 and 4. Every other positive number below 14 occurs within four iterates of 8 in one direction or the other.

If $D_r\le0$ and $r\le K$, (1) implies $f_rb_r<64e^{1.112}<196$, impossible. This proves part 1.

If $r\le 10^{20}$ then $\ln(r/K)<18$, so when $D_r\le0$,

$$f_rb_r<64e^{1.112+18(0.058)}<560=14\cdot40.$$

Both endpoints are therefore below 40. Every integer from 1 through 39 belongs to one of the three small cycles, the segment $G^i(8)$ for $-12\le i\le13$, or the following segment $G^i(14)$ for $-5\le i\le13$:

$$54,36,24,16,21,14,19,25,33,22,29,39,26,35,47,63,42,28,37.$$

The first two alternatives are impossible for either endpoint. Hence $f_r=G^a(14)$ and $b_r=G^b(14)$ with $|a-b|\le18$. Invertibility gives $G^{2r-a+b}(8)=8$. The exponent is positive. Since $2r\le L$ if there is a period, necessarily $|2r-L|\le18$ in this case. Undoing the reduction proves part 2, including the separate case $r=0$.

## Proof of (1)

Define $\sigma(n)$ on residues $0,1,2$ modulo 3 by $0,-1,+1$ and let

$$e(n)=\ln(1+\sigma(n)/(4n)).$$

The multiplicative part of a step is $2/3$ or $4/3$. Summing logs forward on the first arc and subtracting them on the other gives the exact identity

$$\ln(f_k b_k/64)-D_k\ln2=\sum_n s(n)e(n),$$

where $s=+1$ at times $0,\ldots,k-1$, $s=-1$ at times $-k,\ldots,-1$, and $s=0$ elsewhere. Endpoints at times $k$ and $-k$ can coincide. The labels of the $2k$ included points are unambiguous. Replace $e(n)$ by $h(n)=\sigma(n)/(4n)$. Since all the points are distinct and at least 8, the total absolute error is at most

$$\sum_{n\ge8}\frac1{4n(4n-1)}
\le \frac{2}{31}\sum_{n\ge8}\frac1{n^2}
\le\frac{2}{217}<0.00922.$$

We estimate the signed linear sum below and above $M=10^9$ separately.

### A. Cancellation below the cutoff

Restrict the permutation graph to $[1,M]$. Each component is a path or a cycle. The paths start precisely at the even integers greater than $2M/3$. Enumerating each such path to its first exit visits every path once. The excluded cycles cannot meet our orbit, since the path containing 8 exits.

The signed weight $s$ changes only at 8, $f_k$ and $b_k$. Split the central path at 8. Its vertices have time indices $-343$ through $320$. Because $k>343$ and the segment is simple, neither endpoint cuts this path. All other paths have at most two cuts altogether, with the sum of absolute jumps bounded by two, including a possible double jump at a shared endpoint. On a path with vertex weights $h_i$, partial sums $U_i=\sum_{j\le i}h_j$ and signs $s_i$, summation by parts gives

$$\sum_{i=1}^{m}s_i h_i=s_m U_m+\sum_{i=1}^{m-1}(s_i-s_{i+1})U_i.$$

The verifier rounds each $h_i$ toward zero in units of $10^{-16}$. Its results are

| Quantity | Certified value in these units |
|---|---:|
| Sum of absolute complete path sums, central path split at 8 | 5,037,534,641,603,880 |
| Maximum absolute prefix on any noncentral path | 434,983,487,905,143 |
| Vertices visited, in ordinary counts | 999,999,980 |

Since the rounding error on the signed sum is at most $10^{-7}$, adding the full sums, twice the prefix maximum, and the previous log-linearisation error gives a bound **below 0.601**. This already accounts for the linearisation error on both sides of the cutoff.

### B. Averaging the large terms over eleven steps

Put $H(n)=h(n)\mathbf1_{n>M}$, $d=11$, and $A(n)=d^{-1}\sum_{i=0}^{d-1} H(G^i n)$. The total variation of $s$ along the permutation is at most four, so shifting it by $i$ positions changes its $\ell^1$ norm of the difference by at most $4i$. Since $\|H\|_\infty\le1/(4M)$, replacing $H$ by $A$ in the signed sum costs at most $5/M$.

Every length-$d$ residue word occurs on exactly one residue class modulo $q=3^d$. Indeed changing a start by $3^i$ keeps the first $i$ choices unchanged and changes the next state by a power of two, invertible modulo three. On one such class, write $x_i=G^i(n)=(n+u_i)/r_i$. Start with $r_0=1,u_0=0$. A zero residue multiplies $r_i$ by $3/2$, and a nonzero residue multiplies it by $3/4$. The offsets satisfy $u_{i+1}=u_i+\sigma(x_i)r_i/4$. For $0\le i<11$ we have $1/18<r_i<58$ and $|u_i|<29$.

Approximate $A(n)$ by

$$J(n)=\frac{1}{4dn}\sum_{i=0}^{d-1}\sigma(x_i)r_i\,\mathbf1_{n>Mr_i}.$$

First keep the exact indicator and replace $1/x_i$ by $r_i/n$. At active points $n>x_i/19$, giving an error at most $29\cdot19/(4x_i^2)$ including the factor $1/4$. Since $G^i$ is injective, summing over the active points costs at most $29\cdot19/(4M)$ after averaging. Next a changed indicator requires $|n-Mr_i|\le29$. Each word class has at most one such integer per $i$, and its contribution before averaging is below $1/(3M)$. This costs at most $q/(3M)$.

For $t>0$, any set of $2k$ starts satisfies

$$\sum_{s(n)\ne0}|J(n)|\le 2kt/M+\sum_{n\ge1}(|J(n)|-t/M)_+.$$

Here $(v)_+=\max(v,0)$. For a word $w$ define

$$a_w(y)=\frac{1}{4d}\left|\sum_{i:r_i<y}\sigma_i r_i\right|,\qquad
I(t)=\frac1q\sum_w\int_0^\infty(a_w(y)/y-t)_+\,dy.$$

The last discrete sum is at most $I(t)+q/(4M)$. To see this, on each residue class compare each sampled value to the mean over the preceding interval of length $q$, extending the function by zero to the left of zero. It decreases between jumps. The total upward variation per class is at most $d/(4dM)$ because the size of the new term at $n=Mr_i$ is $1/(4dM)$. The intervals used for one class have disjoint interiors, and scaling $n=My$ gives the stated integral. All averaging, approximation and sampling errors in part B together are below $0.001$.

### C. The finite integral bound and the all-scale extension

Set $t_0=3/100000$. Enumerating the $177147$ words gives

$$I(t_0)\le0.386983512<0.387,\qquad
\frac1q\sum_w a_w(\infty)\le0.057646515<0.058.$$

These are integer upper bounds. On each interval of constant $a$, cut the upper endpoint down to $a/t_0$. An interval $[l,h]$ with $h>l$ contributes $a\ln(h/l)-t_0(h-l)$. The program represents $r_i$ in units of $4^{-10}$ and rounds logarithms up. After removing powers of two using $\ln2<0.693148$, it uses

$$\ln z\le 2v+\tfrac34v^3,\qquad v=(z-1)/(z+1),\quad 1\le z\le2.$$

This follows by bounding the tail of the series for $2\operatorname{atanh}(v)$ by $2v^3/[3(1-v^2)]$.

Take $t=t_0\min(1,K/k)$, making $2kt/M\le0.12$. For $0<y<58$ the increase of $I$ relative to $t_0$ is at most $58t_0=0.00174$. Beyond 58 each $a_w$ is constant. The increase there is at most $a_w(\infty)\ln(t_0/t)$, obtained by integrating the difference of the two clipped functions with this constant coefficient over the entire positive half-line. The difference is integrable at zero.

Combining the bounds yields

$$0.601+0.001+0.12+0.387+0.00174+0.058\ln(t_0/t)
<1.112+0.058\max(0,\ln(k/K)).$$

This proves (1).

## What is left

An actual return makes the signed arcs cancel over a whole period. None of the estimates above rules out that case. Even the small known cycle $4,5,7,9,6,4$ has strictly positive discrepancy at every proper positive time before its return. Thus the finite-range result cannot be extended to an infinitude proof just by checking proper subarcs.

The all-scale bound does give a sparsity consequence. On an infinite orbit, at any $343<k\le N$ with $D_k\le0$, at least one endpoint is below $14\max(1,N/K)^{0.029}$. Each integer can appear at most once among all the positive and negative time endpoints. Hence the number of such indices is at most $14\max(1,N/K)^{0.029}$. This is a consequence under the infinitude hypothesis, not a way of establishing it.

## Reproduction

Compile the companion source on a 64-bit Linux system with GCC and Boost headers. Assertions must remain enabled.

~~~sh
g++ -std=c++17 -O3 -fsanitize=undefined -fno-sanitize-recover=all Orbit8-Certificate.cpp -o check8
./check8
~~~

The source performs the short checks, enumerates all eleven-letter words and all paths below the cutoff, and verifies the scalar exponential comparisons using rational power series. It does not independently verify the analytic argument above. This is a research note, not a proof checked in a proof assistant.

