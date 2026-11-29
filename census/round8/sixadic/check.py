"""Run every check of this folder (quick mode, about 10 seconds). Exit 0 iff all pass.

Each component exits nonzero on failure; four mutation tests confirm that the checks can fail
(the fourth, added after REFEREE1, is revision1_check.py --mutate).
Long runs whose outputs are stored in out/ are re-verified by reading them (census_D.py) and by
re-running reduced versions here.
"""
import subprocess, sys, os

os.chdir(os.path.dirname(os.path.abspath(__file__)))
PY = sys.executable
fails = []


def run(name, cmd, expect=0, must_contain=()):
    p = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    out = p.stdout + p.stderr
    ok = (p.returncode == expect) and all(s in out for s in must_contain)
    print(("PASS " if ok else "FAIL ") + name)
    if not ok:
        print(out[-2000:]); fails.append(name)
    return out


run("compile", "gcc -O3 -fopenmp -o words words.c -lm && gcc -O3 -fopenmp -o cyclesD cyclesD.c -lm && "
    "gcc -O3 -fopenmp -o cyclesG cyclesG.c -lgmp -lm && gcc -O2 -o cocycle cocycle.c -lgmp -lm && "
    "gcc -O3 -fopenmp -o minima minima.c -lgmp -lm")
run("six-adic exact checks (Thms 1, 2, Prop 5.1, Lemma 1.2, Thm 8 densities)", f"{PY} sixadic_check.py")
run("MUTATION: non-bijective branch must fail check 1", f"{PY} sixadic_check.py --mutate", expect=1)
run("ladder bounds for mu(W), Monte Carlo through the map, int_W Z = 1", f"{PY} ladder.py 400")
run("window-shadow identity (exact, B+F <= 60) and spectrum to L = 400", f"{PY} window_shadows.py 400")
run("integers in W_H, H = 600", f"{PY} integers_W.py 600 600")
# cycle classifications: reduced reruns compared with the stored complete runs
out = run("T: cycles of period <= 664 are the four known ones", "./cyclesG 1 664",
          must_contain=("CYC 1 1 1 1", "CYC 1 2 2 1", "CYC 1 4 5 3", "CYC 1 44 12 7", "DONE 1 49256 4"))
stored = {}
for line in open("out/cyclesD_L200_D1000.txt"):
    t = line.split()
    if t[0] in ("CYC", "MIX") and int(t[1]) <= 61: stored.setdefault(int(t[1]), set()).add(line.strip())
o = subprocess.run("./cyclesD 200 61", shell=True, capture_output=True, text=True).stdout
new = {}
for line in o.splitlines():
    t = line.split()
    if t[0] in ("CYC", "MIX"): new.setdefault(int(t[1]), set()).add(line.strip())
ok = new == stored
print(("PASS " if ok else "FAIL ") + "cyclesD rerun for D <= 61 equals stored census")
if not ok: fails.append("cyclesD rerun")
# mutation: shrink the minimum bound -> the 44-cycle must be missed (the bound is what makes it complete)
src = open("cyclesD.c").read().replace("mb[L] = (int64_t)(best * 1.000001L) + 2;", "mb[L] = (int64_t)(best * 0.004L) + 2;")
open("scratch/cyclesD_mut.c", "w").write(src)
o = subprocess.run("gcc -O2 -fopenmp -o scratch/cyclesD_mut scratch/cyclesD_mut.c -lm && scratch/cyclesD_mut 200 1 1", shell=True, capture_output=True, text=True).stdout
ok = "CYC 1 44 12" not in o
print(("PASS " if ok else "FAIL ") + "MUTATION: a too-small minimum bound loses the 44-cycle")
if not ok: fails.append("cyclesD mutation")
# words: small rerun, integer points and consistency with stored long run
o = run("word enumeration L <= 14: integer periodic points", "./words 14 200", must_contain=("INT 12 44", "INT 12 -111"))
bad = [l for l in o.splitlines() if l.startswith("INT") and abs(int(l.split()[2])) not in
       {0, 1, 2, 3, 4, 5, 6, 7, 9, 44, 59, 62, 66, 70, 74, 79, 83, 93, 99, 105, 111}]
ret = [l for l in o.splitlines() if l.startswith("RET")]
ok = not bad and not ret
print(("PASS " if ok else "FAIL ") + "no unexpected integer periodic point and no return of 8 for L <= 14")
if not ok: fails.append("words small")
# compare the record values only (ties between words may be broken differently by the threads)
st = [tuple(l.split()[:3]) for l in open("out/words_L22_D1000.txt") if l.startswith(("SHAD", "JOINT")) and int(l.split()[1]) <= 14]
nw = [tuple(l.split()[:3]) for l in o.splitlines() if l.startswith(("SHAD", "JOINT")) and int(l.split()[1]) <= 14]
ok = sorted(st) == sorted(nw)
print(("PASS " if ok else "FAIL ") + "shadow records L <= 14 equal stored L <= 22 run")
if not ok: fails.append("words vs stored")
run("census of T_D vs word enumeration (stored complete runs) and heuristic test", f"{PY} census_D.py")
o = run("cocycle of 8, 20000 steps", "./cocycle 8 20000 5000",
        must_contain=("returnF -1 returnB -1", "n=0 (seed lies in the horizon-N wandering set W_N)", "F 20000 1043.013210 0.024806846"))
o = run("cocycle of 44 detects the cycle", "./cocycle 44 1000 500", must_contain=("returnF 12 returnB 12", "argmin of S on [-N,N]: forward"))
o = run("orbit minima to 1e5 (H = 1000)", "./minima 100000 1000", must_contain=("X 100000 H 1000 realminima 4995 (0.049950) cocycleW_H 4995 (0.049950) differ 0",))
run("revision after REFEREE1: Thm 3(d) counterexample, defect-1 words, T_D densities, T_5137 run", f"{PY} revision1_check.py")
run("MUTATION: linear target must break the sqrt-divergence test of revision1_check.py", f"{PY} revision1_check.py --mutate", expect=1)
print("ALL CHECKS PASSED" if not fails else f"FAILED: {fails}")
sys.exit(0 if not fails else 1)
