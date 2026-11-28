"""Exact four-point exclusion and real-quadratic cycle counts."""
from itertools import combinations

import rings as RG
from check_rings import orbits_pi


def difference(p, q):
    return p[0] - q[0], p[1] - q[1]


def eisenstein():
    origin = (0, 0)
    points = [(a, b) for a in range(-3, 4) for b in range(-3, 4)
              if (a, b) > origin and RG.EIS.norm((a, b)) <= 7]
    states = {(origin,) + triple for triple in combinations(points, 3)
              if all(RG.EIS.norm(difference(p, q)) <= 7
                     for p, q in combinations(triple, 2))}
    graph = {}
    for state in states:
        targets = set()
        for anchor_digit in (-1, 0, 1):
            image = []
            for a, b in state:
                digit = (anchor_digit - a - b + 1) % 3 - 1
                u = a + digit - anchor_digit
                assert (u + b) % 3 == 0
                image.append(((2*u - b)//3, (u + b)//3))
            anchor = min(image)
            target = tuple(sorted(difference(p, anchor) for p in image))
            if target in states:
                targets.add(target)
        graph[state] = targets
    counts = [len(states)]
    while states:
        states = {s for s in states if graph[s] & states}
        counts.append(len(states))
        assert counts[-1] < counts[-2]
    assert counts == [215, 195, 149, 98, 24, 0]
    return counts


def real_quadratic():
    ring = RG.ZP2
    examples = 0
    for a in range(1, 8, 2):
        for b in range(-3, 4):
            c = a, b
            raw = RG.PiMap(ring, {1: ((1, 0), c)})
            raw_cycles = RG.all_cycles(raw)
            orbits, reduce = orbits_pi(ring, c)
            denominator = abs(ring.norm(c))
            for orbit in orbits:
                z = next(iter(orbit))
                numerator = ring.mul(z, ring.conj(c))
                integral_coords = sum(t % denominator == 0 for t in numerator)
                expected = (1, 2, 3)[integral_coords]
                assert expected == sum(reduce(cycle[0]) in orbit for cycle in raw_cycles)
                examples += 1
    return examples


if __name__ == "__main__":
    print("Eisenstein configuration counts:", eisenstein())
    print("Real-quadratic residue orbits checked:", real_quadratic())
