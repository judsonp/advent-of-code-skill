def part1(text: str):
    total = 0
    for line in text.splitlines():
        a, b = (int(x) for x in line.split("-"))
        total += b - a + 1
    return total


def part2(text: str):
    raise NotImplementedError
