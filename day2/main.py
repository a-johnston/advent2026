pattern = 'roygbv'
indexes = dict(zip(pattern, range(len(pattern))))
dist = {
    (a, b): ((indexes[b] - indexes[a]) % 6) or 6
    for a in pattern for b in pattern
}

def walk(program: str) -> int:
    return sum(dist[ab] for ab in zip('r' + program, program))


def big_walk(program: str) -> int:
    parts = (char * program.count(char) for char in pattern[0] + pattern[:0:-1])
    return walk(''.join(parts))


def main() -> None:
    ex1 = ('Example', 'example1.txt')
    ex2 = ('Example', 'example2.txt')
    inp = ('Input', 'input.txt')
    parts = (('Part 1', walk, (ex1, inp)), ('Part 2', big_walk, (ex2, inp)))
    for part, fn, files in parts:
        print('\n', part)
        for name, file in files:
            print('\n', name)
            with open(file) as handle:
                lines = handle.read().strip().split()
            for line in lines:
                hint = line if len(line) < 10 else line[:10] + '...'
                print('> ', hint, fn(line))


if __name__ == '__main__':
    main()
