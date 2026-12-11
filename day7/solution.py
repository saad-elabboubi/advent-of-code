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


def locate(locations, target: str) -> tuple[int, int] | None:
    # I think here we will eventually using dfs have a limit of recursion depth, so we will use a stack to avoid that and iterate
    # resolved points are written back into locations, so later calls reuse the work
    # a point that can never be resolved (missing dependency or cycle) is stored as None
    is_dead = lambda name: name not in locations or locations[name] is None
    # lets define some checks to know if this is a between instruction or a from instruction or a direct location
    direct_location = lambda name: (
        not is_dead(name)
        and len(locations[name]) == 2
        and all(isinstance(i, int) for i in locations[name])
    )
    offset_location = lambda name: len(locations[name]) == 3

    # we know the target name so we will use a stack to find its location
    stack = [target]
    while stack:
        current = stack[-1]
        if is_dead(current) or direct_location(current):
            stack.pop()
            continue

        value = locations[current]
        dependencies = [value[2]] if offset_location(current) else list(value)

        # a missing dependency, a dead one, or one already waiting on the stack (cycle) kills current too
        if any(is_dead(d) or d in stack for d in dependencies):
            locations[current] = None
            stack.pop()
        elif all(direct_location(d) for d in dependencies):
            if offset_location(current):
                dx, dy, from_name = value
                x, y = locations[from_name]
                locations[current] = (x + dx, y + dy)
            else:
                other1, other2 = value
                x1, y1 = locations[other1]
                x2, y2 = locations[other2]
                locations[current] = ((x1 + x2) // 2, (y1 + y2) // 2)
            stack.pop()
        else:
            # push one dependency at a time so the stack is always a single chain (keeps the cycle check correct)
            stack.append(next(d for d in dependencies if not direct_location(d)))

    return None if is_dead(target) else locations[target]


def part1(locations) -> tuple[int, int]:
    # we will find the location of SHOVEL
    return locate(locations, "SHOVEL")


def part2(locations) -> tuple[int, int]:
    # we will find all the locations of all the names, skipping the ones that can never be resolved
    all_locations = {}
    for name in list(locations):
        location = locate(locations, name)
        if location is not None:
            all_locations[name] = location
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
