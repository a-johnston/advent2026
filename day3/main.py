def count_squares(s: str, aligned: bool) -> int:
    rows = [[x == '#' for x in y] for y in s.strip().split()]
    points = {
        (i, j)
        for j, r in enumerate(rows)
        for i, x in enumerate(r)
        if x
    }
    count = 0
    for ai, aj in points:
        for bi, bj in points:
            di = bi - ai
            dj = bj - aj
            if aligned and di and dj:
                continue
            if di <= 0 or dj < 0:
                continue
            c = (bi - dj, bj + di)
            d = (ai - dj, aj + di)
            if c in points and d in points:
                count += 1
    return count


def main() -> None:
    ex1 = ('Example', 'example1.txt')
    ex2 = ('Example', 'example2.txt')
    inp = ('Input', 'input.txt')
    parts = (('Part 1', True, (ex1, inp)), ('Part 2', False, (ex2, inp)))
    for part, aligned, files in parts:
        print(part)
        for name, file in files:
            print(name)
            with open(file) as handle:
                sections = handle.read().strip().split('\n\n')
            for i, s in enumerate(sections):
                print(i, ':', count_squares(s, aligned))


if __name__ == '__main__':
    main()
