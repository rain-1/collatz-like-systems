# Round 8, lens "existence": statements and proofs

Notation. $T(3q)=2q$, $T(3q+1)=4q+1$, $T(3q+2)=4q+3$ on $\mathbb Z$. On rationals with
denominator prime to 6, $T(x)=2^{a_r}(x-r)/3+c_r$ with $r=x\bmod 3$, $(a,c)=((1,0),(2,1),(2,3))$.
Equivalently $T(x)=e+\lambda(x-e)$, where $e\in\{0,1,-1\}$ is the centre with $e\equiv x\pmod 3$
and $\lambda=2/3$ for $e=0$, $\lambda=4/3$ for $e=\pm1$.
For $D$ prime to 6, $T_D(p)=D\,T(p/D)$ is a permutation of $\mathbb Z$ (it is $T$ on
$\tfrac1D\mathbb Z$). A *3:2 map* is as in `../../round7/rigidity/rigidity_theorem.md`,
Definition 1: $R(3q+s)=2^{a_s}q+c_s$ on $\mathbb N_0$ with $(a_s)$ a permutation of $(1,2,2)$,
$0\le c_s<2^{a_s}$, target classes partitioning $\mathbb N_0$. There are exactly 12.

Labels: PROVED, EVIDENCE, OPEN. "Mod K" means: uses Konieczny, *An asymptotic version of
Cobham's theorem*, arXiv:2209.09588, Theorem B, through the rigidity Main Theorem of round 7
(statement checked there against the source; proof not checked by anyone here).

---------------------------------------------------------------------------------------------

## 1. Every 3:2-type sibling in the census is T on a lattice of rationals

*Revision after REFEREE1.* The first version of this section's title (and README outcome (1))
said "every sibling in the census". That was **wrong as worded**. The census lists eight
permutation systems: perm_1932 (CLS-038/039/040/050), perm_1932inv (CLS-041/042), perm_b
(CLS-043/044), perm_c (CLS-045), perm_d (CLS-046), perm_swap (CLS-047), flipT (CLS-054) and swT9
(CLS-055). Six of them are 3:2-type and reduce to $T$: perm_1932inv is $T^{-1}$, perm_b is
$T(x+1)-1$, perm_swap is $T_5$, perm_c is $T_5^{-1}$, and flipT is $T(x+3)-3$ (centres $-3,-2,-4$;
this one has the constant $-1$, so it lies outside Definition 1 but inside the Remark below).
Two are **not covered** by Theorem 1, Theorem 2, Corollary 2 or Proposition 3:
perm_d_s3 ($2q\mapsto5q$, $8q+r\mapsto5q+(r+1)/2$; a 2:5 map) and swT9_s8 ($\sigma\circ T$ with
$\sigma$ swapping the classes 9 and 10 mod 18). `check_revision.py`, section R1, verifies the six
identities and confirms that perm_d and swT9 are not of the form $f+D\,T^{\pm1}((x-f)/D)$ for
$|f|\le30$, $D\in\{1,5,7,11,13,35\}$. Proposition 3' in §3 treats these two separately.

Credit: the identities $S(5y)=5T(y)$ for perm_swap and $B(n)=T(n+1)-1$ for perm_b are not new.
They are proved in `../../results/perm_swap_s8.md` and `../../results/perm_b_s7.md`. What is new
in Theorem 1(b) is only the uniform statement for all 12 maps of Definition 1.

**Theorem 1 (PROVED).**
(a) $T(-n)=-T(n)$ for every integer $n$. So the action on negative integers is the action on
positive integers under $n\mapsto-n$; in particular $-8$ escapes iff $8$ does.
(b) Every one of the 12 3:2 maps has the form
$$R(x)=f+D\,T\!\left(\frac{x-f}{D}\right)\qquad(x\in\mathbb Z),$$
for an integer $f$ (the falling centre) and $D\in\{1,5,7\}$. Six maps have $D=1$, four have
$D=5$, two have $D=7$. perm_swap is $T_5$ itself ($f=0$); perm_b is $T(x+1)-1$.
(c) Hence an infinite orbit of any of the 12 maps is the same thing as an infinite $T$-orbit of
a rational number with denominator 1, 5 or 7, and $T_D$ for general $D$ is $T$ on rationals of
denominator dividing $D$. On $\tfrac1D\mathbb Z$ the sets $\{p/D:\gcd(p,D)=g\}$ are invariant
(the denominator of $T(x)$ equals that of $x$), and the part with $g=D$ is $T$ on $\mathbb Z$.

*Proof.* (a) For $n=3q$: $-n=3(-q)$, $T(-n)=-2q$. For $n=3q+1$: $-n=3(-q-1)+2$,
$T(-n)=4(-q-1)+3=-(4q+1)$. For $n=3q+2$: $-n=3(-q-1)+1$, $T(-n)=4(-q-1)+1=-(4q+3)$.

