#!/usr/bin/env python3
"""Compile small_automata.c and run the exhaustive small-automaton census.

For each configuration, every complete DFA with the given number of states in
the given base and reading order, with every accepting set, is tested for
forward closure under G on [1, N]. The survivors must be (on [1, N]) a union U
of the four known cycles or its complement, which is what the Main Theorem of
rigidity_theorem.md predicts. Any other survivor makes the run exit 1.

A self-test first replaces G by n -> n+2. There the odd numbers are a
nontrivial forward-closed set, so the program must report nontrivial survivors.
That run must exit 1, which shows the classification can fail.

EVIDENCE only: closure is tested on a finite window, and the bound on states
is small. The theorem itself is proved in rigidity_theorem.md.

usage: python3 check_small_automata.py [--quick]
"""
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
QUICK = [("2", "3", "0", "4096"), ("2", "3", "1", "4096"), ("3", "3", "0", "6561"),
         ("3", "3", "1", "6561"), ("6", "2", "0", "7776"), ("6", "2", "1", "7776")]
FULL = QUICK + [("2", "4", "0", "16384"), ("2", "4", "1", "16384"), ("3", "3", "0", "19683"),
                ("4", "3", "0", "16384"), ("9", "2", "0", "6561"),
                ("3", "4", "0", "6561")]
# Base 12 with 2 states and base 2 with 5 states were started but did not
# finish within 25 minutes, so they are not part of the census.


def main():
    cfgs = QUICK if "--quick" in sys.argv else FULL
    tmp = tempfile.mkdtemp()
    exe = os.path.join(tmp, "sa")
    subprocess.run(["gcc", "-O2", "-o", exe, os.path.join(HERE, "small_automata.c")], check=True)
    st = subprocess.run([exe, "2", "2", "0", "4096", "1"], capture_output=True, text=True)
    if st.returncode != 1:
        print("FAIL self-test (n -> n+2) did not report a nontrivial survivor")
        return 1
    print("PASS self-test: n -> n+2 yields nontrivial survivors (exit 1 as required)")
    bad = 0
    for cfg in cfgs:
        r = subprocess.run(["nice", exe, *cfg], capture_output=True, text=True)
        line = r.stdout.strip().splitlines()[-1]
        print(("PASS " if r.returncode == 0 else "FAIL ") + line)
        bad += r.returncode != 0
    print("ALL PASS" if not bad else "FAILURES")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
