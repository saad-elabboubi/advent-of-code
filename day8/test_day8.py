import pytest

from day8.solution import parse_input, part1, step

EXAMPLE = """Seed: abcde
Password start: 60
Password length: 8"""


def test_parse_input():
    assert parse_input(EXAMPLE) == ("abcde", 60, 8)


@pytest.mark.parametrize(
    "n, before, after",
    [
        (1, "abcde", "abcdea"),
        (2, "abcdea", "abcdeacb"),
        (3, "abcdeacb", "abcdeacbedc"),
        (4, "abcdeacbedc", "abcdeacbedccaed"),
        (5, "abcdeacbedccaed", "abcdeacbedccaedebcae"),
        (6, "abcdeacbedccaedebcae", "abcdeacbedccaedebcaecdebca"),
        (
            11,
            "abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccd",
            "abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccdceacbedeacc",
        ),
    ],
)
def test_step(n, before, after):
    assert step(before, n) == after


def test_step_copies_in_reverse_order():
    assert step("xyz", 1) == "xyzx"
    assert step("wxyz", 2) == "wxyzyx"


def test_part1_example():
    assert part1("abcde", 60, 8) == "dceacbed"


def test_part1_password_inside_the_seed():
    assert part1("abcde", 1, 5) == "abcde"


def test_part1_password_is_the_first_new_letter():
    assert part1("abcde", 6, 1) == "a"


def test_part1_password_spans_seed_and_new_letters():
    assert part1("abcde", 4, 5) == "deacb"
