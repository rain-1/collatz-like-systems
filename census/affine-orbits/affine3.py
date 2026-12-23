"""Fixed scalar map with three rational multipliers. Python 3.10+.
Run python3 affine3.py to verify the compiler and run short examples.
Input to the universal register machine is in registers 1 and 2.
Instruction table from Figure 2 of doi:10.3390/molecules23061307.
"""
from collections import defaultdict

from functools import lru_cache

U = (
    (1,1,2), (7,0), (6,3), (5,2,4), (6,5,3), (5,6),
    (7,7,8), (1,4), (6,9,0), (6,10), (4,0,11), (5,12,13),
    (5,14,15), (2,18,19), (5,16,17), (3,18,20), (4,11),
    (2,21), (4,0,22), (0,0,18), (0,0), (3,18),
)
PRIMES=(2,3,5,7,11,13,17,19)

# An instruction is (op, counter, successor, [zero_successor]).
def compile_machine():
    code={}
    def add(label,*inst):
        assert label not in code
        code[label]=inst
    def times(s,p,dst):
        # Move X units to Y, p copies per unit, then transfer back.
        add(s,'dec',0,(s,0),(s,'back'))
        for i in range(p):
            add((s,i),'inc',1,(s,i+1) if i+1<p else s)
        add((s,'back'),'dec',1,(s,'plus'),dst)
        add((s,'plus'),'inc',0,(s,'back'))
    def divide(s,p,ok,no):
        # Divide X into full groups of p plus a remainder in the control.
        for i in range(p):
            add((s,i),'dec',0,(s,i+1) if i+1<p else (s,'group'),
                (s,'ok') if i==0 else (s,'left',i))
        add((s,'group'),'inc',1,(s,0))
        add((s,'ok'),'dec',1,(s,'plus'),ok)
        add((s,'plus'),'inc',0,(s,'ok'))
        for i in range(1,p):
            add((s,'left',i),'inc',0,(s,'left',i-1) if i>1 else (s,'restore'))
        add((s,'restore'),'dec',1,(s,'restore',0),no)
        for i in range(p):
            add((s,'restore',i),'inc',0,(s,'restore',i+1) if i+1<p else (s,'restore'))
    for i,inst in enumerate(U):
        r,dst,*zero=inst
        s=('do',i)
        times(i,23,(s,0) if zero else s)
        if zero:
            divide(s,PRIMES[r],dst,zero[0])
        else:
            times(s,PRIMES[r],dst)
    add(22,'dec',0,22,'clear')
    add('clear','dec',1,'clear','stop')
    add('stop','stay',0,'stop')
    return code

CODE=compile_machine()
# An edge is named by (label, zero_branch).
EDGES={}
for state,(op,i,dst,*z) in CODE.items():
    delta={'inc':1,'dec':-1,'stay':0}[op]
    EDGES[state,False]=(dst,delta if i==0 else 0,delta if i==1 else 0)
    if z:
        EDGES[state,True]=(z[0],0,0)

K=13
W=len(CODE)+len(EDGES)+1
L=2*W
H=K*W
incoming=defaultdict(list)
for e,(j,_,_) in EDGES.items():
    incoming[j].append(e)
col={};slot={};row={};pos=0
for j in CODE:
    col[j]=pos
    pos+=1
    for e in incoming[j]:
        slot[e]=pos
        pos+=1
for i,e in enumerate(EDGES):
    row[e]=i
states={v:k for k,v in col.items()}
inrow={v:k for k,v in row.items()}
inslot={v:k for k,v in slot.items()}

def chunks(distance):
    # Four successive layers, at most W-1 unit steps on each.
    return tuple(min(W-1,max(0,distance-i*(W-1))) for i in range(4))

def strip(start,distance):
    ans=[]
    for size in chunks(distance):
        ans.append((start%W,size))
        start-=size
    assert start>=-3*W and sum(chunks(distance))==distance
    return ans

horiz={};vert={}
for e,(j,dx,dy) in EDGES.items():
    start=col[e[0]]
    horiz[e]=strip(start,start+L-dx*W-slot[e])
    vert[e]=strip(row[e],row[e]+L-dy*W-(W-1))

