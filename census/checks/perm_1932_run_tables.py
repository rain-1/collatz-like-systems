"""Check both remaining-length tables used by the 95-run enumeration of T.

Run with the local round 8 cycle_equation directory as the sole argument.
The enumeration's C code supplies the values actually used to prune. An
independent integer calculation supplies sufficient upper bounds on run lengths.
"""
from array import array
from fractions import Fraction
from pathlib import Path
import subprocess
import sys
import tempfile


def log_interval(n, terms=40):
    """Bound ln(n) by the positive atanh series with an explicit tail."""
    z = Fraction(n - 1, n + 1)
    partial = 2 * sum(z**k / k for k in range(1, 2*terms, 2))
    k = 2*terms + 1
    return partial, partial + 2*z**k / (k*(1-z*z))


def load_tables(folder):
    wrapper = r'''
#define main enumeration_main
#include "enum_cycles.c"
#undef main
int main(void) {
    _Static_assert(sizeof(unsigned long long) == 8, "expected 64-bit table entries");
    build_rem2();
    printf("%d %d %d %llu\n", R0, BMAX, BN, DD);
    if (fwrite(REM, sizeof REM, 1, stdout) != 1) return 1;
    if (fwrite(REM2, sizeof REM2, 1, stdout) != 1) return 1;
    return 0;
}
'''
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp)
        source = path / "dump.c"
        source.write_text(wrapper)
        exe = path / "dump"
        subprocess.run(["cc", "-O2", "-std=gnu11", "-I", str(folder),
                        str(source), "-lm", "-o", str(exe)], check=True)
        header, data = subprocess.check_output([exe]).split(b"\n", 1)
    runs, bits, back_bits, divisor = map(int, header.split())
    if (runs, divisor) != (95, 1):
        raise ValueError("expected the 95-run tables for the original permutation")
    values = array("Q")
    values.frombytes(data)
    size = (runs+1)*(bits+1)
    if values.itemsize != 8 or len(values) != size*(back_bits+2):
        raise ValueError("unexpected table dimensions")
    return runs, bits, back_bits, values[:size], values[size:]


def check(folder):
    runs, max_bits, max_back, one_sided, two_sided = load_tables(folder)
    # All log-heights below are in units of 1/scale. These integers enclose
    # theta = log_2(3), with strict verification using only rational numbers.
    scale = 10**18
    lo = 1584962500721156181
    hi = lo + 1
    l2, u2 = log_interval(2)
    l3, u3 = log_interval(3)
    if not lo*u2 < scale*l3 or not scale*u3 < hi*l2:
        raise ArithmeticError("theta enclosure failed")

    past = {}
    for b in range(1, max_back+1):
        u = b*scale
        caps = []
        for _ in range(runs+1):
            caps.append(u//lo)
            u += (u//scale)*(hi-scale)
        past[b] = caps

    for b in range(max_bits+1):
        u = b*scale
        future = []
        for _ in range(runs):
            future.append(u//lo)
            u += (u//lo)*(2*scale-lo)
        total = 0
        for r in range(runs+1):
            if one_sided[r*(max_bits+1)+b] < total:
                raise ArithmeticError(f"underestimate in REM at {(r,b)}")
            if r < runs:
                total += future[r]
        for end_bits, backward in past.items():
            best = 0
            for r in range(runs+1):
                # For exactly r runs, the ith start is bounded by both
                # chains. Keep the maximum over all admissible run counts.
                total = sum(min(future[i], backward[r-i]) for i in range(r))
                best = max(best, total)
                index = (r*(max_bits+1)+b)*(max_back+1)+end_bits
                if two_sided[index] < best:
                    raise ArithmeticError(f"underestimate in REM2 at {(r,b,end_bits)}")
    size = (runs+1)*(max_bits+1)
    print(f"All {size:,} one-sided and {size*max_back:,} two-sided entries dominate the integer bounds.")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("usage: python perm_1932_run_tables.py PATH_TO_CYCLE_EQUATION")
    check(Path(sys.argv[1]).resolve())
