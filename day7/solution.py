from collections import defaultdict, deque


def parse_input(text: str):
    # map each point to the instruction that defines it, parsed once and shared by every locate call
    locations = {}
    for instruction in text.splitlines():
        instruction = instruction.strip()
        if "is at" in instruction:
            name, rest = instruction.split(" is at ")
            x, y = map(int, rest.split(","))
            locations[name] = (x, y)
        elif "from" in instruction:
            name, rest = instruction.split(" is ")
            offset, from_name = rest.split(" from ")
            dx, dy = map(int, offset.split(","))
            locations[name] = (dx, dy, from_name)
        elif "between" in instruction:
            name, rest = instruction.split(" is ")
            others = rest.removeprefix("between ")
            other1, other2 = others.split(" and ")
            locations[name] = (other1, other2)
    return locations


def resolve_all(locations) -> dict[str, tuple[int, int]]:
    # i will do topological sort here
    dependents = defaultdict(list)
    waiting = {}
    queue = deque()
    for name, value in locations.items():
        if len(value) == 2 and isinstance(value[0], int):
            queue.append(name)
        else:
            dependencies = {value[2]} if len(value) == 3 else set(value)
            waiting[name] = len(dependencies)
            for d in dependencies:
                dependents[d].append(name)

    resolved = {}
    while queue:
        name = queue.popleft()
        value = locations[name]
        if len(value) == 3:
            dx, dy, from_name = value
            x, y = resolved[from_name]
            resolved[name] = (x + dx, y + dy)
        elif isinstance(value[0], str):
            (x1, y1), (x2, y2) = resolved[value[0]], resolved[value[1]]
            resolved[name] = ((x1 + x2) // 2, (y1 + y2) // 2)
        else:
            resolved[name] = value
        for child in dependents[name]:
            waiting[child] -= 1
            if waiting[child] == 0:
                queue.append(child)
    return resolved


def locate(locations, target: str) -> tuple[int, int] | None:
    return resolve_all(locations).get(target)


def part1(locations) -> tuple[int, int]:
    # we will find the location of SHOVEL
    return locate(locations, "SHOVEL")


def part2(locations) -> tuple[int, int]:
    # we will find all the locations of all the names, the ones that can never be resolved are left out
    all_locations = resolve_all(locations)
    # now that we have all locations the intersection of all the locations shaped as an X is the location of the treasure. The intersection of all the locations is the average of all the x coordinates and the average of all the y coordinates.
    x_coords = [loc[0] for loc in all_locations.values()]
    y_coords = [loc[1] for loc in all_locations.values()]
    avg_x = sum(x_coords) // len(x_coords)
    avg_y = sum(y_coords) // len(y_coords)
    return (avg_x, avg_y)


if __name__ == "__main__":
    with open("input.txt", "r") as f:
        locations = parse_input(f.read().strip())
        print(part2(locations))
