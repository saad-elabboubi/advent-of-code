def solve(input: list[str]) -> int:
    res = 0
    for line in input:
        res += repair(barcode=line)
    return res


def repair(barcode: str) -> int:
    # we will search for k which is the lenght of the instructions such as if p is pattern then
    # barcode[i] == p[i%k] , we can even binary search k from 1 to len(barcode) and check
    max_k = len(barcode)
    res = max_k
    for k in range(1, max_k):
        if can_repair(barcode, k):
            res = min(res, k)

    return res


def can_repair(barcode: str, k: int) -> bool:
    pattern = [None] * k
    for i in range(len(barcode)):
        if barcode[i] != "?":
            if pattern[i % k] == None:
                pattern[i % k] = barcode[i]
            elif pattern[i % k] != barcode[i]:
                return False
    return True


if __name__ == "__main__":
    with open("input.txt") as f:
        input = f.read().splitlines()
        print(solve(input))
