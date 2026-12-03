def solve(grid: list[str]) -> int:
    width = len(grid[0])
    height = len(grid)
    max_distance = min(width, height)
    res = 0
    for x in range(height):
        for y in range(width):
            if grid[x][y] == "#":
                res += has_square_rotated(grid, max_distance, x, y)
                res += has_square(grid, max_distance, x, y)

    return res


def has_square_rotated(grid: list[str], max_distance: int, x: int, y: int) -> int:
    number_of_squares = 0
    for distance in range(1, max_distance):
        # we will define a and b as the rotations such as a + b = distance
        for a in range(1, distance):
            b = distance - a
            pos = [x, y]
            steps = [(a, b), (-b, a), (-a, -b), (b, -a)]
            count = 0
            while (
                count < 4
                and 0 <= pos[0] < len(grid)
                and 0 <= pos[1] < len(grid[0])
                and grid[pos[0]][pos[1]] == "#"
            ):
                pos[0] += steps[count][0]
                pos[1] += steps[count][1]
                count += 1
            if count == 4:
                number_of_squares += 1
    return number_of_squares


def has_square(grid: list[str], max_distance: int, x: int, y: int) -> int:
    number_of_squares = 0
    for distance in range(1, max_distance):
        if x + distance < len(grid) and y + distance < len(grid[0]):
            if (
                grid[x][y + distance] == "#"
                and grid[x + distance][y] == "#"
                and grid[x + distance][y + distance] == "#"
            ):
                number_of_squares += 1
    return number_of_squares


if __name__ == "__main__":
    with open("input.txt") as f:
        print(solve(f.read().strip().splitlines()))
