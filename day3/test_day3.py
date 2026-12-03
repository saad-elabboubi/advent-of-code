import unittest

from day3 import solve

# (name, map, expected number of squares); examples from the puzzle text.
CASES = [
    ("one: big corners", "#...#\n.....\n.....\n.....\n#...#", 1),
    ("one: offset corners", ".#..#\n.....\n.....\n.#..#\n.....", 1),
    ("one: 2x2 block", ".....\n.....\n.##..\n.##..\n.....", 1),
    ("one: dense, no extra", "#.###\n.##.#\n##.##\n.#.#.\n.##.#", 1),
    ("two: corners + inner block", "#..#\n.##.\n.##.\n#..#", 2),
    ("two: 5x5 mixed", "#...#\n.....\n..#.#\n.....\n#.#.#", 2),
    (
        "two: 7x7 disjoint",
        "#...#..\n.......\n..#...#\n.......\n#...#..\n.......\n..#...#",
        2,
    ),
    ("two: blocks", ".##..\n.##.#\n.....\n#.##.\n..##.", 2),
    ("five: four small + one large", "#.#.#\n.....\n#.#.#\n.....\n#.#.#", 5),
    ("thirty: full 5x5", "#####\n#####\n#####\n#####\n#####", 30),
    # Edge cases (counts checked with a brute-force reference).
    ("none: empty ground", "...\n...\n...", 0),
    ("none: single tree", "#", 0),
    ("none: three corners only", "#.#\n...\n#..", 0),
    ("none: rectangle, not a square", "#..#\n....\n#..#", 0),
    ("one: smallest square", "##\n##", 1),
    ("two: non-square grid", "###\n###", 2),
]


class TestDay3(unittest.TestCase):
    def test_examples(self):
        for name, grid, expected in CASES:
            with self.subTest(name):
                self.assertEqual(solve(grid.splitlines()), expected)


if __name__ == "__main__":
    unittest.main()
