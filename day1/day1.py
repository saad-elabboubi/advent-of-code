from collections import Counter


def solve(input: list[str]):
    res = 1
    freq_list = Counter(input).most_common()
    least_frequent = freq_list[-3:]
    for char, count in least_frequent:
        res *= int(char)
    return res


with open("test.txt") as f:
    input = f.read().strip().splitlines()
    solve(input)
    assert solve(input) == 193050

with open("input.txt") as f:
    input = f.read().strip().splitlines()
    print(solve(input))
