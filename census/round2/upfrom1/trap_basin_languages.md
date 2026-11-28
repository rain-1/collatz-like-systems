# The finite and escaping basins cannot be separated by a digit automaton

Consider the four census trap maps `up_ct11`, `up_ct35`, `up_ct58` and `up_ct3`. Off their traps all use the accelerated Collatz step $T(n)=n/2$ at even $n$ and $(3n+1)/2$ at odd $n$. Each trap adds its modulus and is invariant. For the first three maps every positive orbit either reaches the cycle $(1,2)$ or enters a trap. The first map's census record expressly left open whether a finite automaton could recognize these outcomes. The global dichotomy for the fourth map remains open. [Definitions](systems.py) · [Original regularity question](up_ct11.md)

**Theorem.** In every integer base $k\ge2$, for each of the four maps, no finite automaton on the digits of a positive integer can accept all starts that reach 1 and reject all starts that enter a trap. This holds even if it can give either answer on any other start. In particular the finite-orbit set and its complement are nonregular in every base for all four systems.

**Two properties of the traps.** An ordinary $T$-orbit whose parity sequence has no adjacent ones misses all four types of traps. Indeed the short traps require parity prefixes $11$, $111$ or $11011$, and the length-eight trap requires at least six ones. Conversely, any positive integer congruent to $-1$ modulo 256 is a trap for every map. Its first eight ordinary parities are all odd, since as long as an odd step applies, $T(n)+1=3(n+1)/2$.

**Proof.** Assume a separating automaton reads most significant digits first. Write $k=2^a h$ with $h$ odd and $B=3^a h^2$. This $B$ is odd and exceeds 1. The digits of $k^{2i}n+1$ are the digits of $n$ followed by $2i-1$ zeroes and then a one. Repeated application of the zero-digit transition of a finite machine is eventually periodic as a function on its finite state set. Consequently there exist $i,P\ge1$ such that for every $n\ge1$ the machine gives the same answer on $k^{2i}n+1$ and $k^{2j}n+1$ whenever $j-i$ is a positive multiple of $P$.

Under ordinary $T$, the input $1+4x$ has two-step parity word $10$ and maps to $1+3x$. Hence $k^{2j}n+1=1+4^{aj}h^{2j}n$ first follows $aj$ such pairs and reaches $1+B^j n$. The trap map either follows these steps or enters a trap earlier.

Choose a multiple $d$ of $P$ for which the odd part of $B^d-1$ is 1 modulo 256. To construct one, put $b=B^{256P}$, so $b\equiv1\pmod{256}$ by repeated squaring. Write $b-1=2^s c$ with $c$ odd. Choose a positive odd $r$ with $cr\equiv1\pmod{256}$ and put $d=256Pr$. Then $(b^r-1)/2^s=c(1+b+\cdots+b^{r-1})\equiv1\pmod{256}$, as required.

Set $j=i+d$. Choose $p\ge s+8$ with $2^p\equiv1\pmod{B^i}$, possible since $B$ is odd, and take $n=(2^p-1)/B^i$. The shorter input reaches $1+B^i n=2^p$ after the indicated pairs. Its complete ordinary parity sequence consists of those $10$ pairs, $p$ zeroes and then the cycle $10,10,\ldots$. It reaches 1 safely. The longer input, unless already trapped, reaches
$$
1+B^j n=B^d2^p-(B^d-1)>0 .
$$
After $s$ halvings this is congruent to $-1$ modulo 256, so the longer input enters a trap in every case. This contradicts equality of the automaton's answers. Reversal of a regular language is regular, so the same conclusion holds for a machine reading digits least significant first. The reasoning uses only finiteness of the state set and the two stated trap properties.

[Exact modular checks and witnesses against all four census implementations](check_trap_basin_languages.py)
