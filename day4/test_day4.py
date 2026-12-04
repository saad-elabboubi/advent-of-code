import pytest

from day4.solution import repair


@pytest.mark.parametrize(
    "barcode , expected",
    [
        ("rgbrgbrgbr", 3),
        ("?rv", 2),
        ("o??v???y", 5),
        ("??bg?v??", 4),
        ("??b?????", 1),
        ("????", 1),
    ],
)
def test_solve(barcode, expected):
    assert repair(barcode) == expected
