import pytest

from cities.parse import parse_year

def test_parse_year():
    assert parse_year("1633 (?)") == 1633
    assert parse_year("ca. 1260") == 1260
    assert parse_year("1265/67") == 1265
    assert parse_year("1185/1232") == 1185
    assert parse_year("16484") == 1648
    assert parse_year("") is None
    assert parse_year(None) is None

@pytest.mark.parametrize("value, expected", [
    ("1633 (?)", 1633),
    ("ca. 1260", 1260),
    ("", None),
    ("  ", None) 
])
def test_parse_year2(value, expected):
    assert parse_year(value) == expected
