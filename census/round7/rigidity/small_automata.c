/* Exhaustive enumeration of small complete DFAs in base b, reading either
 * most-significant digit first (order=0, canonical digits, no leading zeros)
 * or least-significant digit first (order=1, canonical digits).
 * For every DFA (start state 0) and every set of accepting states, test
 *     n accepted and G(n) <= N  =>  G(n) accepted        for 1 <= n <= N,
 * where G is the 1932 permutation.  Survivors are classified: the rigidity
 * theorem predicts that the accepted set restricted to [1,N] is U or
 * [1,N] minus U, where U is a union of the four known cycles (all elements
 * <= 111).  Any other survivor is printed and the exit status is 1.
 *
 * usage: small_automata BASE STATES ORDER N [MAPID]
 * MAPID 1 replaces G by n -> n+2 (a self-test: the odd numbers are a
 * nontrivial forward-closed 2-automatic set, so the run must report it).
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int MAPID = 0;
static long G(long n) { if (MAPID == 1) return n + 2; long q = n / 3, r = n % 3; return r == 0 ? 2*q : (r == 1 ? 4*q+1 : 4*q+3); }

static int cyc[112]; /* cycle id of n <= 111, or -1 */

int main(int argc, char **argv) {
    if (argc != 5 && argc != 6) { fprintf(stderr, "usage\n"); return 2; }
    if (argc == 6) MAPID = atoi(argv[5]);
    int b = atoi(argv[1]), Q = atoi(argv[2]), order = atoi(argv[3]);
    long N = atol(argv[4]);
    /* known cycles */
    long cycles[4][12] = {{1},{2,3},{4,5,7,9,6},{44,59,79,105,70,93,62,83,111,74,99,66}};
    int clen[4] = {1,2,5,12};
    for (int i = 0; i < 112; i++) cyc[i] = -1;
    for (int c = 0; c < 4; c++) {
        for (int j = 0; j < clen[c]; j++) {
            long x = cycles[c][j];
            if (MAPID == 0 && G(x) != cycles[c][(j+1) % clen[c]]) { fprintf(stderr, "bad cycle\n"); return 3; }
            cyc[x] = c;
        }
    }
    int T = b * Q;                       /* transition entries */
    int *delta = calloc(T, sizeof(int));
    /* state of n for each start state (lsd needs run from every state) */
    int *st = malloc(sizeof(int) * (N + 1) * (order ? Q : 1));
    long *gn = malloc(sizeof(long) * (N + 1));
    for (long n = 1; n <= N; n++) gn[n] = G(n);
    long tables = 1; for (int i = 0; i < T; i++) tables *= Q;
    long survivors = 0, trivial = 0, bad = 0, checked = 0;
    for (long code = 0; code < tables; code++) {
        long c = code;
        for (int i = 0; i < T; i++) { delta[i] = c % Q; c /= Q; }
        long computed = 0;
#define ENSURE(M) while (computed < (M)) { long n_ = ++computed; \
            if (order == 0) { long p_ = n_ / b; int s_ = (p_ == 0) ? 0 : st[p_]; st[n_] = delta[s_ * b + (n_ % b)]; } \
            else { for (int q_ = 0; q_ < Q; q_++) { int q2_ = delta[q_ * b + (n_ % b)]; long p_ = n_ / b; \
                   st[n_ * Q + q_] = (p_ == 0) ? q2_ : st[p_ * Q + q2_]; } } }
        for (int acc = 0; acc < (1 << Q); acc++) {
            checked++;
            int ok = 1;
            for (long n = 1; n <= N && ok; n++) {
                long m = gn[n];
                if (m > N) { ENSURE(n); continue; }
                ENSURE(m > n ? m : n);
                int sn = order ? st[n * Q] : st[n];
                int sm = order ? st[m * Q] : st[m];
                if (((acc >> sn) & 1) && !((acc >> sm) & 1)) ok = 0;
            }
            if (!ok) continue;
            survivors++;
            ENSURE(N);
            /* classify: membership beyond 111 must be constant, and the
               membership on [1,111] must be a union of cycles or complement */
            int first = -1, okc = 1;
            for (long n = 112; n <= N; n++) {
                int sn = order ? st[n * Q] : st[n];
                int a = (acc >> sn) & 1;
                if (first < 0) first = a; else if (a != first) { okc = 0; break; }
            }
            int cv[4] = {-1,-1,-1,-1};
            for (long n = 1; n <= 111 && okc; n++) {
                int sn = order ? st[n * Q] : st[n];
                int a = (acc >> sn) & 1;
                if (cyc[n] < 0) { if (a != first) okc = 0; }
                else {
                    int k = cyc[n];
                    if (cv[k] < 0) cv[k] = a; else if (cv[k] != a) okc = 0;
                }
            }
            if (okc) trivial++;
            else {
                bad++;
                if (bad <= 10) {
                    printf("NONTRIVIAL survivor code=%ld acc=%d members:", code, acc);
                    int shown = 0;
                    for (long n = 1; n <= N && shown < 30; n++) {
                        int sn = order ? st[n * Q] : st[n];
                        if ((acc >> sn) & 1) { printf(" %ld", n); shown++; }
                    }
                    printf("\n");
                }
            }
        }
    }
    printf("base=%d states=%d order=%s N=%ld automata=%ld survivors=%ld trivial=%ld nontrivial=%ld\n",
           b, Q, order ? "lsd" : "msd", N, checked, survivors, trivial, bad);
    return bad ? 1 : 0;
}
