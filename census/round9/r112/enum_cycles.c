/* Exhaustive search for cycles of the 1932 permutation with at most R0 runs (Theorem A, step 3).
 *
 * Sibling maps: T_D(y) = D T(y/D) on integers (D prime to 6; D = 1 is T itself), centres 0, D, -D.
 * Searches cycles whose minimum exceeds D.
 * For every n in [D+1, NMAX] with n % 3 != 0 (the minimum of a cycle is the start of a rising run),
 * follow the orbit of n run by run:
 *   - height < n at a run end  -> n is not the minimum of its cycle: discard;
 *   - height == n              -> a cycle with minimum n: print it;
 *   - R0 runs done             -> any cycle through n as minimum has > R0 runs: discard;
 *   - steps + REM[R0-t][bits] < Llo(n) -> the period cannot reach the least admissible length: discard.
 * Inside a run the heights are monotone, so checking at run ends suffices.
 * Overflow (height >= 2^125) is reported; the driver then re-checks those n with big integers.
 *
 * usage: enum_cycles LO HI     (searches LO <= n < HI, clipped to [2, NMAX])
 * The output ends with the RANGE and HIST lines; a file without the RANGE line is incomplete.
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
/* round9/r112: the table header is chosen at compile time, e.g. -DTABLES='"tables_112.h"'.
 * No other change to the search logic relative to round8/cycle_equation/enum_cycles.c. */
#ifndef TABLES
#error "compile with -DTABLES='\"tables_112.h\"' (or tables_95.h)"
#endif
#include TABLES

typedef unsigned __int128 u128;
#include <math.h>
/* REM2[rho][bx][bn]: max over rho' <= rho of sum_{i<rho'} K(min(uF_i(bx), uB_{rho'-i}(bn))):
 * the remaining rho' runs start at the current height x < 2^bx (forward chain) and end at the
 * minimum n < 2^bn (backward chain, Lemma G).  long double, inflated by 1e-12 relative. */
#define BN 48
static unsigned long long REM2[R0 + 1][BMAX + 1][BN + 1];
static void build_rem2(void) {
    const long double TH = 1.5849625007211561814537389439478165087598L * (1 + 1e-15L);
    const long double THL = 1.5849625007211561814537389439478165087598L * (1 - 1e-15L);
    const long double CAPU = 1e18L;
    static long double uF[R0 + 2], uB[R0 + 2];
    for (int bx = 0; bx <= BMAX; bx++) for (int bn = 1; bn <= BN; bn++) {
        uF[0] = bx; uB[0] = bn;
        for (int i = 1; i <= R0; i++) {
            long double u = uF[i - 1];
            uF[i] = u >= CAPU ? CAPU : (u + floorl(u / THL) * (2 - THL)) * (1 + 1e-12L);
            u = uB[i - 1];
            uB[i] = u >= CAPU ? CAPU : (u + floorl(u) * (TH - 1)) * (1 + 1e-12L);
        }
        unsigned long long best = 0;
        REM2[0][bx][bn] = 0;
        for (int rp = 1; rp <= R0; rp++) {
            long double tot = 0;
            for (int i = 0; i < rp; i++) {
                long double m = uF[i] < uB[rp - i] ? uF[i] : uB[rp - i];
                tot += floorl(m / THL);
            }
            unsigned long long v = tot > 4e18L ? 4000000000000000000ULL : (unsigned long long)tot;
            if (v > best) best = v;
            REM2[rp][bx][bn] = best;
        }
    }
}

static inline int bits128(u128 x) {
    uint64_t hi = (uint64_t)(x >> 64), lo = (uint64_t)x;
    if (hi) return 128 - __builtin_clzll(hi);
    if (lo) return 64 - __builtin_clzll(lo);
    return 0;
}

int main(int argc, char **argv) {
    if (argc != 3) { fprintf(stderr, "usage: %s LO HI\n", argv[0]); return 2; }
    unsigned long long LO = strtoull(argv[1], 0, 10), HI = strtoull(argv[2], 0, 10);
    if (LO < DD + 1) LO = DD + 1;
    if (HI > NMAX + 1) HI = NMAX + 1;
    const u128 INV3 = ((u128)0xAAAAAAAAAAAAAAAAULL << 64) | 0xAAAAAAAAAAAAAAABULL; /* 3^-1 mod 2^128 */
    const u128 LIM3 = (~(u128)0) / 3;
    unsigned long long nfull = 0, ndrop = 0, nprune = 0, nover = 0, ncyc = 0;
    unsigned long long hist[R0 + 2];
    for (int i = 0; i <= R0 + 1; i++) hist[i] = 0;
    build_rem2();
    int kidx = 0;
    for (unsigned long long n = LO; n < HI; n++) {
        if (n % 3 == 0) continue;
        while (n > THR[kidx]) kidx++;
        unsigned long long llo = QK[kidx];
        int bn = 64 - __builtin_clzll(n + DD);
        u128 x = n;
        unsigned long long steps = 0;
        int t = 0, status = 0;
        while (1) {
            /* one run */
            uint64_t m3 = ((uint64_t)(x >> 64) % 3 + (uint64_t)x % 3) % 3;
            int c = (m3 == 0) ? 0 : (m3 == DD % 3 ? 1 : -1);
            u128 y = (c == 1) ? x - DD : (c == -1 ? x + DD : x);
            int k = 0;
            if ((y >> 64) == 0) {
                uint64_t y6 = (uint64_t)y;
                while (1) {
                    uint64_t q = y6 * 0xAAAAAAAAAAAAAAABULL;
                    if (q > 0x5555555555555555ULL) break;
                    y6 = q; k++;
                }
                y = y6;
            } else
            while (1) {
                u128 q = y * INV3;
                if (q > LIM3) break;
                y = q;
                k++;
            }
            int sh = (c == 0) ? k : 2 * k;
            if (bits128(y) + sh > 125) { status = 3; break; }
            y <<= sh;
            x = (c == 1) ? y + DD : (c == -1 ? y - DD : y);
            steps += k;
            t++;
            if (x < n) { status = 1; break; }
            if (x == n) { status = 4; break; }
            if (t >= R0) { status = 2; break; }
            int b = bits128(x + DD);
            unsigned long long rem = REM[R0 - t][b];
            if (b <= BMAX && bn <= BN && REM2[R0 - t][b][bn] < rem) rem = REM2[R0 - t][b][bn];
            if (steps + rem < llo) { status = 5; break; }
        }
        hist[t]++;
        if (status == 1) ndrop++;
        else if (status == 2) nfull++;
        else if (status == 5) nprune++;
        else if (status == 3) { nover++; printf("OVERFLOW %llu\n", n); }
        else if (status == 4) { ncyc++; printf("CYCLE min=%llu runs=%d period=%llu\n", n, t, steps); }
    }
    printf("RANGE %llu %llu drop=%llu full=%llu prune=%llu overflow=%llu cycles=%llu\n",
           LO, HI, ndrop, nfull, nprune, nover, ncyc);
    printf("HIST");
    for (int i = 0; i <= R0; i++) printf(" %llu", hist[i]);
    printf("\n");
    return 0;
}
