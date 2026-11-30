# Round 9, r112: cycles of the 1932 permutation with at most 112 runs (prepared job, 29 Nov 2026)

T(3q) = 2q, T(3q+1) = 4q+1, T(3q+2) = 4q+3. This folder extends Theorem A of
`../../round8/cycle_equation/` (all positive cycles with at most 95 runs) to **at most 112 runs**.
The method, the lemmas and the enumerator are unchanged. Only the run cap R0 and the range of
candidate minima are larger. **The full job finished on 30 Nov 2026: all 504 chunks, no new cycle (see the last section).**

## What the finished job proves

**Theorem A(112).** Every cycle of T in the positive integers other than (1) that has at most 112
runs is (2 3), (4 5 7 9 6) or the 12-cycle through 44. This holds provided the full run finds no
other cycle. If it does find one, `verify_r112.py` prints the list it found instead.

*Proof outline.* This is the same proof as round8 Theorem A, with 95 replaced by 112.
- Lemmas M, Λ and G and Matveev's theorem (BMS 2006, Thm 9.4) give the bound of Theorem A1: an
  r-run cycle has period L <= Lmax(r) and minimum <= N0(r).
- For r <= 112 the largest bound is NMAX = max N0(r) = **2,116,332,363,182**. It is attained at
  r = 112, through the convergent denominator q = 397,573,379, with Lmax(112) = 5.11·10^18.
- `enum112` follows every candidate minimum n <= NMAX with 3 ∤ n (1.41·10^12 values) run by run,
  using exact 128-bit heights. It stops when the orbit drops below n, returns to n, completes 112
  runs, or provably cannot reach the least admissible period.

Corollary (iteration-free). A cycle through 8 has at least 113 runs. This does **not** advance the
question of the orbit of 8. Round8 Theorem C (direct iteration) already gives at least 193,746,884
runs. The value of the result is as the T-analogue of the Simons–de Weger m-cycle theorems.

N0(r) for the new r: N0(95) = 112,868,648,266 (unchanged). From r = 96 on, the next convergent
397,573,379 becomes admissible. N0 then jumps to 1.81·10^12 and grows linearly, up to
N0(112) = 2,116,332,363,182.

## Files

| file | role |
|---|---|
| `cf.py`, `bounds.py`, `gen_tables.py` | copied unchanged from round8 (continued fraction, Lb/Γ/Matveev/N0, table generator) |
| `tables_112.h`, `tables_95.h` | `python3 gen_tables.py 112` and `... 95`. The 95 header is byte-identical to round8's |
| `enum_cycles.c` | round8 enumerator. Only two changes: the header is chosen at compile time (`-DTABLES`) and there is an argc check |
| `enum112`, `enum95` | the compiled binaries (commands below) |
| `dump_rem2.c`, `check_rem2.py` | REM2 table samples against exact decimals (check_rem2 now takes the sample file as an argument) |
| `check_bounds.py` | soundness of the r <= 112 tables (see Validation) |
| `make_chunks.py` → `chunks.txt` | the partition of [2, NMAX+1) into 504 chunks |
| `run_r112.sh` | resumable driver |
| `verify_r112.py` | final check, coverage and theorem statement |
| `progress.txt`, `out/` | job state: DONE records and finished chunk outputs |
| `validation/` | r95 reproduction, probes, timing (`validation/timing.txt`), REM2 sample, check_bounds output |

Build (already done; repeat only if the binaries are missing):

    ulimit -v 4000000; nice gcc -O2 -Wall -DTABLES='"tables_112.h"' -o enum112 enum_cycles.c -lm
    ulimit -v 4000000; nice gcc -O2 -Wall -DTABLES='"tables_95.h"'  -o enum95  enum_cycles.c -lm
    ulimit -v 4000000; nice gcc -O2 -DTABLES='"tables_112.h"' -o dump_rem2_112 dump_rem2.c -lm

## Chunks

- [2, 10^11+2) is split into 100 chunks of 10^9. This part is slow because few small candidates
  get pruned. The first chunk takes about 3 min.
- [10^11+2, NMAX+1) is split into 404 chunks of 5·10^9, about 5–6 min each. The last chunk is
  partial (1.33·10^9).
- All boundaries below 112·10^9+2 coincide with round8's r95 chunk boundaries.

## How to run

All commands are run from this folder. Each enumerator is started as
`ulimit -v 2000000; nice -n 19 <folder>/enum112 LO HI`, and at most 4 run at a time (`-j N`, N <= 4).
Each process uses about 8 MB.

| action | command |
|---|---|
| start in the background (detached, survives logout) | `./run_r112.sh start` (or `start -j 2`) |
| start in the foreground | `./run_r112.sh run` (Ctrl-C stops it, finished chunks are kept) |
| progress and projected remaining time | `./run_r112.sh status`, or `python3 verify_r112.py --partial` |
| graceful stop (running chunks finish, at most ~7 min) | `./run_r112.sh stop` |
| immediate stop (running chunks are discarded) | `./run_r112.sh kill` |
| resume | `./run_r112.sh start` again: finished chunks are skipped |
| run selected chunks only | `./run_r112.sh only 001 002` |
| final verification | `python3 verify_r112.py` (exit 0 = theorem proved) |

The log is `driver.log`. Only one driver can run at a time (`driver.lock`).

How resuming works:
- When a chunk finishes, its output is renamed from `out/out_ID.txt.part` to `out/out_ID.txt`.
- One line is then appended to `progress.txt` (under flock):
  `DONE ID LO HI SHA256 drop= full= prune= overflow= cycles= secs= date=`.
