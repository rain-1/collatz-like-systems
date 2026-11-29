# Automatic forward-closed sets of 3:2 permutations in bases 2^x 3^y

**Main result (PROVED, using one external theorem, Konieczny's Theorem B, whose
statement I checked against the source).** Let $b=2^x3^y$ with $x+y\ge1$, so
$b\in\{2,3,4,6,8,9,12,16,18,24,27,\dots\}$. If $S\subseteq\mathbb N_0$ is
recognised by a finite automaton reading base-$b$ digits and $G(S)\subseteq S$,
where $G$ is Collatz's 1932 permutation, then $S$ is a finite union of
$G$-cycles or the complement of one. In particular no such automaton separates
$11=G(8)$ from $8$, at any number of states, reading the digits in either
order.

This extends two notes in the repository written earlier in the project (the
"codex" notes): `output/pdf/binary_invariant_classification.pdf` proved the same
statement for $b=2$, and `output/tex/smooth_base_invariants.tex` proved for
$b=2^x3^y$ that one of $S$ and its complement has density zero, leaving open
whether the thin side is finite (its Remark "Why exactness is missing"). The new
ingredient here is **Lemma 7 and Lemma 8**: the limiting significands of any
infinite forward- or backward-closed set fill a set of positive Lebesgue measure
in base $2^x3^y$, and an automatic set with that property has positive upper
density. For bases $3^y$ the codex note only said that "the mirror argument
should apply"; the proof below covers them.

The proof uses only the following features of $G$. So I state it for the class
of maps defined next, which also contains the census maps perm_swap and perm_b.

Throughout, $\mathbb N_0=\{0,1,2,\dots\}$. A census set of positive integers is
regarded as a subset of $\mathbb N_0$. All three maps fix $0$, so this changes
nothing.

---------------------------------------------------------------------------

## 0. Definitions and the statement

**Definition 1 (3:2 map).** A *3:2 map* is a map $R:\mathbb N_0\to\mathbb N_0$
of the form
$$
R(3q+s)=2^{a_s}q+c_s\qquad(s\in\{0,1,2\},\ q\ge0),
$$
where $(a_0,a_1,a_2)$ is a permutation of $(1,2,2)$, $0\le c_s<2^{a_s}$, and the
three classes $c_s \bmod 2^{a_s}$ partition $\mathbb N_0$. Such an $R$ is a
bijection whose inverse is $R^{-1}(2^{a_s}m+c_s)=3m+s$.

| map | $R(3q),R(3q+1),R(3q+2)$ | $(a_s,c_s)$ |
|---|---|---|
| $G$ (perm_1932) | $2q,\ 4q+1,\ 4q+3$ | $(1,0),(2,1),(2,3)$ |
| SW (perm_swap) | $2q,\ 4q+3,\ 4q+1$ | $(1,0),(2,3),(2,1)$ |
| B (perm_b) | $4q,\ 4q+2,\ 2q+1$ | $(2,0),(2,2),(1,1)$ |

These descriptions are checked exactly by `check_cylinders.py` (check 1).

A set $S$ is *forward closed* if $R(S)\subseteq S$. Since $R$ is a bijection,
$S$ is forward closed iff $\mathbb N_0\setminus S$ is closed under $R^{-1}$.

**Automatic sets.** $S\subseteq\mathbb N_0$ is *$b$-automatic* if the language
of canonical base-$b$ expansions of its members is regular. The following
standard facts are quoted from memory (Allouche and Shallit, *Automatic
Sequences*, CUP 2003, Chapters 5 and 6). (i) Reading most- or least-significant
digit first gives the same class, because regular languages are closed under
reversal. (ii) A least-significant-first automaton may be taken insensitive to
appended high zeros. (iii) $b$-automatic and $b^j$-automatic are the same
property. (iv) $f:\mathbb N_0\to\Omega$ is $b$-automatic iff its $b$-kernel
$\{n\mapsto f(b^\alpha n+r):\alpha\ge0,\ 0\le r<b^\alpha\}$ is finite.
(v) Closure under Boolean operations, and under images and preimages of maps
whose graph is first-order definable in $\langle\mathbb N_0,+\rangle$. This is
the Büchi–Bruyère theorem; see Bruyère, Hansel, Michaux and Villemaire, *Logic
and p-recognizable sets of integers*, Bull. Belg. Math. Soc. 1 (1994), quoted
from memory. The graph of a 3:2 map is so definable:
$y=R(n)\iff\bigvee_s\exists q\,(n=3q+s\wedge y=2^{a_s}q+c_s)$. Hence if $S$ is
$b$-automatic so are $R(S)$, $R^{-1}(S)$ and the entry set $D$ below, **in every
base $b$**.

