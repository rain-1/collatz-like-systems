# compressibility of ternary words: pack 5 letters per byte (base 243) and compress
import sys, subprocess, numpy as np, math
for fn in sys.argv[1:]:
    w = np.fromfile(fn, dtype=np.uint8).astype(np.int64)
    n = len(w) - len(w) % 5
    p = (((w[0:n:5]*3 + w[1:n:5])*3 + w[2:n:5])*3 + w[3:n:5])*3 + w[4:n:5]
    raw = p.astype(np.uint8).tobytes()
    freq = np.bincount(w, minlength=3) / len(w)
    H = -sum(f*math.log2(f) for f in freq if f > 0)
    res = []
    for cmd in (['xz', '-9e', '-c'], ['bzip2', '-9', '-c'], ['zstd', '--ultra', '-22', '-c']):
        out = subprocess.run(cmd, input=raw, capture_output=True).stdout
        res.append((cmd[0], 8*len(out)/n))
    print(fn, 'letters', n, 'H0 %.5f bits/letter' % H, ' '.join('%s %.5f' % r for r in res))
