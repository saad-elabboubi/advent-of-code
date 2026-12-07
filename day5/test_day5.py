import pytest

from day5.solution import map_instruction_to_function


# Contract: map_instruction_to_function(instruction: str) returns a callable that
# takes the stack (a list of single digits, most significant first) and mutates
# it in place. After every operation the stack holds the digits of the new value.
@pytest.mark.parametrize(
    "instruction, stack, expected",
    [
        # append a digit
        ("9", [], [9]),
        ("9", [1, 2], [1, 2, 9]),
        # multiply
        ("*9", [3], [2, 7]),
        ("*7", [0], [0]),
        # divide (exact divisions only)
        ("/2", [8], [4]),
        ("/2", [0], [0]),
        # replace digit
        ("1->9", [1, 2, 1], [9, 2, 9]),
        ("0->2", [1, 0, 0, 5], [1, 2, 2, 5]),
        ("1->9", [5, 0, 5], [5, 0, 5]),
        # backspace (remove last digit)
        ("bksp", [1, 2, 3], [1, 2]),
        ("bksp", [1, 0], [1]),
        # convert to octal
        ("oct", [8], [1, 0]),
        ("oct", [6, 4], [1, 0, 0]),
        # a press that would exceed four digits does nothing
        ("*2", [4, 0, 9, 6], [8, 1, 9, 2]),
        ("*2", [8, 1, 9, 2], [8, 1, 9, 2]),
        ("9", [1, 2, 3, 4], [1, 2, 3, 4]),
        ("9", [1, 2, 3], [1, 2, 3, 9]),
    ],
)
def test_map_instruction_to_function(
    instruction: str, stack: list[int], expected: list[int]
):
    function = map_instruction_to_function(instruction)
    function(stack)
    assert stack == expected
