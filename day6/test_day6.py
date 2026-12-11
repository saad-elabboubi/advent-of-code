import pytest

from day6.solution import parse_input, part1, part2

EXAMPLE = """7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3"""

# 4--9--2
# |  |  |
# 1--6--5
# |  |  |
# 3--8--7


def test_parse_input_is_undirected():
    connections = parse_input(EXAMPLE)
    assert connections[7] == {8, 5}
    assert connections[5] == {7, 6, 2}
    assert connections[6] == {9, 8, 1, 5}


def test_parse_input_lists_every_light():
    assert set(parse_input(EXAMPLE)) == set(range(1, 10))


def test_parse_input_connection_listed_once_is_symmetric():
    connections = parse_input("1-2\n2-3")
    assert connections == {1: {2}, 2: {1, 3}, 3: {2}}


def test_part1_example():
    assert part1(parse_input(EXAMPLE)) == 6


def test_part1_single_light():
    assert part1({1: set()}) == 1


def test_part1_3x3_with_different_ids():
    # a--b--c
    # |  |  |
    # d--e--f   ids: a=10 b=20 c=30 d=40 e=50 f=60 g=70 h=80 i=90
    # |  |  |
    # g--h--i
    text = "10-20,40\n20-30,50\n30-60\n40-50,70\n50-60,80\n60-90\n70-80\n80-90"
    assert part1(parse_input(text)) == 50


def test_part1_5x5_middle():
    #  1-- 2-- 3-- 4-- 5
    #  |   |   |   |   |
    #  6-- 7-- 8-- 9--10
    #  |   |   |   |   |
    # 11--12--13--14--15
    #  |   |   |   |   |
    # 16--17--18--19--20
    #  |   |   |   |   |
    # 21--22--23--24--25
    text = """1-2,6
2-3,7
3-4,8
4-5,9
5-10
6-7,11
7-8,12
8-9,13
9-10,14
10-15
11-12,16
12-13,17
13-14,18
14-15,19
15-20
16-17,21
17-18,22
18-19,23
19-20,24
20-25
21-22
22-23
23-24
24-25"""
    assert part1(parse_input(text)) == 13


def test_real_input_is_a_square_grid():
    with open("day6/input.txt") as f:
        connections = parse_input(f.read().strip())
    size = int(len(connections) ** 0.5)
    assert size * size == len(connections)
    assert size % 2 == 1  # odd side length, so a single middle light exists


EXAMPLE_ANCHORS = {1: (11, 20), 2: (10, 22), 3: (12, 20)}


def test_part2_example():
    assert part2(parse_input(EXAMPLE), EXAMPLE_ANCHORS, 7) == (12, 22)


@pytest.mark.parametrize(
    "light, expected",
    [
        (1, (11, 20)),
        (2, (10, 22)),
        (3, (12, 20)),
        (4, (10, 20)),
        (5, (11, 22)),
        (6, (11, 21)),
        (7, (12, 22)),
        (8, (12, 21)),
        (9, (10, 21)),
    ],
)
def test_part2_example_every_light(light, expected):
    assert part2(parse_input(EXAMPLE), EXAMPLE_ANCHORS, light) == expected


def test_part2_no_rotation():
    # 100,100 --> x
    #    |  4--9--2
    #    v  |  |  |
    #    y  1--6--5
    #       |  |  |
    #       3--8--7
    anchors = {1: (100, 101), 2: (102, 100), 3: (100, 102)}
    connections = parse_input(EXAMPLE)
    assert part2(connections, anchors, 4) == (100, 100)
    assert part2(connections, anchors, 7) == (102, 102)
    assert part2(connections, anchors, 6) == (101, 101)


def test_part2_rotated_90_degrees():
    # 3  1  4      x: -1..1
    # 8  6  9      y:  0..2
    # 7  5  2
    anchors = {1: (0, 0), 2: (1, 2), 3: (-1, 0)}
    connections = parse_input(EXAMPLE)
    assert part2(connections, anchors, 4) == (1, 0)
    assert part2(connections, anchors, 7) == (-1, 2)
    assert part2(connections, anchors, 6) == (0, 1)
