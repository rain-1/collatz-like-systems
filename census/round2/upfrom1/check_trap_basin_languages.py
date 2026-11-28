"""Check the suffix construction and actual opposing fates for the four trap maps."""
from systems import BY_ID, CT58_TRAPS, T


def valuation2(n):
    return (n & -n).bit_length() - 1


def multiplier(base):
    a = valuation2(base)
    return 3**a * (base >> a)**2


def check_pumping_gaps():
    for base in range(2, 25):
        B = multiplier(base)
        for period in (1, 3, 8, 11):
            b = B**(256*period)
            s = valuation2(b-1)
            assert s >= 8
            r = pow((b-1) >> s, -1, 256)
            gap = 256*period*r
            assert gap % period == 0
            assert pow(B, gap, 2**(s+8)) == 1 + 2**s


def check_witness(base, gap):
    B = multiplier(base)
    s = valuation2(B**gap-1)
    assert ((B**gap-1) >> s) % 256 == 1
    p = s+8
    while pow(2, p, B) != 1:
        p += 1
    n = (2**p-1)//B
    traps = {
        "up_ct11": lambda x: x % 4 == 3,
        "up_ct35": lambda x: x % 8 == 7 or x % 32 == 27,
        "up_ct58": lambda x: x % 256 in CT58_TRAPS,
        "up_ct3": lambda x: x % 8 == 7,
    }
    for name, trapped in traps.items():
        step = BY_ID[name]["step"]
        short = base**2*n+1
        for _ in range(2*valuation2(base)+p):
            assert not trapped(short)
            short = step(short)
        assert short == 1 and step(step(short)) == 1
        long = base**(2*(1+gap))*n+1
        for _ in range(2*valuation2(base)*(1+gap)+s):
            if trapped(long):
                break
            assert step(long) == T(long)
            long = step(long)
        assert trapped(long) and step(long) > long and trapped(step(long))


if __name__ == "__main__":
    check_pumping_gaps()
    for base, gap in ((2, 1), (3, 1), (6, 43), (10, 39)):
        check_witness(base, gap)
    print("Verified modular construction and opposite-fate witnesses for four maps.")
