"""Classify smooth rises using the largest 19-smooth neighbors in Lehmer's Table A."""

from _perm_common import T


def smooth_numbers(primes, limit):
    values = {1}
    for prime in primes:
        for value in list(values):
            while value <= limit // prime:
                value *= prime
                values.add(value)
    return values


def next_rising_input(x):
    y = T(x)
    while y % 3 == 0:
        y = T(y)
    return y


def rise_graph(smooth):
    graph = {}
    for lower in smooth:
        upper = lower + 1
        if upper not in smooth:
            continue
        for four_x, three_y in ((lower, upper), (upper, lower)):
            if four_x % 4 or three_y % 3:
                continue
            x, y = four_x // 4, three_y // 3
            assert x % 3 and T(x) == y
            graph[x] = next_rising_input(x)
    return graph


def smooth_hit_counts(inputs, window):
    """For each possible first hit, count all hits in the following window."""
    next_hit = {}
    for start in inputs:
        x = start
        for distance in range(1, window):
            x = next_rising_input(x)
            if x in inputs:
                next_hit[start] = x, distance
                break

    counts = {}
    for start in inputs:
        x, position, hits = start, 0, 1
        while x in next_hit:
            x, distance = next_hit[x]
            position += distance
            if position >= window:
                break
            hits += 1
        counts[start] = hits
    return counts


def main():
    primes = (2, 3, 5, 7, 11, 13, 17, 19)
    limit = 11_859_211
    smooth = smooth_numbers(primes, limit)
    assert sum(n + 1 in smooth for n in smooth) == 167
    graph = rise_graph(smooth)
    assert len(graph) == len(set(graph.values())) == 56

    paths = []
    for start in graph.keys() - set(graph.values()):
        path = [start]
        while path[-1] in graph:
            path.append(graph[path[-1]])
        paths.append(path)
    closed = graph.keys() - {x for path in paths for x in path}
    assert {x: graph[x] for x in closed} == {1: 1, 2: 2, 4: 5, 5: 7, 7: 4}
    assert [path for path in paths if len(path) > 5] == [[38, 34, 20, 8, 11, 10, 13, 17]]
    assert T(17) == 23

    small = rise_graph(smooth_numbers((2, 3, 5), limit))
    assert {x: T(x) for x in small} == {1: 1, 2: 3, 4: 5, 20: 27}
    assert small[20] == 8

    window = 65_536
    x = 8
    for _ in range(window):
        x = next_rising_input(x)
        assert x != 8
    inputs = graph.keys() - closed
    assert len(inputs) == 51
    counts = smooth_hit_counts(inputs, window)
    assert max(counts.values()) == 11
    assert {x for x in inputs if counts[x] == 11} == {56, 650}
    assert counts[8] == 6
    x = 650
    offsets = []
    for offset in range(49):
        if x in inputs:
            offsets.append(offset)
        if offset == 34:
            assert x == 8
        x = next_rising_input(x)
    assert offsets == [0, 28, 31, 32, 33, 34, 35, 36, 37, 47, 48]
    print("56 smooth rises; the only maximal open path of length at least five starts at 38 and has seven edges.")
    print("Rises supported on 2, 3, 5 start at 1, 2, 4, 20.")
    print("Outside the three small cycles, at most 11 of every 65,536 rises are 19-smooth; 56 and 650 attain 11.")


if __name__ == "__main__":
    main()
