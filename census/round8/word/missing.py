# find the length-n factors of a ternary word that do not occur (n with p(n) = 3^n - small)
import sys, numpy as np
w = np.fromfile(sys.argv[1], dtype=np.uint8).astype(np.int64)
n = int(sys.argv[2])
code = np.zeros(len(w) - n + 1, dtype=np.int64)
for t in range(n):
    code = code * 3 + w[t:len(w) - n + 1 + t]
seen = np.zeros(3**n, dtype=bool); seen[code] = True
miss = np.nonzero(~seen)[0]
def s(c):
    d = []
    for _ in range(n): d.append(c % 3); c //= 3
    return ''.join(map(str, d[::-1]))
print(n, len(miss), [s(int(c)) for c in miss[:20]])
