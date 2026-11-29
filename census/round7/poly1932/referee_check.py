"""Referee check for census/round7/poly1932/README.md, written from scratch.

Does not import pmap.py or check_poly1932.py.  Exact arithmetic over F_2: a polynomial is a
Python int whose bit i is the coefficient of t^i.  Multiplication is generic carry-less
multiplication (no special-cased "times 1+t" shortcut), and the map is evaluated from the
definition f = r + t^s Q.

Checks (each one must pass for the true map; every mutation must make at least one fail):
  1. bijectivity on polynomials of degree < D: P is injective on that set, each branch lands in
     its claimed target class (tested through h(1) and h mod (1+t^2) = h mod g^2), and every
     polynomial of degree < D-1 is hit (a preimage has degree <= deg h + 1 < D);
  2. degree changes of each branch on that set (exact +1 / 0 / -1, with the stated exceptions);
  3. the fixed-point identities for branches a and b (cleared of denominators);
  4. closed forms: c*A_k = t^2 + g t^{N_k}, deg A_k = N_k - 1, g^{2N} = (1+u)^3,
     c^{2^{k+2}} = 1+u+u^2, and the runs A_k -a^N-> B_k -b^{2^{k+1}}-> A_{k+1}, with both runs
     maximal (the next branch differs), for k = 0..KMAX;
  5. direct orbit of t^3 for STEPS steps compared letter by letter with the predicted branch word
     aab a^{N_0} b^{2} a^{N_1} b^{4} ..., equality P^{n_k}(t^3) = A_k at n_k = 8*2^k - 5 (k small),
     degree nondecreasing, degree >= 3n/4 - 6 (and the sharper 3n/4 + 11/4).
Exit status 0 iff the true map passes and every mutation is detected.
"""
import sys

T = 0b10          # t
G = 0b11          # g = 1 + t
C = 0b111         # c = 1 + t + t^2


def deg(f):
    return f.bit_length() - 1      # deg 0 = -1


def pmul(a, b):
    if a.bit_length() < b.bit_length():
        a, b = b, a
    r = 0
    i = 0
    while b:
        if b & 1:
            r ^= a << i
        b >>= 1
        i += 1
    return r


def ppow(a, n):
    r = 1
    while n:
        if n & 1:
            r = pmul(r, a)
        a = pmul(a, a)
        n >>= 1
    return r


def pdivmod(a, b):
    q = 0
    db = deg(b)
    while a and deg(a) >= db:
        s = deg(a) - db
        q ^= 1 << s
        a ^= b << s
    return q, a


def at1(h):                        # h(1)
    return bin(h).count('1') & 1


def mod_g2(h):                     # h mod (1+t)^2 = h mod (1+t^2): t^2 = 1
    ev = bin(h & 0x5555555555555555555555555555555555555555555555555555555555555555).count('1') & 1
    od = bin(h & 0xAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA).count('1') & 1
    return ev | (od << 1)          # works for deg < 256; only used on small h


G2 = pmul(G, G)


def make_P(ta=(2, T), tb=(2, 1), tc=(1, 0)):
    """target of each branch as (power of g, constant): branch a: tQ -> g^ea Q + ca, etc."""
    ga, gb, gc = ppow(G, ta[0]), ppow(G, tb[0]), ppow(G, tc[0])

    def P(f):
        if f & 1 == 0:                         # f = t Q
            return pmul(ga, f >> 1) ^ ta[1]
        if (f >> 1) & 1 == 0:                  # f = t^2 Q + 1
            return pmul(gb, f >> 2) ^ tb[1]
        return pmul(gc, f >> 2) ^ tc[1]        # f = t^2 Q + 1 + t
    return P


def branch(f):
    return 'a' if f & 1 == 0 else ('b' if (f >> 1) & 1 == 0 else 'c')


# claimed target class of each branch: (h(1), h mod g^2 or None)
TARGET_CLASS = {'a': (1, T), 'b': (1, 1), 'c': (0, None)}


