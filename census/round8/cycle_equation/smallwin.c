/* For every n in [LO, HI) outside the known cycles and outside the window W8 of the orbit of 8,
 * count s(n) = 1 + f(n) + b(n): f(n) = number of forward iterates T^i(n), 1 <= i <= TSTEPS, before
 * the first one that MAY lie in W8 (same bit length and same low 64 bits as a listed element),
 * b(n) the same backward.  A possible hit stops the count (conservative).  Elements of W8 with
 * more than CAPBITS bits are not listed; the caller proves no iterate counted here can reach
 * them (iterates of n have at most bits(n) + TSTEPS bits, since T(x) <= 4x/3+1 and T^-1(x) <= 3x/2).
 * W8 list file: lines "bits low64hex" for all elements of W8 with at most CAPBITS bits.
 * usage: smallwin W8LIST LO HI TSTEPS        prints "MIN s n" and a histogram summary.
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <gmp.h>

typedef struct { uint32_t bits; uint64_t low; } key;
static key *K; static size_t NK;
static int cmpk(const void *a, const void *b) {
    const key *x = a, *y = b;
    if (x->bits != y->bits) return x->bits < y->bits ? -1 : 1;
    return x->low < y->low ? -1 : (x->low > y->low);
}
static int inW(mpz_t x) {
    key k = { (uint32_t)mpz_sizeinbase(x, 2), (uint64_t)mpz_getlimbn(x, 0) };
    return bsearch(&k, K, NK, sizeof(key), cmpk) != NULL;
}
static void T1(mpz_t x) {
    unsigned long r = mpz_fdiv_q_ui(x, x, 3);
    if (r == 0) mpz_mul_2exp(x, x, 1);
    else { mpz_mul_2exp(x, x, 2); mpz_add_ui(x, x, r == 1 ? 1 : 3); }
}
static void Tinv1(mpz_t x) {
    if (mpz_even_p(x)) { mpz_fdiv_q_2exp(x, x, 1); mpz_mul_ui(x, x, 3); return; }
    unsigned long r = mpz_fdiv_ui(x, 4);
    mpz_fdiv_q_2exp(x, x, 2); mpz_mul_ui(x, x, 3); mpz_add_ui(x, x, r == 1 ? 1 : 2);
}
int main(int argc, char **argv) {
    FILE *f = fopen(argv[1], "r");
    unsigned long long LO = strtoull(argv[2], 0, 10), HI = strtoull(argv[3], 0, 10);
    int TS = atoi(argv[4]);
    size_t cap = 1 << 20; K = malloc(cap * sizeof(key)); NK = 0;
    unsigned b; unsigned long long l;
    while (fscanf(f, "%u %llx", &b, &l) == 2) {
        if (NK == cap) { cap *= 2; K = realloc(K, cap * sizeof(key)); }
        K[NK].bits = b; K[NK].low = l; NK++;
    }
    qsort(K, NK, sizeof(key), cmpk);
    static const int known[] = {1,2,3,4,5,6,7,9,44,59,79,105,70,93,62,83,111,74,99,66};
    mpz_t x; mpz_init(x);
    unsigned long long mins = ~0ULL, argmin = 0, cnt = 0, skipped = 0;
    for (unsigned long long n = LO; n < HI; n++) {
        int kn = 0;
        for (int i = 0; i < 20; i++) if ((unsigned long long)known[i] == n) kn = 1;
        mpz_set_ui(x, n);
        if (kn || inW(x)) { skipped++; continue; }
        unsigned long long s = 1;
        for (int i = 0; i < TS; i++) { T1(x); if (inW(x)) break; s++; }
        mpz_set_ui(x, n);
        for (int i = 0; i < TS; i++) { Tinv1(x); if (inW(x)) break; s++; }
        cnt++;
        if (s < mins) { mins = s; argmin = n; }
    }
    printf("RANGE %llu %llu checked=%llu skipped=%llu MIN %llu at n=%llu (max possible %d)\n",
           LO, HI, cnt, skipped, mins, argmin, 2 * TS + 1);
    return 0;
}