(b) Put $e_s=(3c_s-2^{a_s}s)/(3-2^{a_s})$, i.e. $e_s=3c_s-2s$ if $a_s=1$ and $e_s=4s-3c_s$ if
$a_s=2$. Then $e_s\equiv s\pmod 3$ and
$e_s+\tfrac{2^{a_s}}3(3q+s-e_s)=2^{a_s}q+\bigl(e_s(3-2^{a_s})+2^{a_s}s\bigr)/3=2^{a_s}q+c_s$.
So $R(x)=e_s+\lambda_s(x-e_s)$ for the centre $e_s\equiv x\pmod3$, with $\lambda_s=2^{a_s}/3$.
Running through the 12 choices (the table printed by `check_existence.py`, section A) gives
centre sets $\{f,f+D,f-D\}$ with $f$ the falling centre and $D\in\{1,5,7\}$: always symmetric
about the falling centre. Now let $y=(x-f)/D$ and let $y_c\in\{0,\pm1\}$ be the $T$-centre with
$y_c\equiv y\pmod 3$ (3-adically). Then $f+Dy_c\equiv x\pmod3$, so $f+Dy_c$ is the $R$-centre
of $x$; it is the falling one iff $y_c=0$. Therefore
$R(x)=(f+Dy_c)+\lambda(x-f-Dy_c)=f+D\bigl(y_c+\lambda(y-y_c)\bigr)=f+D\,T(y)$.
The checker verifies the identity for $|x|\le3000$ for all 12 maps, the two named maps
separately, and that the wrong scale ($T$ for perm_swap) fails.

(c) $T$ multiplies by $2^a/3$ and adds an integer, so it preserves the reduced denominator of
a rational prime to 6. $\square$

**Remark (general 3:2 permutations of $\mathbb Z$; PROVED, elementary).** Allowing any integer
constants $c_s$, a map $R(3q+s)=2^{a_s}q+c_s$ is a permutation of $\mathbb Z$ iff the centres
$e_f$ (falling), $e_{r_1},e_{r_2}$ (rising) are integers in distinct classes mod 3 with
$e_f\not\equiv e_{r_i}\pmod 2$ and $e_{r_1}\not\equiv e_{r_2}\pmod 4$; writing
$u=e_{r_1}-e_f$, $v=e_{r_2}-e_f$ this says $u,v$ are prime to 6 and $u+v\equiv0\pmod{12}$.
The symmetric ones ($v=-u$) are the translates of $T_{|u|}$. Asymmetric ones exist, e.g.
centres $\{0,1,11\}$: $x\mapsto 2x/3,\ (4x-1)/3,\ (4x-11)/3$. An affine conjugacy
$x\mapsto\alpha x+\beta$ maps centre sets to centre sets and preserves midpoints, so the
asymmetric maps are not affinely conjugate to any $T_D$. None of them is among the 12 census
maps. `asym_survey.py` gives EVIDENCE that they look like $T$ (small cycles, many seeds
without return).

## 2. Residue blocks for all 12 maps, and no automatic separator for any seed

For $m$ prime to 6 and a 3:2 map $R$, let $\psi_s(x)=2^{a_s}(x-s)3^{-1}+c_s$ on
$\mathbb Z/m$, and call *blocks* the connected components of the graph $x\sim\psi_s(x)$
(round 7, Lemma 6). Since each $\psi_s$ is a permutation of $\mathbb Z/m$, the blocks are the
orbits of the group $\Gamma$ generated by $\psi_0,\psi_1,\psi_2$.

**Theorem 2 (PROVED).** Let $R=f+D\,T((\cdot-f)/D)$ as in Theorem 1 and $g=\gcd(D,m)$. The
blocks mod $m$ are the sets $\{x:(x-f)\bmod g\in O\}$, $O$ an orbit of the multiplicative
group $H=\langle2,3\rangle\subseteq(\mathbb Z/g)^\*$ acting on $\mathbb Z/g$. Since $H$ is all
of $(\mathbb Z/5)^\*$ and of $(\mathbb Z/7)^\*$, there is one block if $D\nmid m$
(that is, $g=1$), and exactly two, $f+D\mathbb Z$ and its complement, if $D\mid m$.

*Proof.* Conjugating by $x\mapsto x-f$ we may take $f=0$; then $\psi$ for the three centres
$0,D,-D$ are $x\mapsto\tfrac23x$, $x\mapsto\tfrac43x-\tfrac D3$, $x\mapsto\tfrac43x+\tfrac D3$
(read mod $m$). $\psi_{-D}\circ\psi_D^{-1}$ is the translation by $2D/3$, whose multiples are
exactly $g\mathbb Z/m$ (2/3 is a unit). Conjugating a translation by a linear part
$\lambda\in\langle2/3,4/3\rangle=\langle2,3\rangle$ gives the translation by $\lambda\cdot2D/3$,
again in $g\mathbb Z/m$. Every generator is $x\mapsto\lambda x+t$ with $t\in g\mathbb Z/m$. So
$\Gamma=\{x\mapsto\lambda x+t:\lambda\in\langle2,3\rangle,\ t\in g\mathbb Z/m\}$, and its
orbit of $x$ is $\{y: y\equiv\lambda x\pmod g\text{ for some }\lambda\in H\}$. Finally
$2$ generates $(\mathbb Z/5)^\*$ and $3$ generates $(\mathbb Z/7)^\*$. $\square$

