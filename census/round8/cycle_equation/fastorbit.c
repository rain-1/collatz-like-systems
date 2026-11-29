/* Fast exact iteration of the 1932 permutation T and its inverse on the orbit of 8 (GMP).
 *
 * Forward blocks: write x = 3^J q + r (0 <= r < 3^J, J = 40).  Then T^J(x) = 2^E q + T^J(r), where
 *   E is the exponent sum along the branch word of r (same branches as x, by induction on the
 *   number of steps: T^i(x) = 3^(J-i) 2^(E_i) q + T^i(r)).
 * Backward blocks: x = 2^s q + r (r < 2^s, s = 62).  The inverse reads 1 or 2 low binary digits
 *   per step; while i inverse steps consume S_i <= s bits and i <= 40:
 *   T^-i(x) = 2^(s - S_i) 3^i q + T^-i(r).
 * Return detection: T(x) >= 2x/3 and T^-1(x) >= x/2 for x >= 1, so a block starting above
 *   8 (3/2)^40 (forward) or 8 * 2^40 (backward) contains no 8; below those heights we step one
 *   at a time and compare with 8.
 * Comparison mode (backward with a target file): every block whose start height is within 100
 *   bits of the target is replayed step by step and each iterate compared exactly with the target.
 *
 * usage: fastorbit fwd STEPS OUTFILE [CHECKEVERY]
 *        fastorbit bwd STEPS OUTFILE [CHECKEVERY] [TARGETFILE]
 *        fastorbit naivefwd STEPS OUTFILE / naivebwd STEPS OUTFILE   (single steps, for cross-checks)
 * Prints checkpoints "CK step bits low64 minbits maxbits" (min/max bit length at block ends since
 * the previous checkpoint; inside a block of at most 40 steps the bit length differs from the
 * block ends by at most 40) and "RETURN step" if 8 is hit.  With SAVEDIR set, the state at each
 * checkpoint is saved; START=file STARTSTEP=n resumes from such a state.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <gmp.h>

typedef unsigned __int128 u128;

static void T1(mpz_t x) {           /* one forward step */
    unsigned long r = mpz_fdiv_q_ui(x, x, 3);
    if (r == 0) mpz_mul_2exp(x, x, 1);
    else { mpz_mul_2exp(x, x, 2); mpz_add_ui(x, x, r == 1 ? 1 : 3); }
}
static void Tinv1(mpz_t x) {        /* one backward step */
    if (mpz_even_p(x)) { mpz_fdiv_q_2exp(x, x, 1); mpz_mul_ui(x, x, 3); return; }
    unsigned long r = mpz_fdiv_ui(x, 4);
    mpz_fdiv_q_2exp(x, x, 2);
    mpz_mul_ui(x, x, 3);
    mpz_add_ui(x, x, r == 1 ? 1 : 2);   /* T(3q+1)=4q+1, T(3q+2)=4q+3 */
}
static void set_u128(mpz_t z, u128 v) {
    mpz_set_ui(z, (unsigned long)(v >> 64));
    mpz_mul_2exp(z, z, 64);
    mpz_add_ui(z, z, (unsigned long)v);
}

