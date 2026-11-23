def parse(text):
    ranges = []
    for line in text.splitlines():
        a, b = (int(x) for x in line.split("-"))
        ranges.append((a, b))
    return ranges


def part1(text: str):
    checked = set()
    for a, b in parse(text):
        for lamp in range(a, b + 1):
            checked.add(lamp)
    return len(checked)


def part2(text: str):
    raise NotImplementedError
