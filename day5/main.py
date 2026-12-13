def get_button_op(button: str) -> Callable[[int], int]:
    if '*' in button:
        m = int(button[-2])
        return lambda x: x * m
    if '/' in button:
        m = int(button[-2])
        return lambda x: x // m
    if '->' in button:
        a = button[1]
        b = button[-2]
        return lambda x: int(str(x).replace(a, b))
    if 'oct' in button:
        return lambda x: int(oct(x)[2:])
    if 'bksp' in button:
        return lambda x: x // 10
    d = int(button[-2])
    return lambda x: x * 10 + d


def sum_unique(s: str, limit: int = 3) -> int:
    buttons = list(map(get_button_op, s.split()))
    seen: set[int] = set()
    edge = [(0, 0)]
    new = []
    while True:
        for val, count in edge:
            if val in seen or count > limit or val > 9999:
                continue
            seen.add(val)
            for button in buttons:
                new.append((button(val), count + 1))
        edge = new
        if not edge:
            break
        new = []
    return sum(seen)


def main() -> None:
    for part, limit in (('Part 1', 3), ('Part 2', 10 ** 10)):
        print(part)
        for file in ('example.txt', 'input.txt'):
            with open(file) as handle:
                print(file, sum_unique(handle.read().strip(), limit))

if __name__ == '__main__':
    main()