int main(int argc, char **argv) {
    const char *mode = argv[1];
    unsigned long long steps = strtoull(argv[2], 0, 10);
    const char *outfile = argv[3];
    unsigned long long every = argc > 4 ? strtoull(argv[4], 0, 10) : 1000000ULL;
    const char *target = argc > 5 ? argv[5] : NULL;
    mpz_t x, q, tmp, tgt, y;
    mpz_inits(x, q, tmp, tgt, y, NULL);
    mpz_set_ui(x, 8);
    unsigned long long startstep = 0;
    if (getenv("START")) {
        FILE *g = fopen(getenv("START"), "rb");
        if (!g || !mpz_inp_raw(x, g)) { fprintf(stderr, "bad start\n"); return 2; }
        fclose(g);
        startstep = strtoull(getenv("STARTSTEP"), 0, 10);
    }
    long tbits = -1;
    if (target) {
        FILE *f = fopen(target, "rb");
        if (!f || !mpz_inp_raw(tgt, f)) { fprintf(stderr, "bad target\n"); return 2; }
        fclose(f);
        tbits = mpz_sizeinbase(tgt, 2);
    }
    const unsigned J = 40;
    unsigned long long P3[41];
    P3[0] = 1;
    for (int i = 1; i <= 40; i++) P3[i] = P3[i - 1] * 3;
    unsigned long long done = startstep, next_ck = startstep + every;
    steps += startstep;
    long minbits = 1L << 60, maxbits = 0;
    unsigned long long returns = 0, compared = 0;
    int fwd = !strcmp(mode, "fwd") || !strcmp(mode, "naivefwd");
    int naive = !strncmp(mode, "naive", 5);
    /* branch digits d_i = residue mod 3 of the input of forward step i (forward mode), or of the
       output of backward step i (backward mode).  A run boundary is a change of digit. */
    int prevd = -1;
    unsigned long long changes = 0, nfall = 0;
#define DIGIT(d) do { int _d = (d); if (prevd >= 0 && _d != prevd) changes++; if (_d == 0) nfall++; prevd = _d; } while (0)
    while (done < steps) {
        size_t bits = mpz_sizeinbase(x, 2);
        int small = fwd ? (bits <= 40) : (bits <= 48);   /* 8(3/2)^40 < 2^27, 8*2^40 = 2^43 */
        unsigned long long left = steps - done;
        if (naive || small || left < 64 || (target && labs((long)bits - tbits) <= 100)) {
            /* single steps (with exact comparisons when needed) */
            if (fwd) { DIGIT((int)mpz_fdiv_ui(x, 3)); T1(x); }
            else { Tinv1(x); DIGIT((int)mpz_fdiv_ui(x, 3)); }
            done++;
            if (mpz_cmp_ui(x, 8) == 0) { returns++; printf("RETURN %llu\n", done); }
            if (target && mpz_cmp(x, tgt) == 0) { printf("TARGETHIT %llu\n", done); }
            if (target && labs((long)mpz_sizeinbase(x, 2) - tbits) <= 100) compared++;
        } else if (fwd) {
            unsigned long long r = mpz_fdiv_q_ui(q, x, P3[J]);
            u128 v = r;
            unsigned E = 0;
            for (unsigned i = 0; i < J; i++) {
                unsigned rr = (unsigned)(v % 3);
                DIGIT((int)rr);
                u128 qq = v / 3;
                if (rr == 0) { v = 2 * qq; E += 1; }
                else { v = 4 * qq + (rr == 1 ? 1 : 3); E += 2; }
            }
            mpz_mul_2exp(x, q, E);
            set_u128(tmp, v);
            mpz_add(x, x, tmp);
            done += J;
        } else {
            unsigned s = 62;
            unsigned long r;  /* low 62 bits */
            r = mpz_getlimbn(x, 0) & ((1UL << s) - 1);
            u128 v = r;
            unsigned used = 0, i = 0;
            while (i < 40) {
                unsigned need = (v & 1) ? 2 : 1;
                if (used + need > s) break;
                /* T^-1 on v exactly as on x: low bits of v and x agree up to bit s-used */
                if ((v & 1) == 0) { v = (v >> 1) * 3; DIGIT(0); }
                else if ((v & 3) == 1) { v = (v >> 2) * 3 + 1; DIGIT(1); }
                else { v = (v >> 2) * 3 + 2; DIGIT(2); }
                used += need;
                i++;
            }
            /* x = 2^s q0 + r  ->  T^-i(x) = 2^(s-used) 3^i q0 + T^-i(r) */
            mpz_fdiv_q_2exp(q, x, s);
            mpz_mul_2exp(q, q, s - used);
            mpz_mul_ui(x, q, P3[i]);
            set_u128(tmp, v);
            mpz_add(x, x, tmp);
            done += i;
        }
        long b = mpz_sizeinbase(x, 2);
        if (b < minbits) minbits = b;
        if (b > maxbits) maxbits = b;
        if (done >= next_ck) {
            printf("CK %llu %ld %016lx %ld %ld\n", done, b, (unsigned long)mpz_getlimbn(x, 0), minbits, maxbits);
            if (getenv("SAVEDIR")) {   /* save the state for later replays */
                char fn[512]; snprintf(fn, sizeof fn, "%s/%s_%llu.raw", getenv("SAVEDIR"), mode, done);
                FILE *g = fopen(fn, "wb"); mpz_out_raw(g, x); fclose(g);
            }
            fflush(stdout);
            minbits = 1L << 60; maxbits = 0;
            next_ck += every;
        }
    }
    printf("END %s %llu bits=%zu low64=%016lx returns=%llu compared=%llu digitchanges=%llu falls=%llu lastdigit=%d\n", mode, done,
           mpz_sizeinbase(x, 2), (unsigned long)mpz_getlimbn(x, 0), returns, compared, changes, nfall, prevd);
    FILE *f = fopen(outfile, "wb");
    mpz_out_raw(f, x);
    fclose(f);
    return 0;
}
