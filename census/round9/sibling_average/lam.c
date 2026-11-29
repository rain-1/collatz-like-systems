/* lam.c -- the admissible length lambda(D) of a denominator D (D odd, prime to 3):
 *
 *     lambda(D) = min { L >= 1 : D divides 3^L - 2^E for some E with L <= E <= 2L }.
 *
 * Theorem N (THEORY.md): a cycle of T (the 1932 map extended to rationals) of exact length L whose
 * reduced denominator is d satisfies d | 3^L - 2^E (E = L + number of rises), so L >= lambda(d).
 * In particular T_D has no NEW cycle (reduced denominator exactly D) of length < lambda(D).
 *
 * Method: for each D keep 3^L mod D and a direct-address table pos[r] = least E <= 2*LMAX with
 * 2^E = r (mod D), filled for E = 0..min(ord-1, 2*LMAX) where ord = ord_D(2) is detected on the way.
 * If ord <= 2*LMAX the residues of 2^E are periodic with period ord and the admissible E form
 * the class pos[r] + ord*Z; otherwise the only E <= 2*LMAX with 2^E = r is pos[r].
 * Output:  LAM D lambda   (lambda = 0 means lambda > LMAX)  for every D <= DMAX prime to 6.
 * Build: gcc -O2 -o lam lam.c ;  run: ./lam DMAX LMAX
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>

int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "usage: lam DMAX LMAX\n"); return 2; }
    long DMAX = atol(argv[1]); int LMAX = atoi(argv[2]);
    int32_t *pos = malloc(sizeof(int32_t) * (DMAX + 1));
    if (!pos) return 3;
    for (long i = 0; i <= DMAX; i++) pos[i] = -1;
    int64_t *touched = malloc(sizeof(int64_t) * (2 * LMAX + 2));
    for (long D = 1; D <= DMAX; D++) {
        if (D % 2 == 0 || D % 3 == 0) continue;
        int lam = 0;
        if (D == 1) { printf("LAM 1 1\n"); continue; }
        /* table of 2^E mod D */
        int nt = 0; long ord = 0; uint64_t t = 1 % D;
        for (int E = 0; E <= 2 * LMAX; E++) {
            if (E > 0 && t == 1) { ord = E; break; }
            if (pos[t] < 0) { pos[t] = E; touched[nt++] = (int64_t)t; }
            t = (t * 2) % D;
        }
        uint64_t th = 1;
        for (int L = 1; L <= LMAX; L++) {
            th = (th * 3) % D;
            int e0 = pos[th];
            if (e0 < 0) continue;
            long E;
            if (ord) { /* least E >= L in e0 + ord*Z */
                if (e0 >= L) E = e0; else E = e0 + ((L - e0 + ord - 1) / ord) * ord;
            } else E = e0;
            if (E >= L && E <= 2 * L) { lam = L; break; }
        }
        for (int i = 0; i < nt; i++) pos[touched[i]] = -1;
        printf("LAM %ld %d\n", D, lam);
    }
    return 0;
}
