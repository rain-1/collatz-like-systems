/* prints REM2[rho][bx][bn] for sampled indices (pseudo-random, fixed seed) to cross-check the
   long double table against exact decimal arithmetic (check_rem2.py). */
#define main enum_main
#include "enum_cycles.c"
#undef main
int main(void) {
    build_rem2();
    unsigned s = 12345;
    for (int i = 0; i < 400; i++) {
        s = s * 1103515245u + 12345u; int rho = (s >> 8) % (R0 + 1);
        s = s * 1103515245u + 12345u; int bx = (s >> 8) % (BMAX + 1);
        s = s * 1103515245u + 12345u; int bn = 1 + (s >> 8) % BN;
        printf("%d %d %d %llu\n", rho, bx, bn, REM2[rho][bx][bn]);
    }
    return 0;
}
