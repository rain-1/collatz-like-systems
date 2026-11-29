"""EVIDENCE only. Asymmetric 3:2 permutations of Z: falling centre 0 (slope 2/3),
rising centres u, v (slope 4/3), u, v prime to 6, u+v = 0 mod 12, u != -v, gcd(u,v)=1.
R(x) = e + lam*(x-e) for the centre e = x mod 3.  For each, iterate seeds |x| <= 100
for up to 3000 steps; report cycles found and seeds with no return."""
from math import gcd
def make(u,v):
    E={0:(0,2),u%3:(u,4),v%3:(v,4)}
    def R(x):
        e,m=E[x%3]; y=e*3+m*(x-e); assert y%3==0; return y//3
    return R
rows=[]
for u in range(-13,14):
    for v in range(u+1,14):
        if u%2==0 or v%2==0 or u%3==0 or v%3==0 or (u+v)%12 or u==-v or gcd(u,v)!=1: continue
        R=make(u,v); cyc=set(); open_=[]; mins=set()
        for s in range(-100,101):
            if s in cyc: continue
            x=s; path=[s]
            for _ in range(3000):
                x=R(x); 
                if x==s: break
                path.append(x)
            else:
                open_.append(s); continue
            cyc|=set(path); mins.add(min(path,key=abs))
        rows.append((u,v,len(mins),len(open_)))
        print(f"u={u:4d} v={v:4d} cycles(seeds |x|<=100)={len(mins):3d} seeds without return={len(open_):3d}")
