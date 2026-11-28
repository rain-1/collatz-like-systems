"""Verify the negative-basin grammar against the original raw census maps."""
from systems import split_table, table_step


def crossing_sets(max_a, limit):
    sets = [set(), set()]
    for a in range(2, max_a + 1):
        d = 3**a
        roots = {u for u in range(1, min(d, limit + 1))
                 if u % 4 == d % 4 or (u < d//3 and u % 4 == -d % 4)}
        pending = list(roots)
        pending.extend(4*v + d//3 for v in sets[-1] if 4*v + d//3 <= limit)
        found = set()
        while pending:
            v = pending.pop()
            assert v not in found
            found.add(v)
            pending.extend(n for n in (2*v, 4*v + d) if n <= limit)
        sets.append(found)
    return sets


def run_checks():
    limit = 4096
    crossing = crossing_sets(7, limit)
    assert sum(u not in crossing[2] for u in range(1, 3001)) == 2659
    for a in range(8):
        for w in (1, 5, 7, 25):
            d = 3**a * w
            step = table_step(*split_table(d))
            for u in range(1, limit + 1):
                n = -u
                while n < 0:
                    n = step(n)
                assert (n == 0) == (u % w == 0 and u//w not in crossing[a])
                if n and w == 1:
                    assert a >= 2
                    seen = set()
                    while n not in seen:
                        seen.add(n)
                        n = step(n)
                    assert n in (d//3, 4*d//3, 2*d//3)
    print("Negative basins verified on 4,096 starts for each of 32 shifts.")


if __name__ == "__main__":
    run_checks()
