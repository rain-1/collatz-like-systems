/* minima.c -- count positive integers n <= X that are minima of their orbit segment
 * {T^k(n) : |k| <= H}  (real minima) and those in the horizon-H wandering set
 * W_H = {S_k(n) > 0 for 1 <= |k| <= H}  (cocycle minima), for the 1932 permutation.
 * Prints the counts at X = 10^3, 10^4, ..., and the number of n where the two notions differ.
 * Theorem (theory.md section 8): orbit minima have upper density <= mu(W_H) for every H.
 * Usage: ./minima X H
 */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <gmp.h>
#include <omp.h>

int main(int argc, char **argv) {
    long X = atol(argv[1]); int H = atoi(argv[2]);
    const double l2 = log(2.0), l3 = log(3.0);
    char *realmin = calloc(X + 1, 1), *cocmin = calloc(X + 1, 1);
    #pragma omp parallel
    {
        mpz_t x, q; mpz_inits(x, q, NULL);
        #pragma omp for schedule(dynamic, 1024)
        for (long n = 1; n <= X; n++) {
            int rm = 1, cm = 1;
            /* forward */
            mpz_set_si(x, n); long E = 0;
            for (int k = 1; k <= H && (rm || cm); k++) {
                unsigned long r = mpz_fdiv_q_ui(q, x, 3);
                if (r == 0) { mpz_mul_2exp(x, q, 1); E += 1; }
                else if (r == 1) { mpz_mul_2exp(x, q, 2); mpz_add_ui(x, x, 1); E += 2; }
                else { mpz_mul_2exp(x, q, 2); mpz_add_ui(x, x, 3); E += 2; }
                if (mpz_cmp_si(x, n) <= 0) rm = 0;     /* periodic points with period <= H fail too */
                if (E * l2 - k * l3 <= 0) cm = 0;
            }
            mpz_set_si(x, n); E = 0;
            for (int k = 1; k <= H && (rm || cm); k++) {
                unsigned long m4 = mpz_fdiv_ui(x, 4);
                if (m4 % 2 == 0) { mpz_fdiv_q_2exp(x, x, 1); mpz_mul_ui(x, x, 3); E += 1; }
                else if (m4 == 1) { mpz_mul_ui(x, x, 3); mpz_add_ui(x, x, 1); mpz_fdiv_q_2exp(x, x, 2); E += 2; }
                else { mpz_mul_ui(x, x, 3); mpz_sub_ui(x, x, 1); mpz_fdiv_q_2exp(x, x, 2); E += 2; }
                if (mpz_cmp_si(x, n) <= 0) rm = 0;
                if (k * l3 - E * l2 <= 0) cm = 0;
            }
            realmin[n] = rm; cocmin[n] = cm;
        }
        mpz_clears(x, q, NULL);
    }
    long cr = 0, cc = 0, diff = 0, lastdiff = 0; long mark = 1000;
    for (long n = 1; n <= X; n++) {
        cr += realmin[n]; cc += cocmin[n];
        if (realmin[n] != cocmin[n]) { diff++; lastdiff = n; }
        if (n == mark || n == X) {
            printf("X %ld H %d realminima %ld (%.6f) cocycleW_H %ld (%.6f) differ %ld last_diff %ld\n", n, H, cr, (double)cr / n, cc, (double)cc / n, diff, lastdiff);
            mark *= 10;
        }
    }
    printf("first differing n:");
    int shown = 0; for (long n = 1; n <= X && shown < 30; n++) if (realmin[n] != cocmin[n]) { printf(" %ld(r%d,c%d)", n, realmin[n], cocmin[n]); shown++; }
    printf("\n");
    return 0;
}
