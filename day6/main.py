from collections import defaultdict
from functools import partial


def walk(edges: dict[int, set[int]], start: int) -> dict[int, int]:
    distances = {start: 0}
    edge = [start]
    new = []
    for node in edge:
        dist = distances[node]
        for other in edges[node]:
            if other in distances:
                continue
            distances[other] = dist + 1
            edge.append(other)
    return distances


def parse_graph(s: str) -> dict[int, set[int]]:
    edges: dict[int, set[int]] = defaultdict(set)

    for connection in s.strip().split():
        a, *bs = map(int, connection.replace(',', '-').split('-'))
        for b in bs:
            edges[a].add(b)
            edges[b].add(a)
    return edges


def find_center(graph: dict[int, set[int]]) -> int:
    c1, c2, c3, _ = [i for i, edges in graph.items() if len(edges) == 2]
    dc1, dc2, dc3 = walk(graph, c1), walk(graph, c2), walk(graph, c3)
    center = [n for n in graph.keys() if dc1[n] == dc2[n] == dc3[n]]
    if len(center) != 1:
        raise ValueError(f'Got {center} instead of exactly one center')
    return center[0]


def get_node_position(
    n1: tuple[int, int],
    n2: tuple[int, int],
    n3: tuple[int, int],
    target: int,
    graph: dict[int, set[int]],
) -> tuple[int, int]:
    c1, c2, c3, _ = [i for i, edges in graph.items() if len(edges) == 2]
    dc1 = walk(graph, c1)
    # Don't pick the far corner from c1
    cc = min([c2, c3], key=lambda i: dc1[i])
    dc2 = walk(graph, cc)
    e = dc1[cc]

    def get_xy(i: int) -> tuple[int, int]:
        d1, d2 = dc1[i], dc2[i]
        # Technically scaled up x2
        return d1 + d2 - e, d1 - d2 + e

    (a1, b1), (a2, b2), (a3, b3) = n1, n2, n3
    (x1, y1), (x2, y2), (x3, y3), (xt, yt) = map(get_xy, (1, 2, 3, target))
    det = (x2 - x1) * (y3 - y1) - (x3 - x1) * (y2 - y1)
    if det == 0:
        raise ValueError('0 determinant')
    i = ((xt - x1) * (y3 - y1) + (yt - y1) * (x1 - x3)) / det
    j = ((xt - x1) * (y1 - y2) + (yt - y1) * (x2 - x1)) / det
    at = (a2 - a1) * i + (a3 - a1) * j + a1
    bt = (b2 - b1) * i + (b3 - b1) * j + b1
    if int(at) != at or int(bt) != bt:
        raise ValueError('Expected int solution but got', at, bt)
    return ','.join(map(str, map(int, (at, bt))))


def main() -> None:
    p2_ex = partial(get_node_position, (11, 20), (10, 22), (12,20), 7)
    p2_inp = partial(get_node_position, (47, 30), (29, 59), (56, 35), 2026)
    p1 = (('example.txt', find_center), ('input.txt', find_center))
    p2 = (('example.txt', p2_ex), ('input.txt', p2_inp))
    for part, inputs in (('Part 1', p1), ('Part 2', p2)):
        print(part)
        for file, fn in inputs:
            with open(file) as handle:
                print(file, fn(parse_graph(handle.read().strip())))


if __name__ == '__main__':
    main()
