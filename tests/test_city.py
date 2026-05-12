
import pytest

from cities.city import City

def test_init():
    "The object should be initialized with the correct attributes."
    city = City("TestCity", "1380", "10000")
    assert city.name == "TestCity"
    assert city.since == "1380"
    assert city.population == 10000

def test_init_with_whitespace():
    "The name and since attributes should be stripped of leading/trailing whitespace."
    city = City("  TestCity  ", "  1380  ", "10000")
    assert city.name == "TestCity"
    assert city.since == "1380"
    assert city.population == 10000

def test_init_with_delimited_population():
    "The population attribute should be correctly converted from a delimited string to an integer."
    # with dots
    city = City("TestCity", "1380", "1.000.000")
    assert city.name == "TestCity"
    assert city.since == "1380"
    assert city.population == 1000000

    # with spaces

    city = City("TestCity", "1380", "1 000 000")
    assert city.name == "TestCity"
    assert city.since == "1380"
    assert city.population == 1000000

def test_init_with_empty_population():
    "If the population is an empty string, it should be set to None."
    city = City("TestCity", "1380", "")
    assert city.name == "TestCity"
    assert city.since == "1380"
    assert city.population is None

@pytest.mark.parametrize("since, expected", [
    ("", None),
    (" ", None),
    (None, None),
    ("none", None),
    ("1380", 1380),
    ("ca. 1380", 1380),
    ("um 1380", 1380),
    ("ab 1380", 1380),
    ("seit 1380", 1380),
    ("1380/1739", 1380),
    ("1380-1739", 1380),
    ("15. Jhdt.", 1450),
    ("15. Jhdt", 1450),
    ("15. Jh.", 1450),
    ("15 Jh", 1450),
])
def test_convert_since_to_int(since, expected):
    "The convert_since_to_int method should correctly convert the 'since' attribute to an integer."
    city = City("TestCity", since, "10000")
    assert city.convert_since_to_int() == expected