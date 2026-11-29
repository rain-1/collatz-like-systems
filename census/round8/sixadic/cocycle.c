/* cocycle.c -- the multiplier cocycle S_n(x) = log(slope of T^n at x) along the two-sided
 * integer orbit of a seed x under the 1932 permutation T, for -N <= n <= N.
 *   forward:  S_n = E_n log 2 - n log 3,  E_n = sum of a over the first n forward branches
 *   backward: S_{-n} = n log 3 - E'_n log 2, E'_n = sum of a over the n backward branches
 * (a = 1 for branch 0, a = 2 for branches 1, 2).  S_n = 0 only for n = 0 (2^E != 3^n), and the
 * comparisons below are decided exactly when |S_n| < 1e-9 (never happens for these sizes).
 *
 * Reports: returns (exact integer equality with the seed), the argmin of S on [-N,N] and its
 * value, min_{n>=1} S_n and min_{n>=1} S_{-n}, the truncated partition function
 * Z_N = sum_{|n|<=N} exp(-S_n), the distortion  D_n = log T^n(x) - log x - S_n  at sampled
 * times (its limit is log(h_+/x), resp. log(h_-/x)), the real argmin of the orbit segment.
 * Usage: ./cocycle seed N [every]
 */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <gmp.h>

static double lg(const mpz_t z) { long e; double m = mpz_get_d_2exp(&e, z); return log(m) + e * log(2.0); }

int main(int argc, char **argv) {
    long seed = atol(argv[1]); long N = atol(argv[2]); long every = argc > 3 ? atol(argv[3]) : N / 10;
    const double l2 = log(2.0), l3 = log(3.0);
    mpz_t x, q, s; mpz_inits(x, q, s, NULL);
    double lx0 = log((double)seed);
    /* forward */
    long E = 0; double minF = 1e300; long argF = 0; double Zf = 0, sumF_ = 0; long retF = -1;
    double minRealF = 1e300; long argRealF = 0;
    mpz_set_si(x, seed);
    printf("# seed %ld N %ld\n# forward: n S_n D_n=logT^n-logx-S_n bits\n", seed, N);
    for (long n = 1; n <= N; n++) {
        unsigned long r = mpz_fdiv_q_ui(q, x, 3);
        if (r == 0) { mpz_mul_2exp(x, q, 1); E += 1; }
        else if (r == 1) { mpz_mul_2exp(x, q, 2); mpz_add_ui(x, x, 1); E += 2; }
        else { mpz_mul_2exp(x, q, 2); mpz_add_ui(x, x, 3); E += 2; }
        double S = E * l2 - n * l3;
        if (S < minF) { minF = S; argF = n; }
        Zf += exp(-S);
        double lv = lg(x);
        if (lv < minRealF) { minRealF = lv; argRealF = n; }
        if (mpz_cmp_si(x, seed) == 0 && retF < 0) retF = n;
        if (n % every == 0 || n <= 3) printf("F %ld %.6f %.9f %lu\n", n, S, lv - lx0 - S, (unsigned long)mpz_sizeinbase(x, 2));
    }
    /* backward: T^{-1}(y): y even -> 3y/2 ; y = 1 mod 4 -> (3y+1)/4 ; y = 3 mod 4 -> (3y-1)/4 */
    long Eb = 0; double minB = 1e300; long argB = 0; double Zb = 0; long retB = -1;
    double minRealB = 1e300; long argRealB = 0;
    mpz_set_si(x, seed);
    printf("# backward: n S_{-n} D_{-n} bits\n");
    for (long n = 1; n <= N; n++) {
        unsigned long m4 = mpz_fdiv_ui(x, 4);
        if (m4 % 2 == 0) { mpz_fdiv_q_2exp(x, x, 1); mpz_mul_ui(x, x, 3); Eb += 1; }
        else if (m4 == 1) { mpz_mul_ui(x, x, 3); mpz_add_ui(x, x, 1); mpz_fdiv_q_2exp(x, x, 2); Eb += 2; }
        else { mpz_mul_ui(x, x, 3); mpz_sub_ui(x, x, 1); mpz_fdiv_q_2exp(x, x, 2); Eb += 2; }
        double S = n * l3 - Eb * l2;
        if (S < minB) { minB = S; argB = n; }
        Zb += exp(-S);
        double lv = lg(x);
        if (lv < minRealB) { minRealB = lv; argRealB = n; }
        if (mpz_cmp_si(x, seed) == 0 && retB < 0) retB = n;
        if (n % every == 0 || n <= 3) printf("B %ld %.6f %.9f %lu\n", n, S, lv - lx0 - S, (unsigned long)mpz_sizeinbase(x, 2));
    }
    printf("SUMMARY seed %ld N %ld returnF %ld returnB %ld\n", seed, N, retF, retB);
    printf("SUMMARY min_{1<=n<=N} S_n = %.9f at n=%ld ; min_{1<=n<=N} S_{-n} = %.9f at n=-%ld\n", minF, argF, minB, argB);
    printf("SUMMARY argmin of S on [-N,N]: %s\n", (minF > 0 && minB > 0) ? "n=0 (seed lies in the horizon-N wandering set W_N)" : (minF < minB ? "forward" : "backward"));
    printf("SUMMARY Z_N = 1 + %.12g + %.12g = %.12g\n", Zf, Zb, 1 + Zf + Zb);
    printf("SUMMARY real minimum of T^n(seed) over 1<=n<=N: log=%.6f at n=%ld ; over -N<=n<=-1: log=%.6f at n=-%ld ; log seed=%.6f\n", minRealF, argRealF, minRealB, argRealB, lx0);
    return 0;
}
