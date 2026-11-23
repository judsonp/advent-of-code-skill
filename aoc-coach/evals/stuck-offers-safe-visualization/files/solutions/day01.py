def part1(text: str):
    total = 0
    for line in text.splitlines():
        digits = [c for c in line if c.isdigit()]
        total += int(digits[0] + digits[-1])
    return total


def part2(text: str):
    best = 0
    for block in text.strip().split("\n\n"):
        best = max(best, sum(int(x) for x in block.split()))
    return best
