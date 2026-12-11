from math import isqrt


def parse_input(text: str) -> tuple[str, int, int]:
    lines = text.splitlines()
    seed = lines[0].split(": ")[1]
    start = int(lines[1].split(": ")[1])
    length = int(lines[2].split(": ")[1])
    return seed, start, length


def step(string: str, i: int) -> str:
    # here we take from  i and we add back the reverse
    string_to_add = string[i - 1 : 2 * i - 1][::-1]
    return string + string_to_add


def part1(seed: str, start: int, length: int) -> str:
    string = seed
    i = 1
    while len(string) < start + length:
        string = step(string, i)
        i += 1
    return string[start - 1 : start + length - 1]


def find_origin(seed: str, position: int) -> int:
    seed_length = len(seed)
    while position >= seed_length:
        # step n writes positions seed_length + (1 + 2 + ... + (n-1)) up to seed_length + (1 + 2 + ... + n) - 1
        k = position - seed_length
        n = (isqrt(1 + 8 * k) - 1) // 2
        while n * (n + 1) // 2 <= k:
            n += 1
        offset = position - (seed_length + (n - 1) * n // 2)
        # step n copied positions n-1 .. 2n-2 in reverse
        position = 2 * n - 2 - offset
    return position


def part2(seed: str, start: int, length: int) -> str:
    return "".join(
        seed[find_origin(seed, position)]
        for position in range(start - 1, start + length - 1)
    )


if __name__ == "__main__":
    with open("input.txt", "r") as f:
        seed, start, length = parse_input(f.read().strip())
        print(part1(seed, start, length))
        print(part2(seed, start, length))
