/* words.c -- enumerate every branch word w of length L <= LMAX for the 1932 permutation
 * T(3q)=2q, T(3q+1)=4q+1, T(3q+2)=4q+3 and its unique periodic point r_w = C_w/(3^L-2^E).
 *
 * Composite of the word (chronological order): y -> (2^E y + C)/3^L, with
 *   C' = 2^a C + s 3^j   (digit 0: a=1,s=0; digit 1: a=2,s=-1; digit 2: a=2,s=+1).
 * Every word w gives exactly one periodic point of T on Z_6 (or Q with denominator prime
 * to 6), and it follows w; so this is a complete list of the 3^L points of period dividing L.
 *
 * Output (text, one record per line):
 *   INT L r            : r_w is an integer (r printed), one line per word
 *   HIST L d npos nneg : number of words of length L whose reduced denominator is d (d<=DMAX),
 *                        split by sign of r_w (r_w=0 counted in npos for d=1)
 *   SUMG L E sumgcd nwords : sum over words with E of gcd(C,N) (exact, decimal), and count
 *   SHAD L dist C N word   : the word whose r_w is closest to 8 in the real metric
 *   JOINT L q6 N C word    : the word minimising |C-8N|_{6'} / |N| (prime-to-6 part), i.e. the
 *                            best joint real*2-adic*3-adic approximation of 8 (product formula)
 *   RET L word         : r_w = 8 exactly (would be a return of 8)  -- never expected
 * Build: gcc -O3 -fopenmp -o words words.c ; run: ./words LMAX DMAX
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
#include <omp.h>

#define LM 23
#define DM 2001
typedef __int128 i128;

static int LMAX, DMAX;
static int64_t P3[LM + 1];

typedef struct {
    uint64_t hist[LM + 1][DM][2];
    i128 sumg[LM + 1][2 * LM + 2];
    uint64_t nw[LM + 1][2 * LM + 2];
    double bestdist[LM + 1]; int64_t bdC[LM + 1], bdN[LM + 1]; char bdw[LM + 1][LM + 1];
    double bestq[LM + 1]; int64_t bqq[LM + 1], bqC[LM + 1], bqN[LM + 1]; char bqw[LM + 1][LM + 1];
    int nint; int intL[100000]; int64_t intr[100000];
    int nret; int retL[1000];
} acc_t;

static inline uint64_t gcd64(uint64_t a, uint64_t b) {
    if (!a) return b; if (!b) return a;
    int sh = __builtin_ctzll(a | b); a >>= __builtin_ctzll(a);
    do { b >>= __builtin_ctzll(b); if (a > b) { uint64_t t = a; a = b; b = t; } b -= a; } while (b);
    return a << sh;
}

static char digs[64][LM + 1];

static void leaf(acc_t *A, int L, int E, int64_t C, const char *w) {
    int64_t N = P3[L] - ((int64_t)1 << E);
    uint64_t aN = N < 0 ? -N : N, aC = C < 0 ? -C : C;
    uint64_t g = gcd64(aC, aN);           /* C=0 -> g=|N| */
    uint64_t d = aN / g;
    int pos = ((C >= 0) == (N > 0)) || C == 0; /* sign of r = C/N */
    if (d == 1 && A->nint < 100000) { A->intL[A->nint] = L; A->intr[A->nint] = C / N; A->nint++; }
    if (d <= (uint64_t)DMAX) A->hist[L][d][pos ? 0 : 1]++;
    A->sumg[L][E] += g; A->nw[L][E]++;
    int64_t x = C - 8 * N;
    if (x == 0) { if (A->nret < 1000) A->retL[A->nret++] = L; return; }
    double dist = fabs((double)x / (double)N);
    if (dist < A->bestdist[L]) { A->bestdist[L] = dist; A->bdC[L] = C; A->bdN[L] = N; memcpy(A->bdw[L], w, L); A->bdw[L][L] = 0; }
    uint64_t q = x < 0 ? -x : x; q >>= __builtin_ctzll(q); while (q % 3 == 0) q /= 3;
    double qq = (double)q / (double)aN;
    if (qq < A->bestq[L]) { A->bestq[L] = qq; A->bqq[L] = q; A->bqC[L] = C; A->bqN[L] = N; memcpy(A->bqw[L], w, L); A->bqw[L][L] = 0; }
}

static void dfs(acc_t *A, char *w, int j, int E, int64_t C) {
    if (j >= 1) leaf(A, j, E, C, w);
    if (j == LMAX) return;
    for (int r = 0; r < 3; r++) {
        int a = r ? 2 : 1; int64_t s = r == 0 ? 0 : (r == 1 ? -1 : 1);
        w[j] = '0' + r;
        dfs(A, w, j + 1, E + a, (C << a) + s * P3[j]);
    }
}

static void print128(FILE *f, i128 v) {
    char b[64]; int n = 0; int neg = v < 0; if (neg) v = -v;
    if (v == 0) b[n++] = '0'; while (v > 0) { b[n++] = '0' + (int)(v % 10); v /= 10; }
    if (neg) fputc('-', f); while (n) fputc(b[--n], f);
}

