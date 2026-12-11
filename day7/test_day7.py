from day7.solution import locate, parse_input, part1

EXAMPLE = """A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B"""


def test_location_given_directly():
    instructions = parse_input("X is at 123,456")
    assert locate(instructions, "X") == (123, 456)


def test_location_offset_from_another():
    instructions = parse_input("X is at 123,456\nY is -2,+8 from X")
    assert locate(instructions, "Y") == (121, 464)


def test_location_between_two_others():
    instructions = parse_input(
        "X is at 123,456\nY is -2,+8 from X\nZ is between X and Y"
    )
    assert locate(instructions, "Z") == (122, 460)


def test_zero_offset_is_same_place():
    instructions = parse_input("H is at 5,7\nG is +0,-0 from H")
    assert locate(instructions, "G") == (5, 7)


def test_location_can_depend_on_a_later_line():
    instructions = parse_input("Y is +1,+1 from X\nX is at 10,20")
    assert locate(instructions, "Y") == (11, 21)


def test_names_sharing_letters_are_different_locations():
    instructions = parse_input("A is at 1,1\nAB is at 2,2\nABC is +10,+0 from AB")
    assert locate(instructions, "A") == (1, 1)
    assert locate(instructions, "ABC") == (12, 2)


def test_example_each_step():
    instructions = parse_input(EXAMPLE)
    assert locate(instructions, "B") == (10623, 13546)
    assert locate(instructions, "D") == (10501, 13717)
    assert locate(instructions, "C") == (10410, 13777)
    assert locate(instructions, "SHOVEL") == (10185, 13797)


def test_part1_example():
    assert part1(parse_input(EXAMPLE)) == (10185, 13797)


def test_part1_ignores_unrelated_broken_instructions():
    instructions = parse_input("SHOVEL is at 1,2\nG is +0,-0 from H")
    assert part1(instructions) == (1, 2)
