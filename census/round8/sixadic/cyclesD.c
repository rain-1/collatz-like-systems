/* cyclesD.c -- complete list of positive cycles of period <= LMAX of the sibling map
 *   T_D(n) = D*T(n/D) on the integers, D>0 prime to 6:
 *   r = (n * D) mod 3   (D = D^{-1} mod 3 since D = +-1 mod 3),
 *   T_D(n) = 2^a (n - r D)/3 + c_r D,  a=(1,2,2), c=(0,1,3).
 * Negative cycles are the mirror images (T is odd), so only n>0 is searched.
 *
 * Completeness (minimum bound, proved in README / theory.md): a positive cycle of T_D with
 * length L, R rises and minimum m satisfies |ln lambda| <= R*D/(4m-D) where
 * lambda = 2^(L+R)/3^L, hence m <= (D/4)(1 + R/|ln lambda|).  The minimum of a cycle is the
 * start of a rise (a fall strictly decreases a positive value).  We test every positive n up to
 * that bound with 3 not dividing n... careful: a rise for T_D means r != 0, i.e. 3 does not divide n.
 * For each candidate n we iterate until the value drops below n (n is not the minimum), or
 * returns to n (cycle), or the step count exceeds the largest L whose bound admits n.
 *
 * Output: CYC D n L R g   (g = gcd of D and all cycle elements; g>1 means the cycle is
 *                          g * (a cycle of T_{D/g}))
 *         MIX D n L R g  (cycle with elements of both signs; n = its smallest positive n<D/4 with r=1)
 *         DONE D Mbound
 * Build: gcc -O3 -fopenmp -o cyclesD cyclesD.c -lm ; run: ./cyclesD LMAX DMAX [Donly]
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
#include <omp.h>
typedef __int128 i128;

static int64_t g64(int64_t a, int64_t b) { if (a < 0) a = -a; if (b < 0) b = -b; while (b) { int64_t t = a % b; a = b; b = t; } return a; }

int main(int argc, char **argv) {
    int LMAX = atoi(argv[1]), DMAX = atoi(argv[2]); int Donly = argc > 3 ? atoi(argv[3]) : 0;
    if (LMAX > 220) { fprintf(stderr, "LMAX too large for int128\n"); return 2; }
    int Ds[4000], nD = 0;
    for (int D = 1; D <= DMAX; D++) if (D % 2 && D % 3 && (!Donly || D == Donly)) Ds[nD++] = D;
    #pragma omp parallel for schedule(dynamic, 1)
    for (int id = 0; id < nD; id++) {
        int D = Ds[id];
        /* bound per L */
        static __thread int64_t mb[256];
        int64_t Mtot = 0;
        for (int L = 1; L <= LMAX; L++) {
            long double best = 0;
            for (int F = 0; F <= L; F++) {
                int R = L - F;
                long double ll = fabsl((long double)(2 * L - F) * logl(2.0L) - (long double)L * logl(3.0L));
                long double b = (D / 4.0L) * (1.0L + (long double)R / ll);
                if (b > best) best = b;
            }
            mb[L] = (int64_t)(best * 1.000001L) + 2;  /* safety margin */
            if (mb[L] > Mtot) Mtot = mb[L];
        }
        /* Lcap(n) = max L with mb[L] >= n ; build by scanning */
        int dmod = D % 3; /* 1 or 2 */
        char buf[200000]; int bl = 0; buf[0] = 0;
        int64_t found = 0, printed = 0; /* printed: lines that fit in buf (REFEREE1 (G): warn on truncation) */
        for (int64_t n = 1; n <= Mtot; n++) {
            if (n % 3 == 0) continue;
            int cap = 0; for (int L = LMAX; L >= 1; L--) if (mb[L] >= n) { cap = L; break; }
            if (!cap) continue;
            i128 x = n; int R = 0;
            for (int j = 1; j <= cap; j++) {
                int r = (int)((x % 3) * dmod % 3);
                if (r == 0) x = (x / 3) * 2;           /* n - 0 divisible by 3 */
                else if (r == 1) { x = ((x - D) / 3) * 4 + D; R++; }
                else { x = ((x - 2 * (i128)D) / 3) * 4 + 3 * (i128)D; R++; }
                if (x < n) break;
                if (x == n) {
                    /* cycle of length j; gcd of elements with D */
                    int64_t g = D; i128 y = n;
                    for (int k = 0; k < j; k++) {
                        g = g64(g, (int64_t)(y % D));
                        int rr = (int)((y % 3) * dmod % 3);
                        if (rr == 0) y = (y / 3) * 2; else if (rr == 1) y = ((y - D) / 3) * 4 + D; else y = ((y - 2 * (i128)D) / 3) * 4 + 3 * (i128)D;
                    }
                    if (bl < 190000) { bl += sprintf(buf + bl, "CYC %d %lld %d %d %lld\n", D, (long long)n, j, R, (long long)g); printed++; }
                    found++;
                    break;
                }
            }
        }
        /* mixed-sign cycles: every cycle with elements of both signs contains a positive n < D/4
           with r = 1 (the only way to pass from positive to negative is (4n - D)/3 < 0).  We start
           at each such n and report the cycle from its smallest such crossing point. */
        int64_t mixed = 0;
        for (int64_t n = 1; 4 * n < D; n++) {
            if ((n % 3) * dmod % 3 != 1) continue;
            i128 x = n; int R = 0;
            for (int j = 1; j <= LMAX; j++) {
                int r = (int)((((x % 3) + 3) % 3) * dmod % 3);
                if (r == 0) x = (x / 3) * 2;
                else if (r == 1) { x = ((x - D) / 3) * 4 + D; R++; }
                else { x = ((x - 2 * (i128)D) / 3) * 4 + 3 * (i128)D; R++; }
                if (x > 0 && x < n && 4 * x < D && ((int)(x % 3) * dmod % 3) == 1) break; /* smaller crossing point */
                if (x == n) {
                    int64_t g = D; i128 y = n;
                    for (int k = 0; k < j; k++) {
                        g = g64(g, (int64_t)(((y % D) + D) % D));
                        int rr = (int)((((y % 3) + 3) % 3) * dmod % 3);
                        if (rr == 0) y = (y / 3) * 2; else if (rr == 1) y = ((y - D) / 3) * 4 + D; else y = ((y - 2 * (i128)D) / 3) * 4 + 3 * (i128)D;
                    }
                    if (bl < 190000) { bl += sprintf(buf + bl, "MIX %d %lld %d %d %lld\n", D, (long long)n, j, R, (long long)g); printed++; }
                    mixed++;
                    break;
                }
            }
        }
        #pragma omp critical
        { fputs(buf, stdout);
          if (printed < found + mixed) { printf("WARNING TRUNCATED %d printed %lld of %lld cycle lines\n", D, (long long)printed, (long long)(found + mixed)); fprintf(stderr, "WARNING: output for D=%d truncated\n", D); }
          printf("DONE %d %lld %lld\n", D, (long long)Mtot, (long long)found); fflush(stdout); }
    }
    return 0;
}
