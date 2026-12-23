# Affine Collatz maps and orbit questions

These AI-generated research notes await independent mathematical review. The computations check parts of the arguments. No claim of priority is made. The orbit of 8 remains open.

| Question | Note and implementation |
|---|---|
| How few distinct updates suffice for halting-complete orbit finiteness? | [Three scalar multipliers and two linear maps on pairs](Affine-Collatz-Universality.md) · [compiler](affine3.py) |
| Can relative steps be arbitrarily small in an undecidable permutation? | [Construction and density argument](Gentle-Collatz-Permutations.md) · [compiler](gentle_collatz.py) |
| Can forward and backward branch counts balance without a return to 8? | [Finite-range bound](Orbit8-Branch-Counts.md) · [certificate](Orbit8-Certificate.cpp) |

The first construction counts distinct formulas. Its finite residue selector is large. The permutation result below requires bijectivity. The case of two scalar affine formulas with distinct fixed points and no bijectivity requirement is unresolved here.

## Reproduce the checks

Run from this directory on Linux with Python 3.10+, GCC and Boost headers. Leave assertions enabled.

```sh
python3 affine3.py
python3 gentle_collatz.py --check --raw --limit 400000
g++ -std=c++17 -O3 Orbit8-Certificate.cpp -o /tmp/check8 && /tmp/check8
```

The expected counts are 1,401 routing paths, a first return at step 398,738 for the gentle example, and 177,147 residue words in the certificate. The certificate estimates errors across paths and residue words. It does not iterate 8 for trillions of steps.

## Why two affine formulas cannot work for a residue-based permutation

Suppose a bijection of the positive integers chooses between two rational affine formulas using a fixed finite modulus. Ignore any formula never used. Slopes must be positive by positivity and injectivity. A branch of slope $a$ on a domain of density $\rho$ has image density $\rho/a$, as follows by counting its arithmetic progressions. The domain densities and the image densities each sum to one. Thus either all slopes equal 1 or there is one contraction and one expansion.

Suppose the latter, and write the two reduced slopes as $p/q<1<r/s$. If a formula of slope $p/q$ takes integer values, all its permissible inputs belong to one residue class modulo $q$ and its outputs to one class modulo $p$. This follows by taking differences, and applies to the second formula too.

If $s>1$, covering all inputs forces $1/q+1/s\ge1$, so $q=s=2$. The input classes must be the full parity classes. The contraction has $p=1$, and its image already contains all sufficiently large integers. There is no room for the expanding branch. So $s=1$.

If $p>1$, covering all outputs forces $p=r=2$. But the expansion has image density strictly less than $1/2$ because the contraction has positive domain density, and the contraction has image density at most $1/2$. This too is impossible.

We are left with $p=s=1$. Call the contraction $A$, its inverse affine formula $h(y)=qy+c$, and the expansion $B(x)=rx+b$. The constants $b,c$ are integers. Let $E$ be the set on which $A$ is used. It is periodic modulo some $m$ and lies in one residue class modulo $q$. For all sufficiently large $x$, there are exactly two candidate inputs to map to $B(x)$, namely $x$ under the expansion and $h(B(x))$ under the contraction. They are distinct there. Bijectivity forces

$$x\in E\iff h(B(x))\in E.$$

The right-hand argument is $J(x)=qr x+qb+c$. Let $m'$ be the largest divisor of $m$ coprime to $qr$. For large fixed $t$, $m$ divides $(qr)^t m'$. Thus $J^t(x)$ and $J^t(x+m')$ are congruent modulo $m$. Applying the displayed equivalence repeatedly shows that $x$ and $x+m'$ have the same membership in $E$ for large $x$. This contradicts containment of the nonempty $E$ in one residue modulo $q>1$.

Thus both slopes are 1. The two translations send whole residue classes into residue classes modulo $m$. Two distinct classes cannot map into the same class because the two image tails would overlap. The induced permutation of the finite set of classes has finite order. Raising the original map to that order gives a translation on each individual one-sided progression, and the only bijective such translation is zero. Every orbit is periodic with a common bounded period.

This last argument assumes bijectivity and exactly two affine formulas. It does not decide the corresponding question for nonbijective two-formula affine maps or for two slopes with multiple distinct offsets.

