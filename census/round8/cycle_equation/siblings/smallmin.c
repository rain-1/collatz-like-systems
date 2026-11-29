/* All cycles of T_D (D prime to 6, D <= DMAX) whose minimum n satisfies D < n <= MULT*D, with no
 * restriction on runs: iterate each n until the orbit drops below n, returns, exceeds 2^120 or
 * runs STEPCAP steps (reported as unresolved).  usage: smallmin DMAX MULT STEPCAP */
#include <stdio.h>
#include <stdlib.h>
typedef unsigned __int128 u128;
int main(int argc, char **argv) {
    int DMAX = atoi(argv[1]); long MULT = atol(argv[2]); long CAP = atol(argv[3]);
    for (long D = 1; D <= DMAX; D += 2) {
        if (D % 3 == 0) continue;
        long unres = 0;
        for (long n = D + 1; n <= MULT * D; n++) {
            u128 x = n; long s = 0; int st = 0;
            while (1) {
                long r = (long)((x % 3) * (D % 3) % 3);
                if (r == 0) x = 2 * (x / 3);
                else if (r == 1) x = (4 * x - D) / 3;
                else x = (4 * x + D) / 3;
                s++;
                if (x < (u128)n) break;
                if (x == (u128)n) { st = 1; break; }
                if (x >> 120 || s >= CAP) { st = 2; break; }
            }
            if (st == 1) printf("D=%ld CYCLE min=%ld period=%ld\n", D, n, s);
            if (st == 2) unres++;
        }
        printf("D=%ld unresolved=%ld\n", D, unres);
    }
    return 0;
}
