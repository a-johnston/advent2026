import argparse
import heapq
from collections import Counter
from functools import reduce


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--min', action='store_true')
    parser.add_argument('--n', type=int, default=3)
    parser.add_argument('file')
    args = parser.parse_args()

    example = map(int, open(args.file).read().strip().split())
    counts = [(v, k) for (k, v) in Counter(example).items()]
    top_n = (heapq.nsmallest if args.min else heapq.nlargest)(args.n, counts)
    product = reduce(lambda a, b: a * b, (x[1] for x in top_n))
    print(args.file, product)


if __name__ == '__main__':
    main()