The checker compares a union-find computation of the blocks with this description for all 12
maps and all $m<400$ prime to 6, and checks that ignoring $g$ is detected (perm_swap mod 5).
*Revision after REFEREE1.* The first version said that this "turns round 7's Corollary 2 for
perm_swap from EVIDENCE into a proof". That is not new: `../../lhf/perm-swap-c/CLS-047.md`,
Theorem A (refereed), already proves for every modulus that the only closed unions of classes
for perm_swap are $\emptyset$, everything, $5\mathbb Z_{>0}$ and its complement. Theorem 2 is
new only for the other maps of Definition 1, and as a uniform statement.

**Corollary 2 (PROVED mod K).** For each of the 12 maps $R$ and each base $b=2^x3^y$, every
$b$-automatic $S\subseteq\mathbb N_0$ with $R(S)\subseteq S$ is $(P\setminus F_2)\cup F_1$
with $P\in\{\emptyset,\ \mathbb N_0,\ A,\ \mathbb N_0\setminus A\}$, $A=(f+D\mathbb Z)\cap\mathbb N_0$,
and $F_1\subseteq\mathbb N_0\setminus P$, $F_2\subseteq P$ finite unions of cycles (as in the
round 7 Main Theorem; the disjointness $F_1\cap F_2=\emptyset$ is used in the proof below).
Consequently no seed of any of the 12 maps has a
$2^x3^y$-automatic separator (a forward-closed automatic $S$ with $R(x)\in S$, $x\notin S$).

*Proof.* The first sentence is the round 7 Main Theorem with Lemma 6 and Theorem 2. Each
$P$ in the list satisfies $R(P)=P$ (it is a union of blocks; Lemma 6). If $x\notin S$ and
$R(x)\in S$: when $x\in P$, $x\in F_2$, a union of cycles, so $R(x)\in F_2$; but
$S\cap F_2=F_1\cap F_2=\emptyset$ because $F_1\subseteq\mathbb N_0\setminus P$ and $F_2\subseteq P$,
contradiction;
when $x\notin P$, $R(x)\notin P$, so $R(x)\in F_1$, a union of cycles, so $x\in F_1\subseteq S$,
contradiction. $\square$

## 3. What distinguishes the maps where an infinite orbit is provable