**Main Theorem (PROVED modulo Konieczny's Theorem B).** Let $R$ be a 3:2 map and
$b=2^x3^y$ with $x+y\ge1$. Let $S\subseteq\mathbb N_0$ be $b$-automatic with
$R(S)\subseteq S$. Then there are $m\ge1$ with $\gcd(m,6)=1$, a union $P$ of
residue classes mod $m$ with $R(P)=P$, and two finite unions of $R$-cycles
$F_1\subseteq\mathbb N_0\setminus P$ and $F_2\subseteq P$, such that
$$
S=(P\setminus F_2)\cup F_1 .
$$
Here $P$ is a union of blocks of the residue graph mod $m$ (Lemma 6).

**Corollary 1 (PROVED).** For $R=G$ and $R=B$ the only possibilities are
$P=\emptyset$ or $P=\mathbb N_0$. So every $2^x3^y$-automatic forward-closed set
is a finite union of cycles or the complement of one, and $R(S)=S$. Hence:

* no $2^x3^y$-automatic set $S$ has $G(S)\subseteq S$, $11\in S$, $8\notin S$.
  If $S$ is a finite union of cycles containing 11, the cycle through 11 contains
  8. If $S$ is the complement of a finite union $U$ of cycles with $8\in U$, then
  $11\in U$.
* the same holds for every seed under $G$ and under $B$. Under $B$ this includes
  the census's open seed 7 of perm_b_s7.
* (F3 of the task, re-proved) no ultimately periodic set is a separator, since
  ultimately periodic sets are automatic in every base.

**Corollary 2 (partly EVIDENCE).** For SW the residue graph mod $m$ is connected
whenever $5\nmid m$ (PROVED, Lemma 6). For $m\le400$ with $5\mid m$ it has
exactly two blocks, $5\mathbb Z/m$ and the rest (EVIDENCE, check 4). If that
holds for all $m$, every automatic SW-forward-closed set is a finite modification
by cycles of $\emptyset$, $5\mathbb N_0$, $\mathbb N_0\setminus5\mathbb N_0$ or
$\mathbb N_0$.

The proof has four steps. Step 1: the entry set has density zero, in every base
(Theorem D). Step 2: base change and Konieczny give $1_S\simeq$ a periodic
invariant sequence. Step 3: invariant periodic sequences (Lemma 6). Step 4:
exactness (Lemmas 7 and 8).

---------------------------------------------------------------------------

## 1. Structure lemmas

**Lemma 0 (PROVED).** Let $R$ be a bijection of $\mathbb N_0$ and $F$ finite with
$R(F)\subseteq F$ or $R^{-1}(F)\subseteq F$. Then $R(F)=F$ and $F$ is a union of
cycles.
*Proof.* An injective self-map of a finite set is a bijection of it, so every
point of $F$ has a finite orbit inside $F$. $\square$

**Lemma 1 (entry set; PROVED).** Let $R$ be a bijection, $R(S)\subseteq S$,
$f=1_S$, and $D=\{n\notin S: R(n)\in S\}$. Then $f\circ R-f=1_D\ge0$, $f$ is
nondecreasing along every orbit, $D$ meets every orbit at most once and no cycle,
and the sets $R^j(D)$, $j\ge0$, are pairwise disjoint.
*Proof.* $f(R n)\ge f(n)$ because $S$ is forward closed, with strict inequality
exactly on $D$. On a cycle a nondecreasing $\{0,1\}$-valued function is
constant. Along a bi-infinite orbit, $f$ is a step function with at most one
step, and that step is the unique point of $D$. If
$R^i(d)=R^j(d')$ with $i<j$ and $d,d'\in D$, then $d=R^{j-i}(d')$ lies on the
orbit of $d'$, so $d=d'$ and $d$ is periodic, which is impossible. $\square$

**Lemma 2 (forward cylinders; PROVED).** Let $R$ be a 3:2 map and $k\ge0$. For
each $0\le r<3^k$ there are $e(r)\in[k,2k]$ and $0\le\beta(r)<2^{e(r)}$ with
$$
R^k(3^kq+r)=2^{e(r)}q+\beta(r)\qquad(q\ge0).
$$
The $3^k$ image classes $\beta(r)\bmod 2^{e(r)}$ partition $\mathbb N_0$. For
$k\ge k_0$ and $0\le r_0<3^{k_0}$,
$$
\sum_{0\le r<3^k,\ r\equiv r_0\ (3^{k_0})}2^{-e(r)}=2^{-e(r_0)}. \tag{W}
$$
*Proof.* Induction on $k$. The case $k=0$ is $e=\beta=0$. Given the formula at
level $k$, write $q=3q'+d$ with $d\in\{0,1,2\}$. Then
$2^e(3q'+d)+\beta=3(2^eq'+t)+s$, where $2^ed+\beta=3t+s$, $0\le s<3$. Since
$2^e$ is a unit mod 3, the three values of $d$ give the three values of $s$ once
each. Also $t<2^e$ because $2^ed+\beta<3\cdot2^e$. Applying $R$ gives
$2^{e+a_s}q'+(2^{a_s}t+c_s)$ with $2^{a_s}t+c_s<2^{a_s}(t+1)\le2^{e+a_s}$. The
partition property passes from level $k$ to $k+1$: inside the image class of
$r$, the three subclasses are the images of the three branch classes, which
partition $\mathbb N_0$ under $Q\mapsto 3Q+s$, and $R$ is a bijection. The
exponents grow by $\{1,2,2\}$, so the weights split as
$2^{-e}=2^{-e-1}+2^{-e-2}+2^{-e-2}$. Iterating gives (W). $\square$

**Lemma 2′ (backward cylinders; PROVED).** For each $i\ge0$, $\mathbb N_0$ is
partitioned into classes $\beta\bmod2^\ell$, $i\le\ell\le2i$, on which
$R^{-i}(2^\ell m+\beta)=3^im+\rho$ with $0\le\rho<3^i$.
*Proof.* This is the mirror induction. Given $R^{-i}(2^\ell m+\beta)=3^im+\rho$,
the next inverse branch of $3^im+\rho$ is read from its residue mod 2, or mod 4
when the parity does not decide it. Since $3^i$ is odd, this residue is decided
by $m\bmod2$ or $m\bmod4$, which refines the class by 1 or 2 bits. The bound
$\rho<3^i$ follows as in Lemma 2. $\square$

`check_cylinders.py` (checks 2 and 3) rebuilds both families by exactly this
induction for $k,i\le9$. It cross-checks them against direct iteration and
verifies (W) with exact fractions. These are the task's facts (F1) and (F2).
The images are exactly the classes $\beta\bmod2^e$ with $\beta<2^e$, so no
shift is needed.

---------------------------------------------------------------------------

## 2. Theorem D: the entry set has density zero, in every base

Notation: $\bar d$ is upper natural density.
$\delta(A)=\liminf_{X\to\infty}\frac1{\log X}\sum_{n\in A,1\le n\le X}\frac1n$ is
lower logarithmic density. Then $\delta\le1$, $\delta$ is superadditive on
disjoint sets, and $\delta(\{an+c:n\in A\})=\delta(A)/a$ for integers $a\ge1$,
$c\ge0$. The last holds because $\frac1{an+c}=\frac1{an}+O(n^{-2})$ and
$\log(X/a)\sim\log X$.

**Theorem D (PROVED).** Let $R$ be a 3:2 map, $b\ge2$ **any** base, and $S$
$b$-automatic and forward closed. Then the entry set $D$ has natural density
zero. Equivalently $f\circ R\simeq f$, where $g\simeq h$ means
$\bar d\{n:g(n)\ne h(n)\}=0$.

The two density lemmas below are the ones in the codex notes. I rewrite their
proofs in full.

**Lemma 3a (PROVED).** If $A$ is $b$-automatic and $\bar d(A)>0$, then
$\delta(A)>0$.
*Proof.* Take a complete most-significant-first DFA. Feed it a uniformly random
nonzero leading digit followed by independent uniform digits. This gives a finite
Markov chain on the states. With probability tending to 1 it has entered a
closed irreducible class after $L$ steps. If no reachable closed class contained
an accepting state, the fraction $p_L$ of accepted canonical words of length $L$
would tend to 0. Then $|A\cap[0,X)|=o(X)$, because the counts at lengths at most
$\log_bX$ add up to $o(X)$. So some canonical prefix of value $P\ge1$ leads to
an accepting state $t$ in a closed irreducible class $C$ with stationary law
$\pi$, $\pi(t)>0$. The Cesàro averages of $\Pr(\text{at }t\text{ after }L\text{
more digits})$ tend to $\pi(t)$. The $b^L$ extensions of $P$ by $L$ digits lie in
$[Pb^L,(P+1)b^L)$, so the accepted ones contribute at least that probability
divided by $P+1$ to the harmonic sum. Summing over $L\le\log_bX-O(1)$ gives
$\delta(A)\ge\pi(t)/((P+1)\ln b)$. $\square$

**Lemma 3b (case $3\mid b$; PROVED).** Let $3\mid b$, $A$ $b$-automatic,
$\bar d(A)>0$. There are $k_0$, $w_0<b^{k_0}$ and $c>0$ with
$\delta(A\cap(w+b^k\mathbb N_0))\ge c\,b^{-k}$ for all $k\ge k_0$ and all
$w\equiv w_0\pmod{b^{k_0}}$.
*Proof.* Take a least-significant-first DFA, insensitive to high zeros. For a
state $s$ let $L_s$ be the set of $m$ accepted when the digits of $m$ are read
starting from $s$. If the low $k$ digits $w$ lead to $s(w)$, then
$A\cap(w+b^k\mathbb N_0)=w+b^kL_{s(w)}$. Call $s$ fat if $\bar d(L_s)>0$. Within a
closed strongly connected class either all states are fat or none is, since a
path $u$ from $s'$ to $s$ gives $L_{s'}\supseteq[u]+b^{|u|}L_s$. Now
$\bar d(A)\le\sum_{|w|=k}b^{-k}\bar d(L_{s(w)})$ by subadditivity. If no
reachable closed class were fat, the right side would be at most the probability
that $k$ random digits have not yet reached a closed class, which tends to 0. So
some $w_0$ of length $k_0$ leads into a fat closed class $C$. Every extension
stays in $C$, and $c=\min_{s\in C}\delta(L_s)>0$ by Lemma 3a, since each $L_s$ is
$b$-automatic. Finally $\delta(w+b^kL_s)=b^{-k}\delta(L_s)$. $\square$

**Lemma 3c (case $3\nmid b$; PROVED).** Let $3\nmid b$, $A$ $b$-automatic,
$\bar d(A)>0$. There are $P\ge1$, $a\ge0$ and $c>0$ with
$\delta(A\cap(r+3^k\mathbb N_0))\ge c\,3^{-k}$ for all $k\ge a$ and
$r\equiv P\pmod{3^a}$.
*Proof.* As in Lemma 3a, get a canonical prefix of value $P$ reaching an
accepting state $t$ of a closed irreducible class $C$ (most significant digit
first). For $L$ with $b^L>|C|$, two distinct words of length $L$ from $t$ end at
the same state. Appending a path back to $t$ gives distinct loops $u,v$ at $t$
of equal length $\ell$, hence $[u]\ne[v]$. Put $a=v_3([u]-[v])$. For $k\ge a$ let
$M=3^k$ and lift the chain to $C\times\mathbb Z/M$: digit $d$ sends $(s,x)$ to
$(\delta(s,d),bx+d)$. Each digit permutes the second coordinate because
$3\nmid b$. A word $w$ acts there by $\varphi_w(x)=b^{|w|}x+[w]$. Let $N$ be the
order of the permutation $\varphi_v$. The loop $v^{N-1}u$ at $t$ acts by
$\varphi_u\varphi_v^{-1}$, the translation by $[u]-[v]$. Its powers reach every
translation by a multiple of $3^a$ modulo $3^k$, because $[u]-[v]=3^a\cdot$(unit
mod 3). Hence from $(t,P\bmod M)$ every $(t,r)$ with $r\equiv P\ (3^a)$ is
reachable. The measure $\pi(s)/M$ is stationary for the lift: each $(s',x')$ has,
for each pair $(s,d)$ with $\delta(s,d)=s'$, exactly one predecessor $x$. A finite
chain with a fully supported stationary law has no transient states. So the
class $\Gamma$ of $(t,P\bmod M)$ is closed, and its stationary law gives every
member $(t,r)$ mass at least $\pi(t)/M$. The integers formed by the prefix $P$
and $L$ further digits ending at $(t,r)$ lie in $A$, are $\equiv r\pmod M$, and
lie in $[Pb^L,(P+1)b^L)$. Summing harmonic contributions as in Lemma 3a gives
$c=\pi(t)/((P+1)\ln b)$. $\square$

**Proof of Theorem D.** Suppose $\bar d(D)>0$. $D$ is $b$-automatic (§0 (v)).

*Case $3\mid b$.* Write $b=3^yw$ with $3\nmid w$ and $y\ge1$, and take
$k_0,w_0,c$ from Lemma 3b. For $k\ge k_0$ put $K=yk$. Fix a class $r$ mod $3^K$
with $r\equiv w_0\pmod{3^{yk_0}}$. By the Chinese remainder theorem it contains
exactly $w^{k-k_0}$ classes mod $b^k$ that are $\equiv w_0\pmod{b^{k_0}}$. By
superadditivity, $\delta(D\cap(r+3^K\mathbb N_0))\ge w^{k-k_0}c\,b^{-k}=c'3^{-K}$
with $c'=cw^{-k_0}$. By Lemma 2, $R^K$ maps $r+3^Kq$ to $2^{e(r)}q+\beta(r)$. By
the scaling rule, the image of this part of $D$ has $\delta\ge c'2^{-e(r)}$.
These images are disjoint for different $r$ ($R$ is injective). Summing over $r$
with (W),
$$
\delta(R^{K}(D))\ \ge\ c'\,2^{-e(r_0)}\qquad(K=yk,\ k\ge k_0),
$$
where $r_0=w_0\bmod3^{yk_0}$. The bound does not depend on $k$.

*Case $3\nmid b$.* Take $P,a,c$ from Lemma 3c. For $K\ge a$ the same computation
over the classes $r\equiv P\pmod{3^a}$ mod $3^K$ gives
$\delta(R^K(D))\ge c\,2^{-e(P\bmod3^a)}$.

In both cases infinitely many of the pairwise disjoint sets $R^K(D)$ (Lemma 1)
have $\delta$ bounded below by the same positive constant. Superadditivity then
makes $\delta$ of their union exceed 1, a contradiction. $\square$

*Sanity checks.* (a) For a union $U$ of the known cycles, $D=\emptyset$ (check
5). (b) Identity (W) is exactly what fails for the neighbouring maps that do have
separators (§6). For swT9_15 the known separator's entry set has density $5/36$,
and the density of $Q^K(D)$ decreases with $K$. For $G$ the density of $G^K(C)$
is constant on 3-adic classes $C$ (`check_neighbours.py`).

---------------------------------------------------------------------------

## 3. Base change and Konieczny's theorem

**External theorem (Konieczny, *An asymptotic version of Cobham's theorem*,
arXiv:2209.09588. I read the statement in the arXiv PDF downloaded during this
work).** "Definition 1.1. Let $k\in\mathbb N$, $k\ge2$, and let
$f:\mathbb N_0\to\Omega$ be a sequence taking values in a finite set $\Omega$.
Then $f$ is asymptotically $k$-automatic if and only if
$|\mathcal N_k(f)/\simeq|<\infty$." Here $\mathcal N_k(f)$ is the $k$-kernel, and
$f\simeq g$ means $f(n)=g(n)$ for all $n$ outside a set of natural density
zero. "Theorem B. Let $\Omega$ be a finite set, let $k,l\ge2$ be
multiplicatively independent integers and let $f:\mathbb N_0\to\Omega$ be a
sequence. Suppose that $f$ is $k$-automatic and asymptotically $l$-automatic.
Then $f$ is asymptotically equal to a periodic sequence."

Two facts about $\simeq$ are used repeatedly (PROVED). (a) If $g\simeq h$ then
$q\mapsto g(Mq+B)\simeq q\mapsto h(Mq+B)$: the exceptional set in $q$ has upper
density at most $M$ times that in $n$. (b) If $g\simeq h$ then $g\circ
R^{\pm1}\simeq h\circ R^{\pm1}$: the exceptional set is $R^{\mp1}(E)$, and
$R(n)\le\frac43n+4$, $R^{-1}(n)\le\frac32n+2$, so
$|R^{\mp1}(E)\cap[0,X]|\le|E\cap[0,2X+4]|$. From $f\circ R\simeq f$ it follows
by (b) that $f\circ R^{j}\simeq f$ for every fixed $j\in\mathbb Z$.

**Lemma 4 (bridge, $b=2^x3^y$ with $y\ge1$; PROVED; codex note, Lemma
"bridge").** Let $\mathcal K$ be the finite $b$-kernel of $f=1_S$. Then for
every $J\ge0$ and $0\le B<2^J$,
$q\mapsto f(2^Jq+B)\ \simeq\ q\mapsto\kappa(2^tq+c)$ for some $\kappa\in\mathcal
K$, $0\le t<x+2y$, $0\le c<2^t$. So $f$ is asymptotically 2-automatic.
*Proof.* Let $\ell_i$ be the exponent of the backward class of $B$ at level $i$
(Lemma 2′). It is determined by $B$ as long as $\ell_i\le J$. The quantity
$\ell_{ya}+xa$ starts at 0 and grows with $a$ by steps between $x+y$ and $x+2y$.
Let $a$ be largest with $\ell_{ya}+xa\le J$ and $t=J-\ell_{ya}-xa<x+2y$. Write
$B=2^{\ell}B'+\beta$ with $\ell=\ell_{ya}$, so $B'<2^{xa+t}$. By Lemma 2′,
$R^{-ya}(2^Jq+B)=3^{ya}(2^{xa+t}q+B')+\rho=b^a2^tq+R_0$ with
$R_0<b^a2^t$. Write $R_0=b^ac+R'$ with $R'<b^a$, $c<2^t$. Since
$f\circ R^{-ya}\simeq f$, fact (a) gives
$f(2^Jq+B)\simeq f(b^a(2^tq+c)+R')=\kappa(2^tq+c)$ with
$\kappa(n)=f(b^an+R')\in\mathcal K$. There are finitely many triples
$(\kappa,t,c)$. $\square$

**Lemma 4′ (bridge, $b=2^x$; PROVED; binary note, "From binary to ternary").**
$f$ is asymptotically 3-automatic.
*Proof.* $f$ is 2-automatic (§0 (iii)); let $\mathcal K_2$ be its 2-kernel. For
$h(n)=f(2^jn+d)\in\mathcal K_2$ and a digit $r\in\{0,1,2\}$, write
$2^jr+d=3t+s$. Then $2^j(3n+r)+d=3(2^jn+t)+s$, so
$h(3n+r)\simeq f(R(\cdot))=f(2^{j+a_s}n+2^{a_s}t+c_s)$. This is again a member of
$\mathcal K_2$, because $t<2^j$ forces $2^{a_s}t+c_s<2^{j+a_s}$. By induction on
the length of the ternary word, using fact (a), every member of the 3-kernel of
$f$ is $\simeq$ some member of $\mathcal K_2$. $\square$

**Step 2 (PROVED).** If $y\ge1$, $f$ is $b$-automatic and asymptotically
2-automatic, and $b,2$ are multiplicatively independent because $3\mid b$. If
$y=0$, $f$ is 2-automatic and asymptotically 3-automatic. Either way Theorem B
gives a periodic $p\simeq f$. Then $p\circ R\simeq f\circ R\simeq f\simeq p$.
Both $p\circ R$ and $p$ are periodic (if $p$ has period $m$, then $p\circ R$ has
period $3m$). Two periodic sequences that agree off a density-zero set agree
everywhere, so $p\circ R=p$.

---------------------------------------------------------------------------

## 4. Periodic invariant sequences

**Lemma 6 (PROVED).** Let $R$ be a 3:2 map and $p$ periodic with least period
$m$ and $p\circ R=p$. Then $\gcd(m,6)=1$. Moreover $p$ is constant on the blocks
of the graph on $\mathbb Z/m$ with edges $x\sim\psi_s(x)$, where
$\psi_s(x)=2^{a_s}(x-s)3^{-1}+c_s$, and every such $p$ is $R$-invariant. For $G$
and $B$ the graph is connected, so $p$ is constant. For SW it is connected when
$5\nmid m$.
*Proof.* The periods of a purely periodic sequence on $\mathbb N_0$ form, after
extension to $\mathbb Z$, a subgroup, so the gcd of two periods is a period.
Suppose $2\mid m$. Replace $q$ by $q+m/2$ in $p(3q+s)=p(2^{a_s}q+c_s)$. The right
argument moves by a multiple of $m$, so $p(n+3m/2)=p(n)$ for all $n$, and
$\gcd(m,3m/2)=m/2$ is a period, a contradiction. Suppose $3\mid m$. Shift $q$ by
$2m/3$ when $a_s=1$ and by $m/3$ when $a_s=2$. The input moves by a multiple of
$m$ and the output by $4m/3$. The outputs of the three branches cover
$\mathbb N_0$, so $4m/3$ is a period and so is $\gcd(m,4m/3)=m/3$, a
contradiction.

Now $\gcd(m,6)=1$. For any $x$ mod $m$ and any $s$, the Chinese remainder theorem
gives $n\equiv x\ (m)$ with $n\equiv s\ (3)$. Then $R(n)\equiv\psi_s(x)\ (m)$,
so $p(x)=p(\psi_s(x))$. Conversely, $p$ constant on blocks gives $p\circ R=p$.

For $G$: $\psi_1(x)=(4x-1)/3$ and $\psi_2(x)=(4x+1)/3$. Since $\psi_1$ is a
bijection of $\mathbb Z/m$, $p(y)=p(y+2/3)$ for all $y$, and $2/3$ generates
$\mathbb Z/m$. For SW: $\psi_1(x)=(4x+5)/3$ and $\psi_2(x)=(4x-5)/3$, which
differ by $10/3$, a unit when $5\nmid m$. $B$ is conjugate to $G$ by
$\tau(n)=n+1$: $B(n)=G(n+1)-1$, which is checked from the coefficients. A
$G$-block structure mod $m$ transports to $B$ by the translation $\tau$. $\square$

Check 4 of `check_cylinders.py` computes the blocks for all $m\le400$. They are
single for $G$ and $B$. For SW there are two blocks exactly when $5\mid m$
(EVIDENCE beyond the proved case $5\nmid m$).

---------------------------------------------------------------------------

## 5. Exactness: the thin side is finite

Fix $b=2^x3^y$, $x+y\ge1$. For $n\ge1$ let $\theta(n)=\log_bn\bmod1\in\mathbb
R/\mathbb Z$. For an infinite $A\subseteq\mathbb N_0$ let $\Lambda(A)$ be the set
of limit points of $\theta(n)$ as $n\to\infty$ through $A$. It is closed and
nonempty. Write $\lambda$ for Lebesgue measure.

**Lemma 7 (angles; PROVED; new).** Let $R$ be a 3:2 map, $H\in\{R,R^{-1}\}$, and
$A$ infinite with $H(A)\subseteq A$. Then
$$
\lambda(\Lambda(A))\ \ge\ c_b:=\begin{cases}1/(y(x+2y)) & y\ge1,\\ 1/x & y=0.\end{cases}
$$
*Proof.* Put $u=\log_b2$ and $v=\log_b3$, so $xu+yv=1$. On the class
$n\equiv s\ (3)$, $R(n)/n\to2^{a_s}/3$ as $n\to\infty$, and
$R^{-1}(n)/n\to 3/2^{a}$ on the class $c\bmod2^{a}$. Let $\vartheta\in\Lambda(A)$
be the limit of $\theta(n_i)$ with $n_i\in A$, $n_i\to\infty$. Pass to a
subsequence on which the branch of $H$ is constant. Then $H(n_i)\in A$,
$H(n_i)\to\infty$, and $\theta(H(n_i))\to\vartheta\pm\log_b(2^{a}/3)$ for some
$a\in\{1,2\}$ (sign $+$ for $R$, $-$ for $R^{-1}$). So every point of $\Lambda$
has a successor in $\Lambda$ at increment $\pm\log_b(2^a/3)$, $a\in\{1,2\}$.
Starting from any $\vartheta_0\in\Lambda$ we get $\vartheta_j\in\Lambda$ with
$\vartheta_{j+1}-\vartheta_j=\pm\log_b(2^{a_j}/3)$.

Case $y\ge1$. Let $\Phi(\vartheta)=y\vartheta$ on $\mathbb R/\mathbb Z$. Since
$y\log_b(2^a/3)=ayu-(1-xu)\equiv(x+ay)u\pmod1$,
$\Phi(\vartheta_j)=\Phi(\vartheta_0)\pm m_ju$ with $m_0=0$ and
$m_{j+1}-m_j\in\{x+y,x+2y\}$. The set $M=\{m_j\}$ meets $[0,N)$ in at least
$N/(x+2y)-1$ points. Also $u$ is irrational, since $b^p=2^q$ is impossible when
$3\mid b$. By Weyl equidistribution and the portmanteau inequality
$\limsup_N\frac1N\#\{0\le m<N:\Phi(\vartheta_0)\pm mu\in F\}\le\lambda(F)$ for
closed $F$, the closed set $F=\Phi(\Lambda)$ satisfies
$\lambda(\Phi(\Lambda))\ge1/(x+2y)$. Finally $\lambda(\Phi(E))\le y\lambda(E)$,
since $\Phi$ maps each of $y$ arcs of length $1/y$ onto the circle with
derivative $y$.

Case $y=0$. Then $u=1/x$ and $x\log_b(2^a/3)=a-\log_23\equiv-\log_23$. With
$\Phi(\vartheta)=x\vartheta$, $\Phi(\vartheta_j)=\Phi(\vartheta_0)\mp j\log_23$.
This is a full orbit of an irrational rotation, so $\Phi(\Lambda)$ is the whole
circle and $\lambda(\Lambda)\ge1/x$. $\square$

The identities $y\log_b(2^a/3)-(x+ay)\log_b2=-1$ and $x\log_b(2^a/3)+\log_23=a$
are checked to 60 digits for $x+y\le6$ (check 6). They are algebraic consequences
of $xu+yv=1$.

**Lemma 8 (PROVED; new).** Let $A\subseteq\mathbb N_0$ be $b$-automatic (any
base $b$) and infinite with $\lambda(\Lambda(A))>0$. Then $\bar d(A)>0$.
*Proof.* Use significands $\sigma(n)=n/b^{\lfloor\log_bn\rfloor}\in[1,b)$. The
map $\theta\mapsto b^\theta$ is a diffeomorphism $[0,1)\to[1,b)$, so the set
$\Lambda'$ of limit significands has positive measure. Take a complete
most-significant-first DFA with states $\Sigma$, start $\iota$ and accepting set
$F$. For a state $q$ let
$Y_q=\overline{\{0.v:\delta(q,v)\in F\}}\subseteq[0,1]$, where $v$ ranges over
digit words and $0.v$ is the base-$b$ fraction. For a canonical prefix
$w=d_1\cdots d_k$ ($d_1\ne0$) let $I_w$ be the interval of significands with
leading digits $w$, of length $b^{1-k}$, and let $\alpha_w$ be the increasing
affine map of $[0,1]$ onto $I_w$. A significand in the interior of $I_w$ that is
a limit of significands of members $n\to\infty$ of $A$ is a limit of members
whose expansion begins with $w$, so
$$
\Lambda'\cap\operatorname{int}I_w\subseteq\alpha_w\bigl(Y_{\delta(\iota,w)}\bigr),
\qquad\text{hence}\qquad
\frac{\lambda(\Lambda'\cap I_w)}{\lambda(I_w)}\le\lambda(Y_{\delta(\iota,w)}).
$$
Let $\mu^*=\max\{\lambda(Y_q):\lambda(Y_q)<1\}$, or $0$ if there is none. Take a
Lebesgue density point $\xi$ of $\Lambda'$ in $(1,b)$. The intervals $I_w$
containing $\xi$ with $|w|=k$ lie in $[\xi-b^{1-k},\xi+b^{1-k}]$, so the
relative measure of $\Lambda'$ in them tends to 1. For large $k$ it exceeds
$\mu^*$, so some state $q=\delta(\iota,w)$ has $\lambda(Y_q)=1$. A closed subset
of $[0,1]$ of full measure is $[0,1]$, so $\{0.v:\delta(q,v)\in F\}$ is dense.
Every word $v$ therefore has a point $0.v'$ with $\delta(q,v')\in F$ in the open
interval $(0.v,0.v+b^{-|v|})$. Such a $v'$ begins with $v$, because a word of
length at most $|v|$ whose value lies in that closed interval gives its left
endpoint. So every $v$ has an extension $z$ with $\delta(q,vz)\in F$, and the
shortest has $|z|\le|\Sigma|$. The integers $[wvz_v]$ for the $b^L$ words $v$ of
length $L$ are distinct members of $A$ below $b^{|w|+L+|\Sigma|}$. So
$\bar d(A)\ge b^{-|w|-|\Sigma|}$. $\square$

**Proof of the Main Theorem.** By Theorem D and Step 2, $f\simeq p$ with $p$
periodic and $p\circ R=p$. Let $P=\{p=1\}$, a union of blocks mod some $m$
coprime to 6 (Lemma 6), with $R(P)=P$. Put $F_1=S\setminus P$ and
$F_2=P\setminus S$. Both are $b$-automatic, since $P$ is periodic, and both have
density zero because $S\simeq P$. Also $R(F_1)\subseteq R(S)\cap R(P^c)\subseteq
S\cap P^c=F_1$, and $R^{-1}(F_2)\subseteq P\cap S^c=F_2$. If either set were
infinite, Lemma 7 (with $H=R$, resp. $R^{-1}$) and Lemma 8 would give it positive
upper density. So both are finite, and they are unions of cycles by Lemma 0.
Then $S=(P\setminus F_2)\cup F_1$. $\square$

**Why this does not prove too much.** The theorem constrains only automatic sets.
If the orbit of 8 is infinite, the separator $\{G^j(11):j\ge0\}$ exists and is
simply not automatic in these bases. Lemma 7 applied to it says only that its
limiting significands in base $2^x3^y$ have positive measure, which is what one
expects. Nothing is said about bases with a prime factor other than 2 and 3. The
known cycles and their unions, which are forward closed, are exactly the sets the
theorem allows (check 5). Exhaustive enumeration of small automata finds no
other survivors (`small_automata.c`).

---------------------------------------------------------------------------

## 6. A Konieczny-free subcase: finite entry set (PROVED)

**Proposition F.** Let $R$ be a 3:2 map, $b=2^x3^y$, and $S$ $b$-automatic and
forward closed with $D$ finite. Then the conclusion of the Main Theorem holds,
and moreover $D=\emptyset$. The proof uses only the classical Cobham theorem:
*if $k,l\ge2$ are multiplicatively independent, a set of nonnegative integers
that is both $k$- and $l$-recognisable is ultimately periodic* (A. Cobham, Math.
Systems Theory 3 (1969) 186–192; quoted from memory, applied to each level set of
a finite-valued sequence).
*Proof.* Let $E_k=\{n\notin S:R^k(n)\in S\}=\bigcup_{0\le i<k}R^{-i}(D)$.
From $R^{-1}(n)+4\le\frac32(n+4)$, every $z\in E_k$ satisfies
$z<(3/2)^k(\max D+4)$, which is less than $3^k$ for $k\ge k_1$. So in Lemma 2,
$f(3^kq+r)=f(2^{e}q+\beta)$ for all $q\ge1$ once $k\ge k_1$.

For $y=0$: every 3-kernel member with $k\ge k_1$ agrees on $q\ge1$ with a
2-kernel member. There are finitely many such sequences (two choices of the
value at $q=0$), so $f$ is 3-automatic.

For $y\ge1$: in Lemma 4 the exceptions to $f(R^{-ya}z)=f(z)$ are
$z=R^j(d)$, $d\in D$, $1\le j\le ya\le J$. From $R(n)+12\le\frac43(n+12)$,
$z<(4/3)^J(\max D+12)<2^J$ for $J\ge J_1$. So the 2-kernel members with
$J\ge J_1$ agree on $q\ge1$ with one of finitely many $\kappa(2^tq+c)$, and $f$
is 2-automatic.

In both cases Cobham gives $f$ ultimately periodic, equal to a periodic $p$ from
some point on. Then $p\circ R=p$ at all large $n$, hence everywhere. The rest is
Lemma 6 and the last paragraph of §5 with "finite" in place of "density zero".
Lemma 7 is not needed, since $S\triangle P$ is finite. Since $S$ then differs
from an invariant set by unions of cycles, $R(S)=S$ and $D=\emptyset$. $\square$

Test on known cycles: a union $U$ of cycles has $D=\emptyset$. Check 5 verifies
the exact kernel identity $1_U(3^kq+r)=1_U(2^eq+\beta)$ for $k\le6$, $q\le300$.

---------------------------------------------------------------------------

## 7. Where the argument stops

1. **Other bases (OPEN).** Theorem D holds in **every** base, so for every
   automatic forward-closed $S$, $1_S\circ G\simeq 1_S$. The proof stalls at the
   base change. For $b$ with a prime factor $p\ge5$ (for example 5, 10, 15, 30),
   the relation $f(3^kq+r)\simeq f(2^eq+\beta)$ links 3-adic sections to 2-adic
   sections. Neither family is a family of $b$-kernel sections, so no
   asymptotically automatic structure in a base independent of $b$ is produced.
   The exactness step also fails. In base 5 the two increments $\log_5(2/3)$ and
   $\log_5(4/3)$ are rationally independent together with 1. A closed set with
   "a successor at one of two independent rotations" can avoid an arc, so Lemma 7
   gives nothing.
2. **Boolean combinations across bases (OPEN).** A union of a 2-automatic and a
   3-automatic set is in general automatic in no base, and is not covered.
3. **SW's invariant periodic sets (EVIDENCE).** Lemma 6 is proved for
   $5\nmid m$. The two-block picture for $5\mid m$ is checked only for $m\le400$.
4. **The orbit of 8 itself (OPEN).** Untouched. The theorem rules out a class of
   certificates.

## 8. Neighbouring maps, and maps where separators are known

Every map below in which a separator is known violates a hypothesis that the
proof uses, at an identified step (`check_neighbours.py`):

| map | separator known? | in the 3:2 class? | where the proof breaks |
|---|---|---|---|
| perm_swap SW | seed 8 returns; $5\mathbb N_0$ is invariant | yes | nowhere: the theorem holds, with $P\in\{\emptyset,5\mathbb N_0,\dots\}$ (Corollary 2) |
| perm_b B | open (seed 7) | yes (conjugate of $G$ by $n\mapsto n+1$) | nowhere: no automatic separator in bases $2^x3^y$ |
| swT9_15 $Q=\sigma_{9,15}\circ G$ | yes, 21 classes mod 36 | no | Lemma 2/(W): $\sigma$ swaps $n\leftrightarrow n+1$ across parities, so on 3-adic cylinders the next branch is not equidistributed. The separator's entry set has density $5/36>0$, and $\operatorname{dens}Q^K(D)$ falls from 0.139 to 0.039 by $K=6$. Theorem D fails, as it must. |
| swT2_8 | yes, 732 classes mod 2304 | no | same: $\operatorname{dens}Q^K(8\bmod27)$ is not constant |
| swT9 (CLS-055) | open | no | same mechanism. The theorem does **not** apply, and swT9 remains a case where automatic separators are not excluded by this argument |
| perm12_s7 | yes, $\{1,5,9,11\}$ mod 12 | no (slopes 2, 4, 2/3, 1/3) | Lemma 2; the entry set has density $1/12$ |
| shiftT $J$ | yes, cofinite: complement of $\{2,3,4,5,7,8,9\}$ | no: image misses 2 | Lemma 0 (a finite backward-closed set need not be cycles without surjectivity) |
| $F_t$, $t=1..4$ (shiftT_s8.md) | escape proved | no: 2-to-1 | Lemma 1 (disjointness of $R^j(D)$ needs injectivity) |
| race_s21 (base-6, 2-state certificate) | yes | no (not injective, slopes 49/6, 5, ...) | Lemma 1 and Lemma 2 |

So each known automatic or congruence separator sits outside the hypotheses at a
specific named step.