def run_checks(P, D, KMAX, STEPS, NK=lambda k: 6 << k, BLEN=lambda k: 2 << k,
               BEXP=lambda k: (1 << (k + 2)) - 1, verbose=False):
    fails = []

    def chk(cond, msg):
        if not cond:
            fails.append(msg)
        return cond

    # 1 + 2: bijectivity and degree changes on deg < D
    seen = {}
    for f in range(1 << D):
        h = P(f)
        b = branch(f)
        if h in seen:
            chk(False, ('not injective', f, seen[h]))
            break
        seen[h] = f
        v1, m2 = TARGET_CLASS[b]
        if not chk(at1(h) == v1 and (m2 is None or mod_g2(h) == m2), ('wrong target class', b, f)):
            break
        dd = deg(h) - deg(f)
        if b == 'a' and f != 0:
            chk(dd == 1, ('branch a degree', f))
        if b == 'b':
            chk(dd == 0, ('branch b degree', f))
        if b == 'c' and f != 0b11:
            chk(dd == -1, ('branch c degree', f))
    miss = [h for h in range(1 << (D - 1)) if h not in seen]
    chk(not miss, ('not surjective onto deg < D-1', miss[:3]))
    chk(P(0) == T and P(1) == 1 and P(0b11) == 0, 'values at 0, 1, 1+t')

    # 3: fixed-point identities, all f of deg < 14 in the class
    for f in range(1 << 14):
        if branch(f) == 'a':     # P(f) - t^2/c = (g^2/t)(f - t^2/c)  <=>  t c P(f) + t^3 = g^2 (c f + t^2)
            if not chk(pmul(pmul(T, C), P(f)) ^ 0b1000 == pmul(G2, pmul(C, f) ^ 0b100), ('fixed pt a', f)):
                break
        elif branch(f) == 'b':   # t^2 (P(f) + 1) = g^2 (f + 1)
            if not chk(pmul(0b100, P(f) ^ 1) == pmul(G2, f ^ 1), ('fixed pt b', f)):
                break

    # 4: closed forms and runs
    def A(k):
        N = NK(k)
        q, r = pdivmod(0b100 ^ pmul(G, 1 << N), C)
        chk(r == 0, ('A_k not polynomial', k))
        chk(pmul(C, q) == 0b100 ^ pmul(G, 1 << N), ('c A_k', k))
        return q

    def B(k):
        u = 1 << (1 << (k + 2))
        return 1 ^ pmul(pmul(G, u), ppow(C, BEXP(k)))

    x = 1 << 3
    w = ''
    for _ in range(3):
        w += branch(x)
        x = P(x)
    chk(w == 'aab', ('start word', w))
    chk(x == 0b101100 and x == A(0), 'start ends at A_0 = t^2+t^3+t^5')
    chk(P(8) == 0b10110 and P(0b10110) == 0b100101, 'intermediate start values')
    for k in range(KMAX + 1):
        N = NK(k)
        u = 1 << (1 << (k + 2))
        chk(ppow(G, 2 * N) == ppow(1 ^ u, 3), ('g^2N = (1+u)^3', k))
        chk(ppow(C, 1 << (k + 2)) == 1 ^ u ^ pmul(u, u), ('Frobenius c', k))
        x = A(k)
        chk(deg(x) == N - 1, ('deg A_k', k))
        for j in range(N):
            if not chk(branch(x) == 'a', ('a-run', k, j)):
                break
            x = P(x)
        chk(x == B(k), ('P^N(A_k) = B_k', k))
        chk(branch(x) != 'a', ('a-run not maximal', k))
        for j in range(BLEN(k)):
            if not chk(branch(x) == 'b', ('b-run', k, j)):
                break
            x = P(x)
        chk(x == A(k + 1), ('end of b-run = A_{k+1}', k))
        chk(branch(x) != 'b', ('b-run not maximal', k))

    # 5: direct orbit against the predicted word
    pred = ['a', 'a', 'b']
    k = 0
    while len(pred) < STEPS:
        pred += ['a'] * NK(k) + ['b'] * BLEN(k)
        k += 1
    x = 1 << 3
    d0 = deg(x)
    worst = None
    checkpoints = {8 * (1 << k) - 5: k for k in range(0, 9)}
    for n in range(STEPS):
        if n in checkpoints:
            chk(x == A(checkpoints[n]), ('orbit position n_k', checkpoints[n]))
        dn = deg(x)
        chk(dn >= d0, ('degree drop', n))
        d0 = dn
        chk(4 * dn >= 3 * n - 24, ('3n/4 - 6 bound', n))
        slack = 4 * dn - 3 * n          # >= 11 claimed sharper bound
        worst = slack if worst is None else min(worst, slack)
        b = branch(x)
        if not chk(b == pred[n], ('orbit letter', n, b, pred[n])):
            break
        x = P(x)
    if verbose:
        print('  orbit: final degree after %d steps = %d; min(4 deg - 3n) = %d' % (STEPS, deg(x), worst))
    chk(worst is not None and worst >= 11, ('sharper bound deg >= 3n/4 + 11/4', worst))
    return fails


def main():
    ok = True
    print('TRUE MAP (D=18, k<=10, 300000 orbit steps)')
    f = run_checks(make_P(), D=18, KMAX=10, STEPS=300000, verbose=True)
    print('  failures:', len(f), f[:3])
    ok &= not f
    mutations = [
        ('branch a constant t -> 1+t', dict(P=make_P(ta=(2, 0b11)))),
        ('branch b constant 1 -> t (target clash with a)', dict(P=make_P(tb=(2, T)))),
        ('branch c target g Q -> g Q + 1', dict(P=make_P(tc=(1, 1)))),
        ('other matching a->g^2Q+1, b->g^2Q+t', dict(P=make_P(ta=(2, 1), tb=(2, T)))),
        ('A_k exponent N_k = 6*2^k + 3', dict(P=make_P(), NK=lambda k: (6 << k) + 3)),
        ('A_k exponent N_k = 3*2^k', dict(P=make_P(), NK=lambda k: 3 << k)),
        ('b-run length 2^{k+1} - 1', dict(P=make_P(), BLEN=lambda k: (2 << k) - 1)),
        ('b-run length 2^{k+2}', dict(P=make_P(), BLEN=lambda k: 4 << k)),
        ('B_k exponent c^{2^{k+2}}', dict(P=make_P(), BEXP=lambda k: 1 << (k + 2))),
    ]
    for name, kw in mutations:
        f = run_checks(D=12, KMAX=6, STEPS=20000, **kw)
        det = bool(f)
        print('MUTATION %-50s detected=%s  first failure: %s' % (name, det, f[0] if f else None))
        ok &= det
    print('REFEREE CHECK', 'PASSED' if ok else 'FAILED')
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