- A chunk counts as done only if its last DONE line, the file's SHA-256 and its `RANGE LO HI` line
  all agree. A killed, failed, tampered or half-written chunk is therefore simply run again.
- Stopping at any moment loses at most the chunks that are running at that moment.

## Verification (`verify_r112.py`)

The script checks the following, in order:

1. NMAX in the header equals max N0(r) from bounds.py, and `check_bounds.py` passes.
2. `chunks.txt` partitions [2, NMAX+1).
3. Each chunk's output passes these checks:
   - its checksum matches its DONE record;
   - its `RANGE LO HI` line equals the chunk's LO and HI;
   - drop+full+prune+overflow+cycles equals #{n in [LO,HI): 3 ∤ n}, and so does the sum of HIST;
   - the CYCLE and OVERFLOW lines agree with the counts.
4. Coverage, recomputed from the RANGE lines alone, has no gap and no overlap from 2 to NMAX+1.
5. Every OVERFLOW n (none expected; the round8 guard at 2^125 never fired) is rerun in exact Python
   integers without pruning.
6. Every reported cycle is rechecked by exact iteration (minimum, runs, period).
7. Every chunk that is a union of r95 chunks is compared with round8. The cycles must be equal, and
   drop112 >= drop95 and prune112 <= prune95 + full95 must hold, because larger R0 only weakens the
   pruning.

When everything passes, the script prints the theorem. `python3 verify_r112.py --selftest` builds
a small synthetic job and checks that six mutations are detected: an uncovered tail, a missing
record, a tampered output, an overlap, a gap and a removed cycle line.

## Validation done here (all under `ulimit -v 4000000; nice`, one process at a time)

- **Tables.** `check_bounds.py` exits 0 (`validation/check_bounds.out`). It checks:
  - both headers are regenerated byte-identically;
  - an independent recomputation of N0(r) gives exactly the same N0(r) and limiting q for
    96 <= r <= 112, and the same NMAX. That recomputation uses round8 REFEREE1's integer-series θ
    interval, fixed-point Lb and bisection Matveev cutoff, copied verbatim;
  - THR/QK are sound for R0 = 112 (n > THR[k] ⇒ ||q_kθ|| > 224/((n−1) ln 2), and each QK is at most
    the next convergent);
  - 304 REM entries dominate the exact forward chain, and 400 REM2 samples dominate exact decimals;
  - three mutations are detected.
- **Old results.** `enum95`, rebuilt from this folder's source, reproduces the round8 r95 chunks
  [2, 10^9+2), [57·10^9+2, 58·10^9+2) and [112·10^9+2, NMAX95+1) byte for byte.
- **New job on the old range.** `enum112` on chunks 000, 057 and 100 finds the same cycles as r95
  and satisfies the monotonicity relations of check 7.
- **Sample.** Chunks 000, 057, 100, 300 and 503 ran through the real driver. Total 1075 s, with
  0 overflows and cycles 2, 4, 44 only. `verify_r112.py --partial` exits 0.
- **Driver.** Tested on a scratch copy: background start, `kill` mid-chunk (no enumerator left,
  partial files removed), graceful `stop`, resume, detection of a tampered output (re-run), and
  skipping of finished chunks.

Measured cost (details in `validation/timing.txt`):

| range | seconds per 10^8 candidates (single core, shared machine) |
|---|---|
| n near 2 | 18 |
| n near 10^10 | 11.5 |
| n near 10^11 | 7 |
| 5·10^11 to NMAX | 6.0–6.2 (chunk 100 at 1.0·10^11: 7.2) |

| quantity | value |
|---|---|
| projected total | about 37–44 CPU-hours (1.5–1.8 CPU-days) |
| wall time with 4 free cores | about 10–11 h; more if the machine is loaded |
| remaining after the validation sample (`status`) | 41.3 CPU-h, about 10.3 h wall at 4 processes |

The 3 CPU-days estimate in round8's README was pessimistic.

## Where the full job is running (3 Dec 2026)

The full job was started on the LAN machine `snake` (user `snake`, 8 cores) in `~/collatz-r112`,
detached (`./run_r112.sh start -j 4`), with the enumerator compiled there. Chunk 057 was re-run on
that machine first and reproduced the recorded SHA-256 exactly. To check on it:
`ssh snake@192.168.50.190 'cd ~/collatz-r112 && ./run_r112.sh status'`. It does not restart by
itself after a reboot; `./run_r112.sh start -j 4` resumes from the finished chunks. When all 504
chunks are done, run `python3 verify_r112.py` there and copy `progress.txt` and `out/` back here.

## Result (30 Nov 2026)

The job finished on `snake`: 504 of 504 chunks, all 1,410,888,242,121 candidate minima covered,
0 overflows. The only cycles found are the known ones with minima 2, 4 and 44. `progress.txt` and
`out/` were copied back here and `python3 verify_r112.py` was run in this folder: exit 0, no
errors, 102 chunks compared with round8's r95 outputs, and it prints Theorem A(112) unconditionally.

Two caveats.
- The verification must be run here, not on snake: `check_bounds.py` reads round8 files that were
  not copied there.
- snake has no `bc`, so every DONE record made there has `secs=0.0` and the "measured CPU-h" line
  of the verifier is meaningless. Counts and checksums are unaffected. Wall time was about 16.5
  hours with 4 processes.

Novelty: by the literature check (`../literature/cycles_95.md`), cycles with at most 9 local
minima were already classified by Simons (2008). This result is new for cycles with at most 112
runs and 10 to 56 local minima.
