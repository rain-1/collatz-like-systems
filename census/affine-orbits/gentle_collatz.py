"""A permutation of positive integers with a halting-complete periodic-point set.

Python 3.10+ and the standard library only. Run with --check for tests.
The register machine is Figure 2 of https://doi.org/10.3390/molecules23061307
An instruction is (register, next) for INC, or (register, nonzero, zero)
for DECJZ. Labels 0 to 21 execute instructions. Label 22 stops.
"""
from argparse import ArgumentParser
from dataclasses import dataclass
from math import gcd, prod
from random import Random

PROGRAM = (
    (1,1,2), (7,0), (6,3), (5,2,4), (6,5,3), (5,6),
    (7,7,8), (1,4), (6,9,0), (6,10), (4,0,11), (5,12,13),
    (5,14,15), (2,18,19), (5,16,17), (3,18,20), (4,11),
    (2,21), (4,0,22), (0,0,18), (0,0), (3,18),
)
PRIMES = (2,3,5,7,11,13,17,19)
CLOCK = 23
DATA = prod(PRIMES) * CLOCK

@dataclass(frozen=True)
class Edge:
    source: int
    target: int
    prime: int
    delta: int  # +1, -1, or zero test

    def enabled(self, x):
        if self.delta == 1:
            return True
        if self.delta == -1:
            return x % self.prime == 0
        return x % self.prime != 0

    def factor(self):
        return (CLOCK * (self.prime if self.delta == 1 else 1),
                self.prime if self.delta == -1 else 1)

    def back(self, y):
        a,b = self.factor()
        x,r = divmod(y*b,a)
        return x if not r and self.enabled(x) else None

def edges():
    for q, inst in enumerate(PROGRAM):
        i, dst, *zero = inst
        yield Edge(q, dst, PRIMES[i], -1 if zero else 1)
        if zero:
            yield Edge(q, zero[0], PRIMES[i], 0)

def run_registers(a,b,limit=10000):
    """Independent ordinary forward simulation. None means unresolved."""
    r = [0,a,b,0,0,0,0,0]
    q = 0
    for t in range(limit+1):
        if q == 22:
            return t,tuple(r)
        i,dst,*zero = PROGRAM[q]
        if not zero:
            r[i] += 1
        elif r[i]:
            r[i] -= 1
        else:
            dst = zero[0]
        q = dst
    return None

