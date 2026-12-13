def get_shortest_len(barcode: str) -> int:
    for i in range(1, len(barcode)):
        for j in range(i):
            s = set(barcode[j::i]) - {'?'}
            if len(s) > 1:
                break
        else:
            return i
    return len(barcode)


def sum_lens(s: str) -> int:
    return sum(map(get_shortest_len, s.strip().split()))


def long_len(s: str) -> int:
    return get_shortest_len(s.replace('\n', ''))


def main() -> None:
    ex1 = ('Example', 'example1.txt')
    ex2 = ('Example', 'example2.txt')
    inp = ('Input', 'input.txt')
    parts = (('Part 1', sum_lens, (ex1, inp)), ('Part 2', long_len, (ex2, inp)))
    for part, fn, files in parts:
        print(part)
        for name, file in files:
            with open(file) as handle:
                print(name, fn(handle.read()))


if __name__ == '__main__':
    main()
