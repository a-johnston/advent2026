Rows = list[list[bool]]

def parse(s: str) -> Rows:
    return [[x == '#' for x in y] for y in s.strip().split()]

def count_aligned_squares(rows: Rows) -> int:
    count = 0
    for j, row in enumerate(rows):
        places = [i for i, x in enumerate(row) if x]
        for idx, i in enumerate(places):
            for ii in places[idx + 1:]:
                d = ii - i
                if j + d >= len(rows):
                    break
                low_row = rows[j + d]
                if low_row[i] and low_row[ii]:
                    count += 1
    return count


def count_free_squares(rows: Rows) -> int:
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
    parts = (
        ('Part 1', count_aligned_squares, (ex1, inp)),
        ('Part 2', count_free_squares, (ex2, inp)),
    )
    for part, fn, files in parts:
        print(part)
        for name, file in files:
            print(name)
            with open(file) as handle:
                sections = handle.read().strip().split('\n\n')
            for i, s in enumerate(sections):
                print(i, ':', fn(parse(s)))


if __name__ == '__main__':
    main()
