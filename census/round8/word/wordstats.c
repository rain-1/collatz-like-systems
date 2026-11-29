/* wordstats.c -- combinatorics of a finite ternary word (bytes 0,1,2).
 * usage: wordstats <file> [N]
 * Output (plain text, key value lines):
 *   letter frequencies; factor complexity p(n) (suffix array + LCP, exact);
 *   longest repeated factor with two positions; prefix return times rho(k)
 *   (Z-algorithm: least t>=1 with W[t..t+k) = W[0..k)); longest square and the
 *   largest exponent of a repetition with period <= PMAX; longest palindrome
 *   (Manacher); recurrence R(n): largest gap between consecutive occurrences of a
 *   factor of length n (also counting the gap from position 0 to the first
 *   occurrence), n <= 13; run-length statistics (runs = maximal constant blocks).
 * Everything is exact integer computation on the given prefix.
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

static unsigned char *W; static long N;

/* suffix array by prefix doubling with radix sort */
static int32_t *SA, *RK, *TMP, *CNT;
static void build_sa(void) {
    SA = malloc(sizeof(int32_t) * N); RK = malloc(sizeof(int32_t) * N);
    TMP = malloc(sizeof(int32_t) * N);
    int32_t *SA2 = malloc(sizeof(int32_t) * N);
    long K = (N > 4 ? N : 4) + 1;
    CNT = malloc(sizeof(int32_t) * (K + 1));
    for (long i = 0; i < N; i++) RK[i] = W[i] + 1; /* ranks 1..3, 0 = past end */
    long maxr = 3;
    for (long k = 1;; k <<= 1) {
        /* sort by second key RK[i+k] then stable by first key RK[i] */
        memset(CNT, 0, sizeof(int32_t) * (maxr + 2));
        for (long i = 0; i < N; i++) CNT[(i + k < N) ? RK[i + k] : 0]++;
        for (long r = 1; r <= maxr + 1; r++) CNT[r] += CNT[r - 1];
        for (long i = N - 1; i >= 0; i--) SA2[--CNT[(i + k < N) ? RK[i + k] : 0]] = (int32_t)i;
        memset(CNT, 0, sizeof(int32_t) * (maxr + 2));
        for (long i = 0; i < N; i++) CNT[RK[i]]++;
        for (long r = 1; r <= maxr + 1; r++) CNT[r] += CNT[r - 1];
        for (long j = N - 1; j >= 0; j--) { long i = SA2[j]; SA[--CNT[RK[i]]] = (int32_t)i; }
        TMP[SA[0]] = 1; long r = 1;
        for (long j = 1; j < N; j++) {
            long a = SA[j - 1], b = SA[j];
            int32_t a2 = (a + k < N) ? RK[a + k] : 0, b2 = (b + k < N) ? RK[b + k] : 0;
            if (RK[a] != RK[b] || a2 != b2) r++;
            TMP[b] = (int32_t)r;
        }
        memcpy(RK, TMP, sizeof(int32_t) * N); maxr = r;
        if (r == N) break;
    }
    free(SA2);
}
int main(int argc, char **argv) {
    FILE *f = fopen(argv[1], "rb"); if (!f) return 2;
    fseek(f, 0, SEEK_END); long sz = ftell(f); fseek(f, 0, SEEK_SET);
    N = sz; if (argc > 2 && atol(argv[2]) < N) N = atol(argv[2]);
    W = malloc(N + 1); if (fread(W, 1, N, f) != (size_t)N) return 2; fclose(f);
    printf("N %ld\n", N);
    long c[3] = {0, 0, 0}; for (long i = 0; i < N; i++) { if (W[i] > 2) return 3; c[W[i]]++; }
    printf("freq %ld %ld %ld\n", c[0], c[1], c[2]);
    build_sa();
    /* Kasai LCP: LCP[j] = lcp(SA[j-1], SA[j]) */
    int32_t *LCP = TMP; long h = 0;
    for (long i = 0; i < N; i++) RK[SA[i]] = (int32_t)i;
    for (long i = 0; i < N; i++) {
        long r = RK[i];
        if (r == 0) { LCP[0] = 0; h = 0; continue; }
        long j = SA[r - 1];
        while (i + h < N && j + h < N && W[i + h] == W[j + h]) h++;
        LCP[r] = (int32_t)h; if (h > 0) h--;
    }
    long maxl = 0, arg = 0;
    for (long r = 1; r < N; r++) if (LCP[r] > maxl) { maxl = LCP[r]; arg = r; }
    long pa = SA[arg - 1], pb = SA[arg]; if (pa > pb) { long t = pa; pa = pb; pb = t; }
    printf("longest_repeat %ld at %ld %ld\n", maxl, pa, pb);
    /* p(n) for n = 1..maxl+2 */
    long NM = maxl + 3; if (NM > 80) NM = 80; long *dp = calloc(NM + 2, sizeof(long));
    for (long r = 0; r < N; r++) {
        long lo = LCP[r] + 1, hi = N - SA[r];
        if (hi > NM) hi = NM;
        if (lo <= hi) { dp[lo]++; dp[hi + 1]--; }
    }
    long acc = 0; printf("complexity");
    for (long n = 1; n <= NM; n++) { acc += dp[n]; printf(" %ld", acc); } printf("\n");
    /* number of repeated factors of the maximal length and of length maxl-1 */
    long cntmax = 0, cntm1 = 0;
    for (long r = 1; r < N; r++) { if (LCP[r] == maxl) cntmax++; if (LCP[r] >= maxl - 1) cntm1++; }
    printf("pairs_lcp_eq_max %ld pairs_lcp_ge_max-1 %ld\n", cntmax, cntm1);
    /* Z algorithm for prefix returns */
    int32_t *Z = SA; /* reuse */
    Z[0] = (int32_t)N; long L = 0, R = 0;
    for (long i = 1; i < N; i++) {
        long z = 0;
        if (i < R) { z = Z[i - L]; if (z > R - i) z = R - i; }
        while (i + z < N && W[z] == W[i + z]) z++;
        Z[i] = (int32_t)z; if (i + z > R) { L = i; R = i + z; }
    }
    long maxz = 0, argz = 0; for (long i = 1; i < N; i++) if (Z[i] > maxz) { maxz = Z[i]; argz = i; }
    printf("prefix_longest_recurrence %ld at %ld\n", maxz, argz);
    printf("rho");
    for (long k = 1; k <= maxz && k <= 60; k++) { long t = -1; for (long i = 1; i < N; i++) if (Z[i] >= k) { t = i; break; } printf(" %ld", t); }
    printf("\n");
    /* repetitions: for period p, maximal runs with W[i]=W[i+p] */
    int PMAX = 1000; long bestsq = 0, bestsqpos = -1; double bestexp = 0; long bestexpp = 0, bestexppos = 0, bestrunlen = 0;
    long sqcount_by_p[64] = {0};
    for (int p = 1; p <= PMAX && p < N; p++) {
        long run = 0;
        for (long i = 0; i + p < N; i++) {
            if (W[i] == W[i + p]) run++;
            else run = 0;
            /* run = length of the current block of agreements ending at i; the repetition has length run+p */
            if (run >= p && run == p) { if (p < 64) sqcount_by_p[p]++; if (p > bestsq) { bestsq = p; bestsqpos = i - run + 1; } }
            double e = (double)(run + p) / p;
            if (run >= 1 && p > 1 && e > bestexp) { bestexp = e; bestexpp = p; bestexppos = i - run + 1; bestrunlen = run + p; }
        }
    }
    printf("longest_square_period %ld at %ld\n", bestsq, bestsqpos);
    printf("max_exponent_period>1 %.4f period %ld at %ld length %ld\n", bestexp, bestexpp, bestexppos, bestrunlen);
    printf("squares_by_period"); for (int p = 1; p < 40; p++) printf(" %ld", sqcount_by_p[p]); printf("\n");
    /* Manacher on odd and even palindromes */
    {
        long M = 2 * N + 1; int32_t *P = malloc(sizeof(int32_t) * M);
        long C = 0, Rr = 0, best = 0, bestc = 0;
        for (long i = 0; i < M; i++) {
            long mir = 2 * C - i; long rad = 0;
            if (i < Rr) { rad = P[mir]; if (rad > Rr - i) rad = Rr - i; }
            /* positions in transformed string: even = separators, odd = letters */
            while (i - rad - 1 >= 0 && i + rad + 1 < M) {
                long a = i - rad - 1, b = i + rad + 1;
                if ((a & 1) == 0) { rad++; continue; } /* separators match */
                if (W[(a - 1) / 2] == W[(b - 1) / 2]) rad++; else break;
            }
            P[i] = (int32_t)rad; if (i + rad > Rr) { C = i; Rr = i + rad; }
            if (rad > best) { best = rad; bestc = i; }
        }
        printf("longest_palindrome %ld starting_at %ld\n", best, (bestc - best) / 2);
        free(P);
    }
    /* recurrence R(n) for n <= 13 using codes */
    printf("recurrence_maxgap");
    for (int n = 1; n <= 13 && n <= N; n++) {
        long K = 1; for (int t = 0; t < n; t++) K *= 3;
        int32_t *last = malloc(sizeof(int32_t) * K); for (long t = 0; t < K; t++) last[t] = -1;
        long code = 0, pw = K / 3, maxgap = 0, seen = 0;
        for (long i = 0; i < N; i++) {
            if (i >= n) code -= W[i - n] * pw;
            code = code * 3 + W[i];
            if (i >= n - 1) {
                long st = i - n + 1;
                long g = (last[code] < 0) ? st + 1 : st - last[code];
                if (last[code] < 0) seen++;
                if (g > maxgap) maxgap = g; last[code] = (int32_t)st;
            }
        }
        printf(" %ld", maxgap); free(last);
        (void)seen;
    }
    printf("\n");
    /* runs */
    long hist[64] = {0}; long maxrun = 0, maxrunpos = 0, nruns = 0; long trans[3][3] = {{0}};
    long i = 0; int prev = -1;
    while (i < N) { long j = i; while (j < N && W[j] == W[i]) j++;
        long k = j - i; if (j < N || i == 0) { /* count all; last run may be truncated */ }
        if (k < 64) hist[k]++; if (k > maxrun) { maxrun = k; maxrunpos = i; }
        if (prev >= 0) trans[prev][W[i]]++; prev = W[i]; nruns++; i = j; }
    printf("runs %ld maxrun %ld at %ld\n", nruns, maxrun, maxrunpos);
    printf("runhist"); for (int k = 1; k <= maxrun && k < 64; k++) printf(" %ld", hist[k]); printf("\n");
    printf("run_transitions %ld %ld %ld %ld %ld %ld\n", trans[0][1], trans[0][2], trans[1][0], trans[1][2], trans[2][0], trans[2][1]);
    return 0;
}
