from dataclasses import dataclass, field
from collections import defaultdict


@dataclass
class Node:
    i: int = -1
    j: int = -1
    edges: list = field(default_factory=list)


def parse_graph(s: str) -> dict[int, set[int]]:
    edges = defaultdict(set)
    for connection in s.strip().split():
        a, *bs = map(int, connection.replace(',', '-').split('-'))
        for b in bs:
            edges[a].add(b)
            edges[b].add(a)
    return edges


def find_center(s: str) -> int:
    edges = parse_graph(s)
    edge = [x for x in edges if len(edges[x]) < 4]
    new = []
    seen = set(edge)
    while True:
        for x in edge:
            for y in edges[x]:
                if y not in seen:
                    seen.add(y)
                    new.append(y)
        if len(new) == 1:
            return new[0]
        edge = new
        new = []
        if not edge:
            raise Exception('no center found')


def position(s: str) -> 


def main() -> None:
    for file in ('example.txt', 'input.txt'):
        with open(file) as handle:
            print(file, find_center(handle.read().strip()))


if __name__ == '__main__':
    main()