int main(int argc, char **argv) {
    LMAX = argc > 1 ? atoi(argv[1]) : 12; DMAX = argc > 2 ? atoi(argv[2]) : 1000;
    if (LMAX > LM || DMAX >= DM) { fprintf(stderr, "limits\n"); return 2; }
    P3[0] = 1; for (int i = 1; i <= LM; i++) P3[i] = 3 * P3[i - 1];
    /* tasks: all prefixes of length K (handled as part of dfs below) */
    int K = LMAX >= 6 ? 5 : 1; int ntask = 1; for (int i = 0; i < K; i++) ntask *= 3;
    int nth = omp_get_max_threads();
    acc_t **AA = calloc(nth, sizeof(acc_t *));
    for (int t = 0; t < nth; t++) { AA[t] = calloc(1, sizeof(acc_t)); for (int L = 0; L <= LM; L++) { AA[t]->bestdist[L] = 1e300; AA[t]->bestq[L] = 1e300; } }
    /* prefixes of length < K are processed once by thread 0 */
    {
        acc_t *A = AA[0]; char w[LM + 1];
        /* iterate over all words of length 1..K-1 */
        for (int len = 1; len < K; len++) {
            int cnt = 1; for (int i = 0; i < len; i++) cnt *= 3;
            for (int c = 0; c < cnt; c++) {
                int x = c, E = 0; int64_t C = 0;
                for (int j = 0; j < len; j++) { int r = x % 3; x /= 3; w[j] = '0' + r; int a = r ? 2 : 1; int64_t s = r == 0 ? 0 : (r == 1 ? -1 : 1); C = (C << a) + s * P3[j]; E += a; }
                leaf(A, len, E, C, w);
            }
        }
    }
    #pragma omp parallel for schedule(dynamic, 1)
    for (int c = 0; c < ntask; c++) {
        acc_t *A = AA[omp_get_thread_num()]; char w[LM + 1];
        int x = c, E = 0; int64_t C = 0;
        for (int j = 0; j < K; j++) { int r = x % 3; x /= 3; w[j] = '0' + r; int a = r ? 2 : 1; int64_t s = r == 0 ? 0 : (r == 1 ? -1 : 1); C = (C << a) + s * P3[j]; E += a; }
        /* dfs from depth K: leaf at K processed inside dfs */
        dfs(A, w, K, E, C);
    }
    acc_t *R = AA[0];
    for (int t = 1; t < nth; t++) {
        acc_t *A = AA[t];
        for (int L = 0; L <= LM; L++) {
            for (int d = 0; d < DM; d++) { R->hist[L][d][0] += A->hist[L][d][0]; R->hist[L][d][1] += A->hist[L][d][1]; }
            for (int E = 0; E < 2 * LM + 2; E++) { R->sumg[L][E] += A->sumg[L][E]; R->nw[L][E] += A->nw[L][E]; }
            if (A->bestdist[L] < R->bestdist[L]) { R->bestdist[L] = A->bestdist[L]; R->bdC[L] = A->bdC[L]; R->bdN[L] = A->bdN[L]; memcpy(R->bdw[L], A->bdw[L], LM + 1); }
            if (A->bestq[L] < R->bestq[L]) { R->bestq[L] = A->bestq[L]; R->bqq[L] = A->bqq[L]; R->bqC[L] = A->bqC[L]; R->bqN[L] = A->bqN[L]; memcpy(R->bqw[L], A->bqw[L], LM + 1); }
        }
        for (int i = 0; i < A->nint && R->nint < 100000; i++) { R->intL[R->nint] = A->intL[i]; R->intr[R->nint] = A->intr[i]; R->nint++; }
        for (int i = 0; i < A->nret && R->nret < 1000; i++) R->retL[R->nret++] = A->retL[i];
    }
    printf("PARAM LMAX %d DMAX %d\n", LMAX, DMAX);
    for (int i = 0; i < R->nint; i++) printf("INT %d %lld\n", R->intL[i], (long long)R->intr[i]);
    for (int L = 1; L <= LMAX; L++) {
        for (int d = 1; d <= DMAX; d++) if (R->hist[L][d][0] || R->hist[L][d][1]) printf("HIST %d %d %llu %llu\n", L, d, (unsigned long long)R->hist[L][d][0], (unsigned long long)R->hist[L][d][1]);
        for (int E = L; E <= 2 * L; E++) { printf("SUMG %d %d ", L, E); print128(stdout, R->sumg[L][E]); printf(" %llu\n", (unsigned long long)R->nw[L][E]); }
        printf("SHAD %d %.17g %lld %lld %s\n", L, R->bestdist[L], (long long)R->bdC[L], (long long)R->bdN[L], R->bdw[L]);
        printf("JOINT %d %lld %lld %lld %s\n", L, (long long)R->bqq[L], (long long)R->bqN[L], (long long)R->bqC[L], R->bqw[L]);
    }
    for (int i = 0; i < R->nret; i++) printf("RET %d\n", R->retL[i]);
    return 0;
}
