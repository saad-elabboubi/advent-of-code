from collections import defaultdict
from math import isqrt

Connections = dict[int, set[int]]


def parse_input(text: str) -> Connections:
    connections = defaultdict(set)
    for line in text.splitlines():
        id, neighbors = line.split("-")
        id = int(id)
        neighbors = set(map(int, neighbors.split(",")))
        for neighbor in neighbors:
            connections[id].add(neighbor)
            connections[neighbor].add(id)
    return connections


def part1(connections: Connections) -> int:
    min_max = float("infinity")
    center = 0

    # we will try to find the center of the graph
    # the center is the node with the minimum maximum distance to all other nodes
    # we can use a BFS to find the distances from each node to all other nodes
    def bfs(start: int) -> int:
        distance = {start: 0}
        queue = [start]
        while queue:
            curr = queue.pop(0)
            for neighbor in connections[curr]:
                if neighbor not in distance:
                    distance[neighbor] = distance[curr] + 1
                    queue.append(neighbor)
        return distance[curr]

    for node in connections:
        max_distance = bfs(node)
        if max_distance < min_max:
            center = node
            min_max = max_distance
    return center


def part2(
    connections: Connections, anchors: dict[int, tuple[int, int]], target: int
) -> tuple[int, int]:
    # we will first find the corners of the grid and find one corner who is the opposite to the other
    corners = []
    for node in connections:
        if len(connections[node]) == 2:
            # this is a corner
            corner = node
            corners.append(corner)
    # lets call this corner A, we will find the other corner B opposite to A with bfs we know that the distanec is n-1
    A = corners[0]

    def bfs_full_distance(start: int):
        distance = {start: 0}
        queue = [start]
        while queue:
            curr = queue.pop(0)
            for neighbor in connections[curr]:
                if neighbor not in distance:
                    distance[neighbor] = distance[curr] + 1
                    queue.append(neighbor)
        return distance

    n = isqrt(len(connections))
    b = 0
    all_distances = bfs_full_distance(A)
    for node, dist in all_distances.items():
        if dist == n - 1 and node in corners:
            b = node

    # okay here we need some math to find the coordinates of the points when we access them though the corners
    # we will then use the anchors to find the exact coordinates
    # let A = (0,0) we know that B is (0,n-1) or (n-1,0) depending on the orientation of the grid
    # let (r,c) be the coordinates of a point in the grid, we know that the distance from A to (r,c) is r +c
    # and we know that the distance from B to (r,c) is either (n-1-r) + c or r + (n-1-c) depending on the orientation of the grid
    # here we will assume that the orientation is such that B is (0,n-1) and we will check if the coordinates are valid, if not we will assume the other orientation
    # then we have distA = r + c and distB = (n-1-r) + c = n-1-r+c => distA + distB = n-1 + 2c => c = (distA + distB - n + 1)/2
    # and r = distA - c
    # lets calculate with a BFS all the distances from A and B to all other nodes and store them in a dict
    distances_from_A = bfs_full_distance(A)
    distances_from_B = bfs_full_distance(b)

    def calculate_coordinates(node: int, rotation: int = 0) -> tuple[int, int]:
        distA = distances_from_A[node]
        distB = distances_from_B[node]
        c = (distA + distB - n + 1) // 2
        r = distA - c
        if rotation >= 4:
            r, c = c, r
        return [(r, c), (-c, r), (-r, -c), (c, -r)][rotation % 4]

    # lets now calculate the coordinates of the all the points
    for rotation in range(8):
        shift = (0, 0)
        for anchor_node, anchor_coords in anchors.items():
            if anchor_node in distances_from_A:
                anchor_coords_calculated = calculate_coordinates(anchor_node, rotation)
                shift = (
                    anchor_coords[0] - anchor_coords_calculated[0],
                    anchor_coords[1] - anchor_coords_calculated[1],
                )
                break
        # now we will check if the coordinates of all the anchors are valid with this rotation and shift
        valid = True
        for anchor_node, anchor_coords in anchors.items():
            if anchor_node in distances_from_A:
                anchor_coords_calculated = calculate_coordinates(anchor_node, rotation)
                anchor_coords_calculated = (
                    anchor_coords_calculated[0] + shift[0],
                    anchor_coords_calculated[1] + shift[1],
                )
                if anchor_coords_calculated != anchor_coords:
                    valid = False
                    break
        if valid:
            rotation_index = rotation
            break
    else:
        raise ValueError("no rotation/mirror matches the anchors")

    # now we know the rotation index we can calculate the coordinates of the target node
    target_coords = calculate_coordinates(target, rotation_index)
    return (target_coords[0] + shift[0], target_coords[1] + shift[1])


if __name__ == "__main__":
    with open("input.txt", "r") as f:
        connections = parse_input(f.read().strip())
        print(part1(connections))
        print(part2(connections, {1: (47, 30), 2: (29, 59), 3: (56, 35)}, 2026))
