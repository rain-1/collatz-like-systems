#!/usr/bin/env python3
"""Run every check in this folder. Exit 0 iff all exit 0.

    python3 check.py          # quick (about 10 s)
    python3 check.py --full   # also the larger small-automaton census (minutes)
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
runs = [["check_cylinders.py"], ["check_neighbours.py"],
        ["check_small_automata.py"] + ([] if "--full" in sys.argv else ["--quick"])]
bad = 0
for r in runs:
    p = subprocess.run([sys.executable, os.path.join(HERE, r[0])] + r[1:])
    print(f"== {' '.join(r)}: exit {p.returncode}")
    bad += p.returncode != 0
sys.exit(1 if bad else 0)