def control(t,x,y,zx,zy):
    """Finite control. x,y are residues in [0,W), zx,zy are two booleans."""
    if t==0 and x in states:
        j=states[x]
        op,i,*_=CODE[j]
        zero=(op=='dec' and (zx if i==0 else zy))
        if y>row[j,zero]:
            return 'Y'
    if 1<=t<=4 and y in inrow:
        start,size=horiz[inrow[y]][t-1]
        if (start-x)%W<size:
            return 'X'
    if t in (5,7,9,11) and x in inslot:
        start,size=vert[inslot[x]][(t-5)//2]
        if (start-y)%W<size:
            return 'Y'
    if t==12 and x in inslot:
        return 'X'
    return 'A'

# Two small residue tests decode x,y modulo H on inputs 2^x 3^y.
P,Q=2,3
r,s=200383,601147
assert W==2569 and H==33397
assert pow(2,6,r)==64 and pow(3,6,r)==pow(64,28630,r)
assert pow(2,18,s)==262144 and pow(3,18,s)==pow(262144,12279,s)
def labels(a,m):
    v=1
    table={}
    for i in range(H):
        table[v]=i
        v=v*a%m
    assert len(table)==H and v==1
    return table
RX=labels(64,r)
RY=labels(262144,s)
INV=pow(L,-1,K)
DIFF=pow(28630-12279,-1,H)

def residues(n):
    a=RX.get(pow(n,6,r))
    b=RY.get(pow(n,18,s))
    if a is None or b is None:
        return None
    v=(a-b)*DIFF%H
    return (a-28630*v)%H,v

@lru_cache(maxsize=1)
def constants():
    return (P*Q)**L,P**K,Q**K,P**(3*H),Q**(3*H)

def branch(n):
    _,px,qy,tx,ty=constants()
    pair=residues(n)
    if pair is None:
        return 'A'
    u,v=pair
    if (u-v)%K:
        return 'A'
    t=(u*INV)%K
    x=((u-t*L)//K)%W
    y=((v-t*L)//K)%W
    act=control(t,x,y,t==0 and n%tx!=0,t==0 and n%ty!=0)
    if (act=='X' and n%px) or (act=='Y' and n%qy):
        return 'A'
    return act

def step(n):
    """The actual scalar function on positive integers."""
    if n<1:
        raise ValueError('positive integers only')
    a,px,qy,_,_=constants()
    act=branch(n)
    if act=='X':
        return n//px
    if act=='Y':
        return n//qy
    return n*a

def encode(j,X,Y):
    if min(X,Y)<0:
        raise ValueError('nonnegative counters only')
    return K*(L+W*X+col[j]), K*(L+W*Y+W-1)

def scalar(j,X,Y):
    x,y=encode(j,X,Y)
    return P**x*Q**y

def initial_exponents(a,b):
    if min(a,b)<0:
        raise ValueError('nonnegative inputs only')
    return encode(0,3**a*5**b,0)

def macro(j,X,Y):
    """Skip a full routing path. Return new state, counters, raw length."""
    op,i,*_=CODE[j]
    e=(j,op=='dec' and (X,Y)[i]==0)
    target,dx,dy=EDGES[e]
    return target,X+dx,Y+dy,K+2*L+col[j]-col[target]-W*(dx+dy)

def pair_step(x,y):
    """Two rational linear maps. The guard factors through a fixed modulus."""
    if min(x,y)<0:
        raise ValueError('nonnegative coordinates only')
    a,px,qy,_,_=constants()
    if x%px==0 and y%(a*qy)==0:
        if ((x%r!=0 and y%r==0 and branch(x)=='X') or
            (x%r==0 and y%r!=0 and branch(y//a)=='Y')):
            return x//px,y//(a*qy)
    return y,a*x

def micro(x,y):
    """One exact step on powers 2^x 3^y without forming the large integer."""
    t=(x*INV)%K
    assert (y-t*L)%K==0
    z=control(t,((x-t*L)//K)%W,((y-t*L)//K)%W,x<3*H,y<3*H)
    if z=='X':
        assert x>=K
        return x-K,y
    if z=='Y':
        assert y>=K
        return x,y-K
    return x+L,y+L

def check():
    count=0
    for e,(target,dx,dy) in EDGES.items():
        j,zero=e
        op,i,*_=CODE[j]
        X,Y=(0,0) if zero else (1,1)
        if zero:
            assert op=='dec'
        expected=encode(target,X+dx,Y+dy)
        length=macro(j,X,Y)[3]
        x,y=encode(j,X,Y)
        for t in range(length):
            if count%32771==0:
                assert residues(pow(2,x,r*s)*pow(3,y,r*s))==(x%H,y%H)
            x,y=micro(x,y)
            count+=1
        assert (x,y)==expected,(e,(x,y),expected)
    print(f'{len(EDGES)} paths and {count:,} individual exponent updates verified.')
    # Compare one to three raw two-coordinate steps against a scalar step.
    tested=set()
    for j in (0,22,'clear','stop'):
        for X,Y in ((0,0),(1,1)):
            x,y=encode(j,X,Y)
            last=None
            for _ in range(macro(j,X,Y)[3]):
                u,v=micro(x,y)
                kind=('X' if u<x else 'Y' if v<y else 'A')
                phase=x*INV%K
                if kind!=last and (kind,phase) not in tested:
                    n=(3**y)<<x
                    expected=step(n)
                    assert expected==(3**v)<<u
                    pair=(n,0)
                    for i in range({'X':1,'A':2,'Y':3}[kind]):
                        pair=pair_step(*pair)
                    assert pair==(expected,0)
                    tested.add((kind,phase))
                x,y=u,v
                last=kind
    print(f'{len(tested)} raw scalar/pair comparisons passed.')
    # A full period by exponent steps for the designated target.
    start=encode('stop',0,0)
    z=start
    for i in range(1,2*L+K+1):
        z=micro(*z)
        assert (z==start)==(i==2*L+K)
    print(f'Target exponents {start}, period {i}.')
    # Check every source instruction, testing all possible remainders.
    tests=0
    for j,inst in enumerate(U):
        r0,yes,*no=inst
        p=PRIMES[r0]
        for x in range(1,p+1 if no else 3):
            state,A,B=j,x,0
            for iteration in range(100000):
                state,A,B,_=macro(state,A,B)
                if isinstance(state,int) and B==0:
                    break
            expected=(yes,23*x*p) if not no else ((no[0],23*x) if x%p else (yes,23*x//p))
            assert (state,A,B)==(*expected,0)
            tests+=1
    print(f'{tests} register instruction checks passed.')

if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Run without -O to enable checks')
    print('Scalar formulas: 6^%d * n, n/2^%d, n/3^%d'%(L,K,K))
    print('Control states:',len(CODE),'edges:',len(EDGES))
    check()
