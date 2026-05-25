import pytest

from cities.utils import year_to_int


@pytest.mark.parametrize(
    "value, expected",
    [
        ("1633", 1633),
        ("1633 (?)", 1633),
        ("ca. 1380", 1380),
        ("um 1450", 1450),
        ("ab 1510", 1510),
        ("seit 1600", 1600),
        ("1380/1739", 1380),
        ("1380-1739", 1380),
        ("", None),
        ("   ", None),
        (None, None),
        ("abc", None),
    ],
)
def test_year_to_int(value, expected):
    assert year_to_int(value) == expected