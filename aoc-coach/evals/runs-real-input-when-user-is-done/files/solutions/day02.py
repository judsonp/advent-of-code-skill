def parse(text):
    return [tuple(int(x) for x in line.split(",")) for line in text.splitlines()]


def part1(text: str):
    return sum(1 for a, b in parse(text) if a < b)


def part2(text: str):
    return sum(1 for a, b in parse(text) if (a + b) % 3 == 0)