class Gentle:
    """Compile the finite rule. Both step and inverse act on arbitrary n >= 1."""
    def __init__(self, k=100):
        if not isinstance(k,int) or k < 1:
            raise ValueError("k must be a positive integer")
        self.k = k
        self.labels = set()
        self.routes = {}
        self.middle = {}
        self.ports = {}
        self.rotate = {}
        self.unrotate = {}
        self.incoming = {}
        self.outgoing = [[] for _ in range(23)]
        self.largest = (0,1)
        self.table = tuple(edges())
        # Increasing the scale guarantees that rounding eventually succeeds.
        base = 100000*k
        while True:
            try:
                self._build(base)
                break
            except ArithmeticError:
                self.labels.clear()
                self.routes.clear()
                self.middle.clear()
                self.ports.clear()
                self.rotate.clear()
                self.unrotate.clear()
                self.incoming.clear()
                self.outgoing = [[] for _ in range(23)]
                self.largest = (0,1)
                base *= 2
        # A tag t is valid on n=t*x iff gcd(x, product of all tags)=1.
        # Squaring makes a surplus copy of any tag prime detectable.
        factors = sorted(self.labels)
        while len(factors)>1:
            factors = [prod(factors[i:i+8]) for i in range(0,len(factors),8)]
        self.guard = factors[0]**2

    def _label(self, n):
        while gcd(n,DATA) != 1 or n in self.labels:
            n += 1
        self.labels.add(n)
        return n

    def _bound(self,u,v):
        d = abs(u-v)
        m = min(u,v)
        if self.k*d >= m:
            raise ArithmeticError("increase scale")
        if d*self.largest[1] > m*self.largest[0]:
            self.largest = (d,m)

    def _build(self,base):
        self.base = base
        self.exit = [self._label(base) for _ in range(23)]
        for e in self.table:
            self.outgoing[e.source].append(e)
            self.incoming[e] = self._label(base)
        for q,h in enumerate(self.exit):
            rings = [(h,None)] + [(self.incoming[e],e) for e in self.table if e.target == q]
            for (p,e),(s,_) in zip(rings,rings[1:]+rings[:1]):
                self.ports[p] = (q,e)
                self.rotate[p],self.unrotate[s] = s,p
                self._bound(p,s)
        # Each directed crossing ends at the rotated opposite port.
        # Interior labels carry the original (pre-crossing) data unchanged.
        for e in self.table:
            for forward in (True,False):
                a,b = e.factor()
                src,dst = self.exit[e.source],self.incoming[e]
                if not forward:
                    src,dst,a,b = dst,src,b,a
                dst = self.rotate[dst]
                route = [src]
                v = a*dst
                while self.k*abs(route[-1]*b-v) >= min(route[-1]*b,v):
                    u = route[-1]
                    jump = u//max(3,2*self.k)
                    sign = 1 if u*b < v else -1
                    h = self._label(u+sign*jump)
                    self._bound(u,h)
                    if abs(h*b-v) >= abs(u*b-v):
                        raise ArithmeticError("increase scale")
                    self.middle[h] = (e,forward,len(route))
                    route.append(h)
                self._bound(route[-1]*b,v)
                self.routes[e,forward] = (route,dst,a,b)

    def split(self,n):
        if n < 1:
            raise ValueError("positive integers only")
        # Fast path for trajectories with no extraneous cofactor.
        t = n
        for p in PRIMES+(CLOCK,):
            while t%p == 0:
                t //= p
        if t not in self.labels:
            t = gcd(n,self.guard)
        return t,n//t

    def _crossing(self,port,x):
        q,inc = self.ports[port]
        if inc is None:
            for e in self.outgoing[q]:
                if e.enabled(x):
                    return e,True,x
        else:
            z = inc.back(x)
            if z is not None:
                return inc,False,z
        return None

    def _active(self,t,x):
        e,f,i = self.middle[t]
        if (e.enabled(x) if f else e.back(x) is not None):
            return e,f,i
        return None

    def step(self,n):
        t,x = self.split(n)
        if t in self.ports:
            crossing = self._crossing(t,x)
            if crossing is None:
                return self.rotate[t]*x
            e,f,_ = crossing
            i = 0
        elif t in self.middle:
            active = self._active(t,x)
            if active is None:
                return n
            e,f,i = active
        else:
            return n
        route,dst,a,b = self.routes[e,f]
        return route[i+1]*x if i+1<len(route) else dst*(x*a//b)

    def inverse(self,n):
        t,x = self.split(n)
        if t in self.middle:
            active = self._active(t,x)
            if active is None:
                return n
            e,f,i = active
            return self.routes[e,f][0][i-1]*x
        if t not in self.ports:
            return n
        p = self.unrotate[t]
        crossing = self._crossing(p,x)
        if crossing is None:
            return p*x
        e,f,_ = crossing
        route,_,a,b = self.routes[e,not f]
        return route[-1]*(x*b//a)

    def start(self,a,b):
        if min(a,b)<0:
            raise ValueError("nonnegative register inputs only")
        return self.exit[0]*3**a*5**b

    def compressed(self,n):
        """One port-to-port crossing, giving (next integer, actual step count)."""
        t,x = self.split(n)
        crossing = self._crossing(t,x)
        if crossing is None:
            return self.rotate[t]*x,1
        e,f,_ = crossing
        route,dst,a,b = self.routes[e,f]
        return dst*(x*a//b),len(route)

    def trace(self,start,budget=100000,raw=False):
        x,total = start,0
        for i in range(1,budget+1):
            if raw:
                x,d = self.step(x),1
            else:
                x,d = self.compressed(x)
            total += d
            if x == start:
                return total,i
        return None

def check(g):
    rng = Random(23)
    count = 0
    def validate(n):
        nonlocal count
        y = g.step(n)
        assert abs(n-y)*g.k < min(n,y)
        assert g.inverse(y)==n and g.step(g.inverse(n))==n
        count += 1
    for n in range(1,151):
        validate(n)
    for t in sorted(g.ports):
        for x in (1,2,23,DATA,DATA**2,23*3**4,23*7,23*19,23*5**3):
            validate(t*x)
    for e in g.table:
        u = e.prime if e.delta==-1 else 1
        a,b = e.factor()
        for f,x in ((True,u),(False,u*a//b)):
            route,dst,c,d = g.routes[e,f]
            assert g.compressed(route[0]*x)==(dst*(x*c//d),len(route))
            for i,t in enumerate(route):
                validate(t*x)
                assert g.step(t*x)==(route[i+1]*x if i+1<len(route) else dst*(x*c//d))
    for _ in range(1000):
        validate(rng.randrange(1,10**18))
    # Exercise the residue guard with nontrivial coprime cofactors.
    extra = 1000000007
    while gcd(extra, g.guard*DATA) != 1:
        extra += 1
    for t in sorted(g.ports):
        assert g.step(t*extra) == g.step(t)*extra
        validate(t*extra)
    labels=sorted(g.labels)
    for _ in range(350):
        t=rng.choice(labels)
        validate(t*rng.choice([1,DATA,23,3**4,5*23,29,1000000007,rng.choice(labels)]))
    assert run_registers(1,0)==(57,(0,1,1,1,0,0,1,0))
    assert run_registers(0,0,100) is None
    if g.k == 100:
        assert g.start(0,0)==10000007
        assert g.trace(g.start(1,0),1000)==(398738,947)
    print(f"{count:,} input checks passed, including every directed route")

if __name__ == "__main__":
    ap = ArgumentParser(description=__doc__)
    ap.add_argument("--k",type=int,default=100,help="both relative step sizes are below 1/k")
    ap.add_argument("--check",action="store_true")
    ap.add_argument("--input",type=int,nargs=2,default=(1,0),metavar=("A","B"))
    ap.add_argument("--limit",type=int,default=10000,help="port crossings, or raw steps with --raw")
    ap.add_argument("--raw",action="store_true",help="walk one integer step at a time")
    ap.add_argument("--integer",type=int,help="show one step and inverse at an arbitrary positive integer")
    args = ap.parse_args()
    g = Gentle(args.k)
    d,m=g.largest
    print(f"{len(g.ports)} ports, {len(g.middle):,} intermediate labels, base {g.base}")
    print(f"Maximum two-way relative change {d}/{m} = {100*d/m:.9f}%")
    if args.check:
        check(g)
    if args.integer is not None:
        x=args.integer
        print(f"P({x})={g.step(x)}, inverse({x})={g.inverse(x)}")
    else:
        a,b=args.input
        start=g.start(a,b)
        print(f"Inputs ({a},{b}), starting integer {start}")
        result=g.trace(start,args.limit,args.raw)
        if result is None:
            print("No return within the limit. This alone does not establish an infinite orbit.")
        else:
            print(f"Exact period {result[0]:,}, iterations used {result[1]:,}")
