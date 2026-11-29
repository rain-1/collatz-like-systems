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
            while y % 3 == 0:
                y = T(y)
            graph[x] = y
    return graph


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
    print("56 smooth rises; the only maximal open path of length at least five starts at 38 and has seven edges.")
    print("Rises supported on 2, 3, 5 start at 1, 2, 4, 20.")


if __name__ == "__main__":
    main()
