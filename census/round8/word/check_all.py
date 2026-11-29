"""Run every exact check of this folder.  Exit 0 iff all pass.
Needs data/s8.* (created by ./gen 8 8000000 data/s8, about 3 minutes; done here if missing)."""
import os, subprocess, sys
here = os.path.dirname(os.path.abspath(__file__))
PY = sys.executable
def run(cmd, must=None):
    r = subprocess.run(cmd, cwd=here, capture_output=True, text=True)
    good = (r.returncode == 0) and (must is None or must in r.stdout)
    print(('PASS ' if good else 'FAIL ') + ' '.join(cmd[1:] if cmd[0] == PY else cmd))
    if not good:
        print(r.stdout[-3000:], r.stderr[-3000:])
    return good
ok = True
for src, exe in (('gen.c', 'gen'), ('wordstats.c', 'wordstats')):
    ok &= run(['gcc', '-O2', '-o', exe, src, '-lgmp'])
if not os.path.exists(os.path.join(here, 'data', 's8.end')):
    os.makedirs(os.path.join(here, 'data'), exist_ok=True)
    ok &= run(['nice', './gen', '8', '8000000', 'data/s8'])
ok &= run([PY, 'windows.py'], 'pairwise distinct')
ok &= run([PY, 'transducer.py'], 'ALL OK')
ok &= run([PY, 'phases.py'], 'ALL OK')
ok &= run([PY, 'check_words.py'], 'ALL OK')
ok &= run([PY, 'closure.py'], 'every period L < 18749325 is excluded')
ok &= run([PY, 'closure.py', '--mutate'], 'mutation detected')
ok &= run([PY, 'closure_indep.py'], 'agrees with closure.py: True')
print('ALL CHECKS PASS' if ok else 'SOME CHECK FAILED')
sys.exit(0 if ok else 1)
