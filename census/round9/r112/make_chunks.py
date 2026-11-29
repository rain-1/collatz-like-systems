#!/usr/bin/env python3
"""Write chunks.txt: a partition of [2, NMAX+1) into half-open chunks "ID LO HI".

[2, 10^11 + 2)       in 100 chunks of 10^9   (the slowest part; boundaries equal those of round8 runs/r95)
[10^11 + 2, NMAX+1)  in chunks of 5*10^9    (boundaries are also r95 boundaries up to 112*10^9 + 2)
Measured single-core cost (validation/): about 3.2 min for the first 10^9 chunk, about 5 to 6 min
for a 5*10^9 chunk, so every chunk stays well under 20 minutes.
usage: python3 make_chunks.py [tables_112.h] > chunks.txt
"""
import re, sys
hdr = open(sys.argv[1] if len(sys.argv) > 1 else "tables_112.h").read()
NMAX = int(re.search(r"#define NMAX (\d+)ULL", hdr).group(1))
END = NMAX + 1
bounds = [2]
while bounds[-1] < 10 ** 11 + 2:
    bounds.append(bounds[-1] + 10 ** 9)
while bounds[-1] < END:
    bounds.append(min(bounds[-1] + 5 * 10 ** 9, END))
assert bounds[-1] == END and all(a < b for a, b in zip(bounds, bounds[1:]))
for i, (a, b) in enumerate(zip(bounds, bounds[1:])):
    print("%03d %d %d" % (i, a, b))
