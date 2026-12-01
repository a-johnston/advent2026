from collections import Counter
from functools import partial, reduce
from heapq import nlargest, nsmallest


def get_product_of_n(file: str, top: bool, n: int = 3) -> int:
    data = map(int, open(file).read().strip().split())
    counts = ((v, k) for (k, v) in Counter(data).items())
    top_n = (nlargest if top else nsmallest)(n, counts)
    return reduce(lambda a, b: a * b, (x[1] for x in top_n))


if __name__ == '__main__':
    part1 = partial(get_product_of_n, top=True)
    part2 = partial(get_product_of_n, top=False)

    for header, fn in (('Part 1', part1), ('Part 2', part2)):
        print(header)
        for file in ('example.txt', 'input.txt'):
            print(file, fn(file))
