"""List the elements of the window W8 = {T^i(8): -NSTEP <= i <= NSTEP} with at most CAP bits,
and report the minimum bit length of the iterates with |i| in (last listed index, NSTEP].
usage: gen_w8small.py NSTEP CAP OUT"""
import sys
NSTEP, CAP, OUT = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
def T(n):
    q, r = divmod(n, 3); return 2*q if r == 0 else (4*q+1 if r == 1 else 4*q+3)
def Ti(n):
    if n % 2 == 0: return 3*n//2
    q, r = divmod(n, 4); return 3*q+1 if r == 1 else 3*q+2
rows = []
for name, f in (("fwd", T), ("bwd", Ti)):
    x = 8; last = 0; mn_after = None
    track = []
    for i in range(1, NSTEP + 1):
        x = f(x)
        b = x.bit_length()
        track.append(b)
        if b <= CAP:
            rows.append((b, x & ((1 << 64) - 1))); last = i
    tail = min(track[last:]) if last < NSTEP else None
    print(name, "last index with <= %d bits: %d; min bits over (%d, %d]: %s; final bits %d" % (CAP, last, last, NSTEP, tail, x.bit_length()))
rows.append((4, 8))
with open(OUT, "w") as fo:
    for b, l in rows: fo.write("%d %x\n" % (b, l))
print("listed", len(rows))
