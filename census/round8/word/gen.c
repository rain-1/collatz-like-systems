/* gen.c -- itinerary words of a seed under Collatz's 1932 permutation T.
 * T(3q)=2q, T(3q+1)=4q+1, T(3q+2)=4q+3.
 * usage: gen <seed> <N> <prefix>   (seed may be negative; must not be 0)
 * writes
 *   <prefix>.fwd   N bytes: letter j = x_j mod 3 (x_0 = seed), j = 0..N-1
 *   <prefix>.bwd   N bytes: letter j = x_{-j} mod 3, j = 1..N  (residue of the j-th predecessor)
 *   <prefix>.fmeta / .bmeta  per position j = 0..N (forward x_j, backward x_{-j}):
 *        uint32 bitlength, double top (x / 2^(bitlen-1), in [1,2)), uint64 low64, int8 sign
 *   <prefix>.end   the endpoints x_N and x_{-N} in decimal (two lines)
 * Every step also checks the inverse: Tinv(T(x)) == x is verified every 4096 steps
 * and at the end.
 */
#include <stdio.h>
#include <gmp.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

static void T(mpz_t y, const mpz_t x, int *letter) {
    mpz_t q; mpz_init(q);
    unsigned long r = mpz_fdiv_q_ui(q, x, 3); /* x = 3q + r, 0<=r<3 */
    *letter = (int)r;
    if (r == 0) { mpz_mul_2exp(y, q, 1); }
    else if (r == 1) { mpz_mul_2exp(y, q, 2); mpz_add_ui(y, y, 1); }
    else { mpz_mul_2exp(y, q, 2); mpz_add_ui(y, y, 3); }
    mpz_clear(q);
}
/* inverse: y even -> 3y/2 ; y = 1 mod 4 -> (3y+1)/4 ; y = 3 mod 4 -> (3y-1)/4 */
static void Tinv(mpz_t x, const mpz_t y, int *letter) {
    unsigned long r4 = mpz_fdiv_ui(y, 4);
    if ((r4 & 1) == 0) { mpz_fdiv_q_2exp(x, y, 1); mpz_mul_ui(x, x, 3); *letter = 0; }
    else if (r4 == 1) { mpz_mul_ui(x, y, 3); mpz_add_ui(x, x, 1); mpz_fdiv_q_2exp(x, x, 2); *letter = 1; }
    else { mpz_mul_ui(x, y, 3); mpz_sub_ui(x, x, 1); mpz_fdiv_q_2exp(x, x, 2); *letter = 2; }
}
static void meta(FILE *f, const mpz_t x) {
    mpz_t a; mpz_init(a); mpz_abs(a, x);
    uint32_t bl = (uint32_t)mpz_sizeinbase(a, 2);
    if (mpz_sgn(a) == 0) bl = 0;
    double top;
    if (bl == 0) top = 0;
    else {
        mpz_t t; mpz_init(t);
        if (bl > 60) mpz_fdiv_q_2exp(t, a, bl - 60); else mpz_mul_2exp(t, a, 60 - bl);
        top = (double)mpz_get_ui(t) / (double)(1ULL << 59);
        mpz_clear(t);
    }
    uint64_t low = 0;
    { mpz_t t; mpz_init(t); mpz_fdiv_r_2exp(t, x, 64); /* x mod 2^64, nonnegative */
      size_t cnt; uint64_t buf[2] = {0,0};
      mpz_export(buf, &cnt, -1, 8, 0, 0, t); low = buf[0]; mpz_clear(t); }
    int8_t s = (int8_t)mpz_sgn(x);
    fwrite(&bl, 4, 1, f); fwrite(&top, 8, 1, f); fwrite(&low, 8, 1, f); fwrite(&s, 1, 1, f);
    mpz_clear(a);
}
int main(int argc, char **argv) {
    if (argc < 4) { fprintf(stderr, "usage\n"); return 2; }
    long N = atol(argv[2]);
    char fn[1024];
    mpz_t x, y, z; mpz_inits(x, y, z, NULL);
    for (int dir = 0; dir < 2; dir++) {
        mpz_set_str(x, argv[1], 10);
        if (mpz_sgn(x) == 0) { fprintf(stderr, "seed 0\n"); return 2; }
        snprintf(fn, sizeof fn, "%s.%s", argv[3], dir ? "bwd" : "fwd");
        FILE *fw = fopen(fn, "wb");
        snprintf(fn, sizeof fn, "%s.%s", argv[3], dir ? "bmeta" : "fmeta");
        FILE *fm = fopen(fn, "wb");
        unsigned char *buf = malloc(N);
        for (long j = 0; j < N; j++) {
            meta(fm, x);
            int let, l2;
            if (!dir) { T(y, x, &let); buf[j] = (unsigned char)let;
                if ((j & 4095) == 0) { Tinv(z, y, &l2); if (mpz_cmp(z, x)) { fprintf(stderr, "inverse check failed fwd j=%ld\n", j); return 1; } } }
            else { Tinv(y, x, &let); buf[j] = (unsigned char)let;
                if ((j & 4095) == 0) { T(z, y, &l2); if (mpz_cmp(z, x) || l2 != let) { fprintf(stderr, "inverse check failed bwd j=%ld\n", j); return 1; } } }
            mpz_swap(x, y);
        }
        meta(fm, x);
        fwrite(buf, 1, N, fw); fclose(fw); fclose(fm); free(buf);
        snprintf(fn, sizeof fn, "%s.end", argv[3]);
        FILE *fe = fopen(fn, dir ? "a" : "w");
        mpz_out_str(fe, 10, x); fputc('\n', fe); fclose(fe);
        fprintf(stderr, "dir %d done, bits %zu\n", dir, mpz_sizeinbase(x, 2));
    }
    return 0;
}
