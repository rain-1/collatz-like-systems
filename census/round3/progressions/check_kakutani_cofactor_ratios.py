"""Exact cofactor-ratio classification. Requires Python 3 and PARI/GP (gp)."""

from bisect import bisect_right
from fractions import Fraction
from itertools import product
import json
from math import gcd, prod
from subprocess import run

from check_kakutani_small_clocks import direct_return, return_forward, step, valuation


PRIMES = (2, 3, 5, 7, 11, 13, 17, 19)
ODD_COFACTOR_PRIMES = PRIMES[3:]
BOUND = 10**29
STAGES = ((280, 10**30, 250), (40, 4700, 36), (32, 670, 29))


def atanh_interval(a, b, scale):
    """Integer endpoints enclosing scale * 2 atanh(a/b), for 0 <= a/b <= 1/3."""
    assert 0 <= 3*a <= b
    terms = 350
    lower = sum((2*scale*a**i) // (i*b**i) for i in range(1, 2*terms, 2))
    next_power = 2*terms + 1
    assert 2*scale*a**next_power*b*b < next_power*b**next_power*(b*b-a*a)
    return lower, lower + terms + 1


def rounded_logs():
    scale = 10**300
    two_lo, two_hi = atanh_interval(1, 3, scale)
    bounds = []
    for p in PRIMES:
        k = p.bit_length() - 1
        lo, hi = atanh_interval(p-2**k, p+2**k, scale)
        bounds.append((k*two_lo+lo, k*two_hi+hi))
    assert 8*two_lo > 5*scale
    assert 100*(bounds[0][1] + bounds[2][1]) < 231*scale  # log(10)
    results = {}
    for d, _, _ in STAGES:
        unit = scale // 10**d
        result = []
        for lo, hi in bounds:
            rounded = (lo + unit//2) // unit
            assert rounded == (hi + unit//2) // unit
            result.append(rounded)
        results[d] = result
    return results


def certified_divisors():
    """Verify each lattice basis and its length bound, and prove the factor tables in GP."""
    logs = rounded_logs()
    program = ["default(factor_proven,1);"]
    for d, max_b, excluded_power in STAGES:
        program.append(f"""{{
            L=matid(8); L[8,]={logs[d]};
            U=qflll(L);
            if(abs(matdet(U))!=1, error("nonunimodular lattice basis"));
            T=L*U; G=T~*T; prev=1;
            maxnorm=7*({max_b})^2+(10^({d-excluded_power})+4*({max_b}))^2;
            for(i=1,8,
                deti=matdet(G[1..i,1..i]);
                if(deti<=prev*maxnorm, error("short-vector certificate failed"));
                prev=deti
            );
            print("lattice {d} OK")
        }}""")
    max_r = 0
    while 4**(max_r+1) <= BOUND:
        max_r += 1
    program.append(f"""{{
        for(r=0,{max_r},
            c=5^(r+1)-3*4^r; f=factor(c);
            if(factorback(f)!=c, error("factorization product"));
            for(i=1,matsize(f)[1], if(!isprime(f[i,1]),error("nonprime factor")));
            print(divisors(f))
        )
    }}""")
    result = run(["gp", "-fq"], input="\n".join(program)+"\n", text=True,
                 capture_output=True, check=True)
    assert not result.stderr, result.stderr
    lines = result.stdout.splitlines()
    assert lines[:len(STAGES)] == [f"lattice {d} OK" for d, _, _ in STAGES]
    tables = [json.loads(line) for line in lines[len(STAGES):]]
    assert len(tables) == max_r+1 == 49
    print("Three exact lattice bases and all 49 proven divisor tables passed.")
    return tables


def smooth_factors():
    values = [1]
    for p in ODD_COFACTOR_PRIMES:
        extended = []
        for a in values:
            while a < BOUND:
                extended.append(a)
                a *= p
        values = extended
    return sorted(values)


def outside_part(n):
    for p in PRIMES:
        while n % p == 0:
            n //= p
    return n


def classify(tables):
    factors = smooth_factors()
    found = []
    starts = 0
    for r, divisors in enumerate(tables):
        four_r = 4**r
        for common in divisors:
            if gcd(common, prod(PRIMES)) != 1:
                continue
            base = common if r else 2*common
            limit = (BOUND-1) // (5*base)
            for a in factors[:bisect_right(factors, limit)]:
                v = base*a
                if v % 5 != 1 or v % 4 != (3 if r else 2):
                    continue
                s, w = 1, 5*v
                while w < BOUND:
                    if w % 3 == 2 and (1+w) % (2*four_r) == four_r:
                        x = (4*6**s*v+1) // 5
                        first = return_forward(x)
                        assert first and first[1:] == (s, r, v)
                        starts += 1
                        second = return_forward(first[0])
                        actual = direct_return(first[0])
                        if actual is None:
                            assert second is None
                        else:
                            y, clocks = actual
                            t = clocks.count(6)
                            u = (5*first[0]-1) // (4*6**t)
                            assert second == (y, t, clocks.count(4), u)
                        if second and outside_part(second[-1]) == common:
                            found.append((x, first, second))
                    s += 1
                    w *= 5
    expected = [(49421, (71501, 3, 0, 286), (148961, 1, 0, 14896))]
    assert found == expected, found
    assert starts == 194656
    print(f"{starts:,} first returns checked; unique pair {found[0]}.")


def check_composition():
    # Construct integer points on prescribed four-return cylinders independently.
    for word in product(((1, 0), (2, 1), (3, 0), (1, 3)), repeat=4):
        D, offset, length = 1, 0, 0
        for s, r in word:
            for h in [2] + [6]*s + [4]*r:
                D, offset, length = D*h, 5*offset+D, length+1
        modulus = 12*D
        x = (5*D-offset)*pow(5**length, -1, modulus) % modulus
        data = []
        for s, r in word:
            y, ss, rr, v = return_forward(x)
            assert (ss, rr) == (s, r)
            data.append((x, s, r, v))
            x = y
        ps = [5**(1+s+r) for _, s, r, _ in data[:-1]]
        qs = [2*4**r*6**data[i+1][1] for i, (_, _, r, _) in enumerate(data[:-1])]
        lead = prod(ps)*data[0][3]
        height = prod(qs)*data[-1][3]
        terms = []
        for i, (_, _, r, _) in enumerate(data[:-1]):
            transport = prod(qs[:i])*prod(ps[i+1:])
            terms.extend([5**(r+1)*transport, -3*4**r*transport])
        assert 0 < sum(terms) == height-lead
        assert max(map(abs, [lead, *terms])) <= height
        assert gcd(*terms) == 1
        assert len({valuation(abs(t), 5) for t in [lead, *terms]}) == len(terms)+1
    print("256 prescribed paths verified for the multi-return identity and primitivity.")


def check_witness_and_scalars():
    assert 2*30**11*8**5*3**8 < 10**26
    assert 8*10**29 < 2**100 and 10**26*(1+100) < 10**29
    assert Fraction(8*250*231, 100) < 4700 and Fraction(8*36*231, 100) < 670
    assert 4**48 < BOUND < 4**49
    x = 49421
    for expected in (2, 6, 6, 6, 2, 6, 2, 384):
        h, x = step(x)
        assert h == expected
    assert x == 4849
    assert Fraction(14896, 286) == Fraction(2**3 * 7**2 * 19, 11*13)


if __name__ == "__main__":
    check_witness_and_scalars()
    check_composition()
    classify(certified_divisors())
