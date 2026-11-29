"""Exact check of the congruence-loss proposition (README.md) for T(3q)=2q, T(3q+1)=4q+1, T(3q+2)=4q+3.
For a start u and n steps with E factors of 2:  T^n(u + 2^M 3^(n+j) t) = T^n(u) + 2^(E+M) 3^j t,
so as t runs mod 3^g the image runs once through every lift of T^n(u) mod 3^j to modulus 3^(j+g).
Exits 1 on failure."""
import random, sys
def T(x):
    q,r=divmod(x,3); return 2*q if r==0 else (4*q+1 if r==1 else 4*q+3)
def Tinv(x):
    if x%2==0: return 3*(x//2)
    q,r=divmod(x,4); return 3*q+1 if r==1 else 3*q+2
rnd=random.Random(5); ok=True
for trial in range(300):
    u=rnd.randrange(10**6,10**30); n=rnd.randrange(1,60); j=rnd.randrange(0,6); g=rnd.randrange(1,5); M=rnd.randrange(0,40)
    x=u; E=0; word=[]
    for _ in range(n):
        word.append(x%3); E+=1 if x%3==0 else 2; x=T(x)
    seen=set()
    for t in range(3**g):
        up=u+(2**M)*(3**(n+j))*t; y=up; w2=[]
        for _ in range(n): w2.append(y%3); y=T(y)
        if w2!=word or y!=x+(2**(E+M))*(3**j)*t: ok=False
        seen.add(y%(3**(j+g)))
        # same past: the first backward steps of u and up agree as long as they read fewer than M binary digits
        a,b=u,up; used=0
        while True:
            used+=1 if a%2==0 else 2
            if used>M: break
            if (a%2,a%4 if a%2 else 0)!=(b%2,b%4 if b%2 else 0): ok=False; break
            a,b=Tinv(a),Tinv(b)
    if seen!={(x+(3**j)*s)%(3**(j+g)) for s in range(3**g)}: ok=False
print('CHECK','passed' if ok else 'FAILED'); sys.exit(0 if ok else 1)
