#!/bin/sh
# all cycles of T_D with min > D and <= 20 runs, for D prime to 6, 5 <= D <= 97
cd "$(dirname "$0")/.."
for D in $(seq 5 2 97); do
  if [ $((D % 3)) -eq 0 ]; then continue; fi
  python3 gen_tables.py 20 $D > siblings/tables.h
  cp siblings/tables.h siblings/enum_tables.h
  sed 's/#include "tables.h"/#include "siblings\/tables.h"/' enum_cycles.c > siblings/enum_D.c
  gcc -O3 -march=native -I. -o siblings/enum_D siblings/enum_D.c -lm
  ./siblings/enum_D 0 100000000000 | grep -E "CYCLE|RANGE" | sed "s/^/D=$D /"
done