*Revision after REFEREE1.* The first version labelled this table "PROVED (each exclusion)" and
stated as fact that every proved infinite orbit uses one of three features. The referee marked
this a GAP: row 3 rested on an undefined "fact (P)", and the trichotomy is a survey statement.
Now: the table and the trichotomy are a **Remark (EVIDENCE: a survey of this repository and of
the literature I found, not a theorem)**. Rows 1 and 2 are backed by proved statements
(bijectivity; Propositions 3 and 3'). Row 3 is backed by Proposition P below, which is PROVED
modulo a quoted theorem (Mahler's S-unit theorem). Proposition P excludes the specific
mechanism of poly1932 (bounded cofactors); it does not exclude every argument "of Frobenius
type", and that phrase has no mathematical content.

**Remark (survey; EVIDENCE).** Every infinite orbit proved in this repository or in the
literature I found uses one of the three features below. The 3:2 maps, $T_D$ and the negative
integers lack the first two (proved) and the bounded-cofactor form of the third (Proposition P).

| example | proved infinite orbit by | feature | absent for 3:2 maps because |
|---|---|---|---|
| shiftT $J$, the four $F_t$ (`../../round2/downfrom5/shiftT_s8.md`) | a point with no preimage | not a bijection | Theorem 1: they are bijections |
| Simons' $P(2,6,5,3)$, $f(6n)=3n$, other classes of 12 onto classes of 15 (J. L. Simons, arXiv:2205.10582, §5.4; read in the source) | the non-multiples of 6 above 6 form a forward-invariant set on which $f$ increases | input modulus divisible by output modulus | Proposition 3 below (input modulus 3 and output moduli 2, 4 are coprime) |
| poly1932 (`../../round7/poly1932`) | runs of doubling length with bounded cofactors, Frobenius identities | characteristic 2 | Proposition P: an infinite integer (or $\tfrac1D\mathbb Z$) orbit has unbounded run cofactors (mod Mahler) |

**Proposition P (PROVED modulo Mahler's theorem, quoted from memory).** Write each run of a
$T$-orbit in the normal form (N): $n=c+3^km$ with $c\in\{0,1,-1\}$, $c\equiv n\pmod3$, $k\ge1$,
$3\nmid m$, so that $T^k(n)=c+2^{ak}m$ ($a=1$ for $c=0$, $a=2$ for $c=\pm1$), and consecutive runs
are linked by
$$2^{a_ik_i}m_i-3^{k_{i+1}}m_{i+1}=c_{i+1}-c_i\in\{\pm1,\pm2\}.\tag{L}$$
Fix $D\ge1$ prime to 6. If an orbit of $T$ in $\tfrac1D\mathbb Z$ has all its cofactors $m_i$
bounded in absolute value, then the orbit is finite. In particular every infinite integer orbit
(if one exists) has $\limsup_i|m_i|=\infty$; so the poly1932 mechanism, an infinite orbit built
from runs with bounded cofactors, is impossible over $\mathbb Z$ and over $\tfrac1D\mathbb Z$.

*Quoted theorem.* K. Mahler, *Zur Approximation algebraischer Zahlen. I*, Math. Ann. 107
(1933), 691–730: for a finite set $S$ of primes, the equation $u+v=1$ has only finitely many
solutions in $S$-units $u,v\in\mathbb Q$. (Quoted from memory; source not checked here. The
effective form follows from Baker's bounds for linear forms in logarithms; the referee's
wording "S-unit or Baker-type result" is the same fact.)

*Proof.* Multiply (L) by $D$: with $\mu_i=Dm_i\in\mathbb Z\setminus\{0\}$ and
$d=D(c_{i+1}-c_i)\neq0$, $2^{a_ik_i}\mu_i-3^{k_{i+1}}\mu_{i+1}=d$. Suppose $|m_i|\le B$ for all $i$.
Then $(\mu_i,\mu_{i+1},d,a_i)$ ranges over a finite set. For each such tuple put $u=2^{a_ik_i}\mu_i/d$
and $v=-3^{k_{i+1}}\mu_{i+1}/d$; these are $S$-units for $S=\{2,3\}\cup\{p:p\mid D\mu_i\mu_{i+1}\}$,
with $u+v=1$. By Mahler there are finitely many pairs $(u,v)$, and $u$ determines $k_i$ (since
$\mu_i,d$ are fixed). So the run lengths $k_i$ are bounded, say by $K$. (Every run is finite: for
$n\in\tfrac1D\mathbb Z$, $n\ne c$, the 3-adic valuation of $n-c$ is finite; the points $0,\pm1$ are
fixed and form their own orbits.) The orbit elements in run $i$ are
$T^j(n_i)=c_i+2^{a_ij}3^{k_i-j}m_i$, $0\le j\le k_i$, so they all satisfy $|x|\le1+4^KB$. A bounded
subset of $\tfrac1D\mathbb Z$ is finite, so the orbit is finite. $\square$

*Controls.* On the known cycles the statement is consistent: they are finite and have bounded
cofactors; it says nothing about which orbits are finite, only that infinite ones need growing
cofactors. It does not "prove" that 4 or 44 escapes. `check_revision.py`, section R4, verifies the
normal form and the link identity (L) run by run on the orbit of 8 (forward 20,000 steps) and on
the cycles through 4 and 44, with a mutation (wrong exponent $a$) that must fail, and reports the
growth of the record cofactors on the orbit of 8 (EVIDENCE: $\log_2|m_i|$ grows linearly, as
expected since $m$ is essentially the whole number).

*What (P) does not give.* An infinite orbit with unbounded cofactors is exactly what is
expected for 8; Proposition P excludes only the structured mechanism. It is not a step towards
deciding 8.

**Proposition 3 (PROVED).** Let $R$ be any 3:2 permutation of $\mathbb Z$ (any centres).
There is no nonempty $A=P\cap[N,\infty)$, $P$ a union of residue classes mod $M$, with
$R(A)\subseteq A$ and $R(x)>x$ for all $x\in A$.

*Proof.* Suppose $A$ exists; enlarge $N$ above all three centres (this keeps $A$ nonempty,
forward closed and increasing: iterates of points of $A$ increase). For $x>e_f$ the falling
branch gives $R(x)=e_f+\tfrac23(x-e_f)<x$, so $A$ lies in the two rising classes. Write
$M=3^jM'$ with $3\nmid M'$ and take $x\in A$. All $x+Mt$ ($t\ge0$) lie in $A$, so all their
iterates use rising branches. By induction on $i\le j$, $R^i(x+Mt)=R^i(x)+(4/3)^iMt$, because
for $i<j$ the added term is divisible by 3 and the branch is the same as for $R^i(x)$. At
$i=j$ the added term is $4^jM't$, which runs through all classes mod 3 as $t$ does. So some
$R^j(x+Mt)\in A$ lies in the falling class, a contradiction. $\square$

The proof uses only that the image of a rising branch, a class mod 4, meets every class
mod 3 (CRT). In Simons' example the image of the increasing branches, the non-multiples of 3
modulo 15, lies inside the non-multiples of 6 above the threshold. For the 12 maps,
Corollary 2 (mod K) removes even the monotonicity hypothesis: no ultimately periodic set
separates any seed.

**Proposition 3' (PROVED; added after REFEREE1).** The Simons mechanism is also absent for
the census permutations not of the shape of Proposition 3:
(a) for perm_d $D$ ($2q\mapsto5q$, $8q+r\mapsto5q+(r+1)/2$ on $\mathbb Z_{>0}$),
(b) for swT9 $Q=\sigma\circ T$, and
(c) for the inverse of any 3:2 permutation of $\mathbb Z$ (so perm_1932inv and perm_c):
there is no nonempty $A=P\cap[N,\infty)$, $P$ a union of classes mod some $M$, with
$R(A)\subseteq A$ and $R(x)>x$ on $A$.

*Proof of (a)* (self-contained, the same induction as Proposition 3 with the roles of 2 and 3
exchanged). On odd $x=8q+r$, $D(x)=5q+(r+1)/2=(5x-5r+4r+4)/8=(5x-r+4)/8<x$ once $x>1$; so $A$
lies in the even numbers. Write $M=2^jM'$ with $M'$ odd, take $x\in A$; all $x+Mt$ ($t\ge0$)
lie in $A$, hence are even, as are all their iterates. By induction, for $i\le j$,
$D^i(x+Mt)=D^i(x)+(5/2)^iMt$: for $i<j$ the added term $5^i2^{j-i}M't$ is even, so $D^i(x+Mt)$ and
$D^i(x)$ are both even and the branch $y\mapsto5y/2$ is the same. At $i=j$ the added term is
$5^jM't$, odd for odd $t$; then $D^j(x+Mt)$ is odd (as $D^j(x)$ is even), contradicting
$D^j(x+Mt)\in A$. $\square$ (The stronger statement, no forward-closed proper union of
classes at all, even above a threshold, is the refereed `../../lhf/perm-d/CLS-046.md`,
Theorem 1.)

*Proof of (b)* (from the refereed `../../advance/swT9-connect/theorem.md`). That theorem
proves: (F1) on each class $r$ mod 27, $Q(n)=(\alpha_rn+\beta_r)/3$ with $\alpha_r=2$ for
$3\mid r$ and $4$ otherwise, $\beta_r\in\{0,\pm1,-3,2,4\}$; (Lemma 1) for $K=3^bL$, $b\ge3$,
$3\nmid L$, the integers $n=\tilde x+Ks$ ($s\ge0$) of a class $x$ mod $K$ satisfy
$Q(n)=Q(\tilde x)+\alpha3^{b-1}Ls$, so the three residues mod $K$ congruent to
$Q(\tilde x)$ mod $3^{b-1}L$ are each hit by $Q(n)$ for infinitely many, arbitrarily large, $n$
in the class; (Theorem) the residue graph $G_K$ is strongly connected for every $K$.
Now suppose $A$ exists. Replace $M$ by $K=27M$ (so $b\ge3$); $P$ is still a union of classes
mod $K$. If a class $x$ mod $K$ lies in $P$, then every $n\equiv x$ with $n\ge N$ is in $A$, so
$Q(n)\in A\subseteq P$; by Lemma 1, applied to arbitrarily large $n$, every out-neighbour of
$x$ in $G_K$ is in $P$. So $P$ is closed under the edges of $G_K$ and nonempty, hence by strong
connectivity $P$ is everything and $A=[N,\infty)$. But $A$ contains multiples of 3 above
$\max(N,3)$, and on them $Q(n)\le 2n/3+1<n$ (F1), contradicting $Q>{\rm id}$ on $A$. $\square$

(c) *Inverses.* Proposition 3 is stated for maps of the shape $R(3q+s)=2^{a_s}q+c_s$, which
does not include perm_1932inv ($=T^{-1}$) and perm_c ($=T_5^{-1}$). The same conclusion holds for
$R^{-1}$, $R$ any 3:2 permutation of $\mathbb Z$. *Proof.* The rising branch of $R^{-1}$ is the
inverse of the falling branch of $R$, $y\mapsto e_f+\tfrac32(y-e_f)$, on its image, which is a
single class $\epsilon$ mod 2; the two falling branches $y\mapsto e+\tfrac34(y-e)$ live on the other
class mod 2 and decrease above the centres. So $A$ lies in the class $\epsilon$. Write $M=2^jM'$,
$M'$ odd. For $x\in A$, all $x+Mt$ ($t\ge0$) and their iterates lie in $A$; by induction
$R^{-i}(x+Mt)=R^{-i}(x)+(3/2)^iMt$ for $i\le j$ (for $i<j$ the difference $3^i2^{j-i}M't$ is even,
so both points are in class $\epsilon$ and use the same branch). At $i=j$ the difference
$3^jM't$ is odd for odd $t$, so $R^{-j}(x+Mt)$ is in the falling class, a contradiction. $\square$

So the Simons mechanism is excluded for all eight census permutations.

*Controls.* `check_revision.py`, section R2, re-verifies (F1) for $n\le10^5$, runs a
greatest-fixed-point trap search (unions of classes above 200, forward closed and increasing
inside a window) for perm_d with $M\le64$ and for swT9 with $M\in\{27,54,81,108,162,216\}$,
finds none, and finds the trap of Simons' $P(2,6,5,3)$ as the positive control.

**Conclusion for lens (1) (OPEN, with the reason).** No infinite orbit was proved for any
of the 12 maps, $T_D$, the negative integers, perm_d or swT9. By Theorem 1 the first three are
the single question "does $T$ have a non-periodic rational point with denominator 1, 5, 7, or
$D$". For all of them the first two mechanisms of the Remark are excluded (bijectivity,
Propositions 3 and 3'), and for the $T_D$ the bounded-cofactor mechanism is excluded by
Proposition P. For perm_d and swT9 no analogue of Proposition P is written here. (For swT9
the normal form (N) does not hold: $\sigma$ breaks the scaling about the centres.)

**A related remark (PROVED; it does not help).** A rational $x=p/D$ (reduced, $D$ prime to 6)
of exact period $L$ with $R$ rises satisfies $x(3^L-2^{L+R})=c_w$, so $D\mid 3^L-2^{L+R}$,
i.e. $(3/2)^L\equiv2^R\pmod D$. This restricts $L$ to multiples of the index of
$\langle 2\rangle$ in $\langle2,3\rangle\bmod D$ (for $D=7$: every period of a point with
denominator divisible by 7 is even, since $3\notin\langle2\rangle=\{1,2,4\}$ mod 7). It never
excludes all $L$: $L=\mathrm{ord}_D(3/2)\,\mathrm{ord}_D(2)$, $R=\mathrm{ord}_D(2)$ always solve it.
A rational with even denominator is not periodic but flows into the denominators prime to 6 in
finitely many steps (the power of 2 in the denominator drops by $a$ each step), so it gives no
infinite orbit either.

## 4. Counting: what "every integer is periodic" forces

Let $\mathcal U_J(N)=\bigcup_{j=0}^{J}T^j([1,N])$. Let $X_1,X_2,\dots$ be independent, each
$2/3$ or $4/3$ with probability $1/2$, $M_j=X_1\cdots X_j$ ($M_0=1$), and
$m_J=\mathbb E\max_{0\le j\le J}M_j$.

**Theorem M1 (PROVED).** For all $N,J\ge1$: $\bigl|\,|\mathcal U_J(N)|-N m_J\bigr|\le 4^J+2^{J-1}$.

*Proof.* $y\in\mathcal U_J(N)$ iff $y\ge1$ and $T^{-j}(y)\le N$ for some $j\le J$ (positive
integers have positive preimages). The inverse is $T^{-1}(y)=3y/2^a+\delta/2^a$ with
$a=1,\delta=0$ for $y$ even and $a=2,\delta=\pm1$ for $y$ odd, so $|T^{-1}(y)-3y/2^a|\le1/4$.
On a class $c\bmod4^J$ the first $J$ backward branches are fixed, $T^{-j}$ is increasing and
affine, $T^{-j}(y)=y/M_j(c)+\varepsilon_j(c)$ with $M_j(c)$ the product of the $j$ forward
slopes $2^a/3$ and $|\varepsilon_j|\le\tfrac14\sum_{k<j}(3/2)^k\le\tfrac12(3/2)^j$. So the
admissible $y\equiv c$ are those with $y\le Y_c=\max_j M_j(c)(N-\varepsilon_j(c))$, and
$|Y_c-N\max_jM_j(c)|\le\max_j(4/3)^j\tfrac12(3/2)^j=2^{J-1}$. Counting $y\equiv c$ in $[1,Y_c]$
gives $Y_c/4^J+\theta$, $|\theta|\le1$. Over a uniform class mod $4^J$ the backward branches
are independent with weights $1/2$ (even: forward slope $2/3$) and $1/4,1/4$ (odd: slope
$4/3$); this is the statement that the class $2^e$-adic cylinders have measure $2^{-e}$. So
$4^{-J}\sum_c\max_jM_j(c)=m_J$. Summing over $c$ gives the claim. $\square$

**Lemma M2 (PROVED).** $m_J\ge 1+\tfrac38\mu J-\tfrac32\sigma^2/\mu$, where
$\mu=\tfrac13\ln\tfrac{32}{27}=0.05663\ldots$ and $\sigma^2=\tfrac29(\ln2)^2=0.10677\ldots$;
so $m_J\ge0.0212J-1.83$. Also $m_J\le1+J\ln\tfrac43$.

*Proof.* $M_j$ is a positive martingale with mean 1 ($\tfrac12(\tfrac23+\tfrac43)=1$). Let $Q$
be the measure with $dQ/dP=M_J$ on the first $J$ coordinates; under $Q$ the $X_i$ are
independent with $Q(X=4/3)=2/3$, $Q(X=2/3)=1/3$, and $\ln X$ has mean $\mu$ and variance
$\sigma^2$. For $\lambda\ge1$ let $\tau$ be the first $j$ with $M_j\ge\lambda$; on
$\{\tau\le J\}$, $M_\tau<\tfrac43\lambda$. Since $1/M_j$ is a $Q$-martingale,
$P(\tau\le J)=\mathbb E_Q[1_{\tau\le J}/M_J]=\mathbb E_Q[1_{\tau\le J}/M_\tau]\ge
\tfrac3{4\lambda}Q(\tau\le J)\ge\tfrac3{4\lambda}Q(\ln M_J\ge\ln\lambda)$. With
$\ln\Lambda=\mu J/2$ and Chebyshev, $Q(\ln M_J<\ln\Lambda)\le4\sigma^2/(\mu^2J)$ for every
$\lambda\le\Lambda$. Hence
$m_J=\int_0^\infty P(\max_{j\le J}M_j\ge\lambda)\,d\lambda\ge1+\int_1^\Lambda\tfrac3{4\lambda}
(1-\tfrac{4\sigma^2}{\mu^2J})\,d\lambda$, which is the bound. The upper bound is Doob's
inequality $P(\max M_j\ge\lambda)\le1/\lambda$ and $\max M_j\le(4/3)^J$. $\square$

Numerically (EVIDENCE, exact Lindley recursion in floating point) $m_{100}=6.69$,
$m_{200}=11.69$, $m_{400}=21.65$: slope about $0.05\approx\mu$. The value $m_J$ is computed
exactly (rationals) for $J\le10$ and agrees with brute force; $|\mathcal U_J(N)|$ is counted
for $N=6\cdot10^4$ (quick) or $3\cdot10^5$ (full), $J\le8$, and lies within the bound of M1,
while the wrong limit $Nm_{J-1}$ is rejected.

**Corollary M3 (PROVED).** Take $J=\lfloor\log_2N/2.5\rfloor$. Then
$|\mathcal U_J(N)|\ge N(0.0084\log_2N-1.86)-N^{0.8}-N^{0.4}$. Consequently, *if every
positive integer is $T$-periodic*, the union $F_N$ of the cycles that meet $[1,N]$ satisfies
$$\sum_{C\cap[1,N]\ne\emptyset}|C|=|F_N|\ \ge\ 0.0084\,N\log_2N-2N\qquad(N\text{ large}).$$

*Proof.* $4^J\le N^{0.8}$, $2^J\le N^{0.4}$, and $0.0212(\log_2N/2.5-1)-1.83\ge0.0084\log_2N-1.86$.
Under the hypothesis $F_N\supseteq\mathcal U_J(N)$. $\square$

*Range where Corollary M3 says anything (revision after REFEREE1).* The bound
$0.0084N\log_2N-2N$ is positive only for $\log_2N>2/0.0084\approx238.1$, and it beats the
trivial bound $|F_N|\ge N$ only for $\log_2N>3/0.0084\approx357.1$, that is $N>2^{357}\approx10^{107}$.
So, as stated, Corollary M3 is a statement about astronomically large $N$. The loss comes from
Chebyshev in Lemma M2; with the numerical $m_J\approx1+0.05J$ (EVIDENCE) the corresponding
bound would be non-trivial already for moderate $N$, but that is not proved.

**Where the counting route stalls (OPEN).** Corollary M3 is a genuine constraint but no
contradiction: it is a lower bound on the total length of cycles, and a world of long cycles
satisfies it. A contradiction would need an upper bound on $|F_N|$ of order $o(N\log N)$, and
nothing proved bounds cycle lengths from above in terms of their small elements (the
two-logarithm bound runs the other way: the minimum of a cycle of length $L$ is at most
$CL^\kappa$; this is itself only sketched, in `../../round7/orbit8/README.md`, and not written out
anywhere in the repository). The deeper reason (HEURISTIC; the invariance computation is proved, the
conclusion drawn from it is not): the measure Haar $\times$ Lebesgue on $\mathbb Z_6\times\mathbb R_{>0}$ (6-adic
position, real height) is exactly invariant under $(z,h)\mapsto(Tz,\lambda(z)h)$ (a class of
Haar mass $1/3$ goes to one of mass $2^{-a}$ with heights scaled by $2^a/3$). This is the flux
balance at every depth simultaneously. Heuristically, then, a count of the form "how many
$n\le X$ do $W$" for a finite pattern $W$ cannot tell an all-periodic world from an escaping
one; this is a heuristic, not a theorem (no precise class of "finite-pattern statistics" is
defined, and none is proved blind). The
round-5/6 count-law machinery bounds survivors of contracting maps beyond the digit horizon;
here there is no contraction to exploit in either time direction (both drifts are positive).
Any proof must use integrality around a whole cycle (compare the $1/7$ integrality test in
`../../results/perm_1932_s8.md`), which no counting statement sees.

## 5. The orbits of 8, 14, 40, 64, 80, 82

These are the minima of the apparently distinct infinite orbits listed by Simons
(arXiv:2205.10582, §1.1, read in the source: "computational evidence (no proof)").

**Proposition 5a (PROVED, finite computation).** No two of the six orbits meet within
$\pm2{,}000{,}000$ steps of their seeds; hence if $b=T^k(a)$ for two of them, $|k|>4{,}000{,}000$.
None of the six returns to itself within $2{,}000{,}000$ steps in either direction (final heights
161,412 to 170,054 bits). [`orbitwin.c`, `check_existence.py --full`, section W; hashes mod
$2^{61}-1$; equal values have equal hashes, so an empty intersection of hash sets is a proof.]

**Proposition 5a' (PROVED, finite computation; added after REFEREE1).** The same holds with
$10^7$ in place of $2\cdot10^6$: the twelve windows $\{T^{\pm j}(s):0\le j\le10^7\}$,
$s\in\{8,14,40,64,80,82\}$, consist of $12\cdot10^7+6$ pairwise distinct integers. Hence if
$b=T^k(a)$ for two distinct seeds, or $T^k(a)=a$ with $k\ne0$, then $|k|>2\cdot10^7$. (If
$0<k\le2\cdot10^7$, split $k=j_1+j_2$ with $0\le j_1,j_2\le10^7$ and $j_1\ge1$; then
$T^{j_1}(a)=T^{-j_2}(b)$ is a coincidence between the forward window of $a$ and the backward window
of $b$, which for $b=a$ is not the shared seed because $j_1\ge1$.) [`orbitwin.c` compiled as
`scratch/orbitwin_r2`; `check_revision.py --full`, section R5: all hashes mod $2^{61}-1$ distinct,
first 3000 hashes of each window recomputed in Python; final heights 815,066 to 848,758 bits, in `runs/log_1e7.txt`.]

**Proposition 5b (PROVED mod K).** Let $a\ne b$ be positive integers with $b$ not on the forward
orbit of $a$. A $2^x3^y$-automatic $S$ with $T(S)\subseteq S$, $a\in S$, $b\notin S$ exists iff
$a$ or $b$ is periodic. So no automatic certificate can separate any two of the six orbits unless
it is a certificate of periodicity.

*Proof.* By Corollary 1 of round 7, $S$ is a finite union of cycles (then $a$ is periodic) or the
complement of one (then $b$ is periodic). Conversely the cycle of $a$, or the complement of the
cycle of $b$, is finite or cofinite, hence automatic. $\square$

**Proposition 5c (PROVED, from the repository's exact theorems).**
(i) If some 17-term window of the orbit of $n\in\{14,40,64,80,82\}$ misses the binary prefix
1110, then $n$ lies on the orbit of 8. (The exceptional windows outside the three small cycles all
start on the chain $38\to\dots\to27$, which is on the orbit of 8; `perm_1932_s8.md`, four-bit
theorem.)
(ii) If some 65-term window of the orbit of $n$ has a count of prefix 11 outside $\{26,27\}$, then
$n$ lies on the orbit of 8 (the exceptional starts are $1,2,3,62,4055$; 62 lies on the 12-cycle of
44, which does not contain $n$, and $T^{53}(4055)=8$).
(iii) If the orbit of $n$ takes a 5-smooth rise, $n$ lies on the orbit of 8 (the only 5-smooth
rises off the small cycles are $20\to27$).
So each of the five orbits must avoid three explicit "funnels" into the orbit of 8, and avoids them
for $\pm2\cdot10^6$ steps.

**Ledger of the 56 19-smooth rises (finite facts).** By Lehmer's Table A as used in
`../../checks/perm_1932_smooth_rises.py`, there are 56 rising inputs $x$ with $x\cdot T(x)$
19-smooth. Within $\pm2\cdot10^6$ steps: 5 lie on the small cycles, 11 on the orbit of 8
($8,10,11,13,20,34,38,68,91,182,650$, all within 69 steps), 11 on the orbit of 14
($14,16,19,25,26,49,56,88,289,380,385$), 4 on that of 40 ($100,110,128,169$), 2 on that of 64
($64,425$), 2 on that of 80 ($304,1444$), 1 on that of 82 ($2450$), and 20 on none of these six
windows (their orbit minima within $\pm20000$ steps include 136, 188, 242, 274, 280, 352, ...).
Each orbit holds only finitely many 19-smooth rises (Størmer), so these lists are invariants of
the orbits; two of the six orbits coincide iff one contains a smooth rise from the other's list.
This is a reformulation, not a separation. A separation (for example "14 is not on the orbit of
8") would need a non-automatic invariant (5b) and is OPEN.
