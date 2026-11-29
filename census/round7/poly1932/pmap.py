"""Polynomial analogues of Collatz's 1932 permutation over F_2[t], with t in the role of 3 and g = 1+t in
the role of 2.  Polynomials are Python ints (bit i = coefficient of t^i).
Source classes: f = tQ ; f = t^2 Q + 1 ; f = t^2 Q + 1 + t.   Target classes: gQ ; g^2 Q + 1 ; g^2 Q + t.
A variant is a bijection between the three source and the three target classes."""
def mulg(x): return x ^ (x<<1)                    # times (1+t)
def divg(x):                                      # exact division by (1+t); returns (quotient, remainder bit)
    q=0; r=0
    # f = g*q + r, r = f(1) in F_2.  q_i = sum_{j>i} f_j
    n=x.bit_length(); acc=0
    for i in range(n-1,-1,-1):
        if i<n-1 or True:
            pass
    # compute via prefix xor from the top
    y=x; s=1
    while (y>>s): y^= y>>s; s<<=1                  # y_i = xor_{j>=i} x_j
    return y>>1, y&1
TARGETS={'G':lambda Q: mulg(Q), 'A':lambda Q: mulg(mulg(Q))^1, 'B':lambda Q: mulg(mulg(Q))^2}
def make(perm):
    """perm: string of three target labels for source classes (tQ, t^2Q+1, t^2Q+1+t)."""
    def P(f):
        if f&1==0: return TARGETS[perm[0]](f>>1)
        if f&2==0: return TARGETS[perm[1]](f>>2)
        return TARGETS[perm[2]](f>>2)
    return P
def deg(f): return f.bit_length()-1
if __name__=='__main__':
    import itertools
    for perm in itertools.permutations('GAB'):
        perm=''.join(perm); P=make(perm)
        # bijection check on small range + orbit behaviour of small seeds
        img=set(P(f) for f in range(1<<12)); 
        res=[]
        for seed in range(0,40):
            x=seed; seen={}
            for n in range(20000):
                if x in seen: res.append((seed,'cycle',n-seen[x])); break
                seen[x]=n; x=P(x)
                if deg(x)>3000: res.append((seed,'grows',n)); break
            else: res.append((seed,'?',deg(x)))
        grow=[s for s,k,_ in res if k=='grows']; cyc=sorted(set(l for s,k,l in res if k=='cycle'))
        print(perm,'injective on 2^12:',len(img)==1<<12,'| seeds<40 growing:',len(grow),'first',grow[:6],'| cycle lengths',cyc[:10])
