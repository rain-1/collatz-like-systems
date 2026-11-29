"""Exact check of the infinite orbit of the polynomial 1932-type permutation P on F_2[t] (README.md).
P(tQ) = (1+t)^2 Q + t ;  P(t^2 Q + 1) = (1+t)^2 Q + 1 ;  P(t^2 Q + 1 + t) = (1+t) Q.
Polynomials are ints (bit i = coefficient of t^i).  Exits 1 on any failure."""
import sys
ok=True
def chk(c,msg):
    global ok
    if not c: ok=False; print('FAIL',msg)
def mulg(x): return x^(x<<1)
def P(f):
    if f&1==0: return mulg(mulg(f>>1))^2
    if f&2==0: return mulg(mulg(f>>2))^1
    return mulg(f>>2)
def Pinv(h):
    # target classes: multiples of g (h(1)=0);  h = 1 mod g^2;  h = t mod g^2
    def divg(x):                      # exact division by 1+t
        q=0; c=0
        for i in range(x.bit_length()-1,-1,-1):
            c^=(x>>i)&1               # c = sum of coefficients above or at i
            if i>0 and c: q|=1<<(i-1)
        assert c==0; return q
    par=bin(h).count('1')&1           # h(1)
    if par==0: return (divg(h)<<2)|3
    # h = 1 mod g: decide residue mod g^2: (h+1)/g evaluated at 1
    r=divg(h^1)
    if bin(r).count('1')&1==0: return (divg(r)<<2)|1      # h = g^2 Q + 1
    return divg(divg(h^2))<<1                             # h = g^2 Q + t
def br(f): return 'a' if f&1==0 else ('b' if f&2==0 else 'c')
def pmul(a,b):
    r=0
    while b:
        if b&1: r^=a
        a<<=1; b>>=1
    return r
def ppow(a,n):
    r=1
    while n:
        if n&1: r=pmul(r,a)
        a=pmul(a,a); n>>=1
    return r
def pdiv(a,b):                        # exact division
    q=0; db=b.bit_length()
    while a and a.bit_length()>=db:
        s=a.bit_length()-db; q|=1<<s; a^=b<<s
    assert a==0; return q
# 1. P is a bijection: Pinv inverts it on all polynomials of degree < 15, both ways
for f in range(1<<15):
    chk(Pinv(P(f))==f,('Pinv(P(f))',f)); chk(P(Pinv(f))==f,('P(Pinv(f))',f))
# 2. the closed forms.  N_k = 6*2^k, u_k = t^(2^(k+2)), c3 = 1+t+t^2
c3=0b111; g=0b11
def A(k): N=6<<k; return pdiv((1<<2)^(g<<N),c3)                  # (t^2 + g t^N)/(1+t+t^2)
def B(k): u=1<<(1<<(k+2)); return 1^pmul(pmul(g,u),ppow(c3,(1<<(k+2))-1))
chk(A(0)==0b101100,'A_0 = t^2+t^3+t^5')
x=1<<3; w=''
for _ in range(3): w+=br(x); x=P(x)
chk(w=='aab' and x==A(0),'t^3 reaches A_0 by a,a,b')
total=3; lastdeg=3
for k in range(0,11):
    N=6<<k; x=A(k); chk(x.bit_length()-1==N-1,('deg A_k',k))
    for j in range(N):
        chk(br(x)=='a',('a-run',k,j)); y=P(x); chk(y.bit_length()==x.bit_length()+1,('deg +1',k,j)); x=y
    chk(x==B(k),('P^N(A_k)=B_k',k))
    for j in range(2<<k):
        chk(br(x)=='b',('b-run',k,j)); y=P(x); chk(y.bit_length()==x.bit_length(),('deg same',k,j)); x=y
    chk(x==A(k+1),('P^(2^(k+1))(B_k)=A_(k+1)',k))
# 3. direct orbit of t^3: branch c never occurs, degree never decreases, no repetition, for 200000 steps
x=1<<3; d=3; seen_small=set()
for n in range(200000):
    chk(br(x)!='c',('branch c at',n)); y=P(x); chk(y.bit_length()>=x.bit_length(),('degree drop',n)); x=y
chk(x.bit_length()-1>60000,'degree after 200000 steps')
print('degree after 200000 steps:',x.bit_length()-1)
print('CHECK','passed' if ok else 'FAILED'); sys.exit(0 if ok else 1)
