"""Three-centre normal form of the 1932 permutation T (3q->2q, 3q+1->4q+1, 3q+2->4q+3).
For n not in {0,1}: let c in {0,1,-1} with n = c (mod 3), k = v_3(n-c), m = (n-c)/3^k.
Claim: T^k(n) = c + 2^(a k) m with a = 1 for c = 0 and a = 2 for c = +-1, and the next centre differs."""
def T(n):
    q,r=divmod(n,3); return 2*q if r==0 else (4*q+1 if r==1 else 4*q+3)
def decomp(n):
    c={0:0,1:1,2:-1}[n%3]; x=n-c; k=0
    while x%3==0: x//=3; k+=1
    return c,k,x
ok=True
for n in range(2,200000):
    c,k,m=decomp(n); x=n
    for _ in range(k): x=T(x)
    a=1 if c==0 else 2
    if x!=c+(2**(a*k))*m or decomp(x)[0]==c: ok=False; print('FAIL',n); break
print('normal form verified for 2 <= n < 200000:',ok)
# the orbit of 8 in run coordinates
n=8; rows=[]; import collections; ks=collections.Counter(); cs=collections.Counter()
for i in range(200000):
    c,k,m=decomp(n); 
    if i<14: rows.append((n,c,k,m))
    ks[k]+=1; cs[c]+=1
    n=c+(2**((1 if c==0 else 2)*k))*m
print('first runs (n, centre, k, m):',rows)
tot=sum(ks.values())
print('run-length frequencies k=1..6:',[round(ks[j]/tot,4) for j in range(1,7)],' (geometric 2/3, 2/9, ... =',[round(2/3**j,4) for j in range(1,7)],')')
print('centre frequencies 0,1,-1:',[round(cs[c]/tot,4) for c in (0,1,-1)],' bits after 200000 runs:',n.bit_length(),' longest run:',max(ks))
