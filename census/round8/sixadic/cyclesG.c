/* cyclesG.c -- GMP version of cyclesD.c for one D and long periods (same completeness argument).
 * Usage: ./cyclesG D LMAX      Output: CYC D n L R g  lines and DONE D Mbound found
 * Parallel over candidate minima n (OpenMP).  The bound mb[L] = floor((D/4)(1+R/|ln lambda|))
 * is computed in long double with a relative safety margin of 1e-6 plus 2; |ln lambda| is at
 * least ln2*||L log2 3|| which for L <= 20000 exceeds 1e-6, far above long double error.
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
#include <gmp.h>
#include <omp.h>

int main(int argc, char **argv) {
    long D = atol(argv[1]); int LMAX = atoi(argv[2]);
    int64_t *mb = calloc(LMAX + 1, sizeof(int64_t)); int64_t Mtot = 0;
    for (int L = 1; L <= LMAX; L++) {
        long double best = 0;
        for (int F = 0; F <= L; F++) {
            int R = L - F;
            long double ll = fabsl((long double)(2 * L - F) * logl(2.0L) - (long double)L * logl(3.0L));
            long double b = (D / 4.0L) * (1.0L + (long double)R / ll);
            if (b > best) best = b;
        }
        mb[L] = (int64_t)(best * 1.000001L) + 2; if (mb[L] > Mtot) Mtot = mb[L];
    }
    /* cap[n] computed via sorted thresholds: capfor(n) = max{L : mb[L] >= n} */
    int *ord = malloc(sizeof(int) * (LMAX + 1)); /* suffix max of mb */
    int64_t *sufmax = calloc(LMAX + 2, sizeof(int64_t));
    for (int L = LMAX; L >= 1; L--) sufmax[L] = mb[L] > sufmax[L + 1] ? mb[L] : sufmax[L + 1];
    (void)ord;
    long dmod = D % 3; long found = 0;
    #pragma omp parallel
    {
        mpz_t x, q, nn; mpz_inits(x, q, nn, NULL);
        #pragma omp for schedule(dynamic, 256) reduction(+:found)
        for (int64_t n = 1; n <= Mtot; n++) {
            if (n % 3 == 0) continue;
            /* largest L with mb[L] >= n: binary search on sufmax (non-increasing in L) */
            int lo = 0, hi = LMAX; /* find max L with sufmax[L] >= n */
            if (sufmax[1] < n) continue;
            lo = 1; while (lo < hi) { int mid = (lo + hi + 1) / 2; if (sufmax[mid] >= n) lo = mid; else hi = mid - 1; }
            int cap = lo; while (cap >= 1 && mb[cap] < n) cap--; /* sufmax ensures some L>=cap with mb>=n; take exact max */
            if (cap < 1) continue;
            mpz_set_si(x, n); mpz_set_si(nn, n); int R = 0;
            for (int j = 1; j <= cap; j++) {
                unsigned long r = (mpz_fdiv_ui(x, 3) * dmod) % 3;
                if (r == 0) { mpz_divexact_ui(x, x, 3); mpz_mul_2exp(x, x, 1); }
                else if (r == 1) { mpz_sub_ui(x, x, D); mpz_divexact_ui(x, x, 3); mpz_mul_2exp(x, x, 2); mpz_add_ui(x, x, D); R++; }
                else { mpz_sub_ui(x, x, 2 * D); mpz_divexact_ui(x, x, 3); mpz_mul_2exp(x, x, 2); mpz_add_ui(x, x, 3 * D); R++; }
                int c = mpz_cmp(x, nn);
                if (c < 0) break;
                if (c == 0) {
                    #pragma omp critical
                    { printf("CYC %ld %lld %d %d\n", D, (long long)n, j, R); fflush(stdout); }
                    found++; break;
                }
            }
        }
        mpz_clears(x, q, nn, NULL);
    }
    printf("DONE %ld %lld %ld LMAX %d\n", D, (long long)Mtot, found, LMAX);
    return 0;
}
