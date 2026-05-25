import pytest

from cities.city import City


def test_init():
    "The object should be initialized with the correct attributes."
    city = City("TestCity", "1380", "8000", "10000")
    assert city.name == "TestCity"
    assert city.since == "1380"
    assert city.population_2001 == 8000
    assert city.population_2025 == 10000


def test_init_with_whitespace():
    "The name and since attributes should be stripped of leading/trailing whitespace."
    city = City("  TestCity  ", "  1380  ", "8000", "10000")
    assert city.name == "TestCity"
    assert city.since == "1380"
    assert city.population_2001 == 8000
    assert city.population_2025 == 10000


def test_init_with_delimited_population():
    "Population values should be correctly converted from delimited strings to integers."
    city = City("TestCity", "1380", "1.000.000", "2.000.000")
    assert city.population_2001 == 1000000
    assert city.population_2025 == 2000000

    city = City("TestCity", "1380", "1 000 000", "2 000 000")
    assert city.population_2001 == 1000000
    assert city.population_2025 == 2000000


def test_init_with_empty_population():
    "If a population value is an empty string, it should be set to None."
    city = City("TestCity", "1380", "", "")
    assert city.population_2001 is None
    assert city.population_2025 is None


@pytest.mark.parametrize(
    "since, expected",
    [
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
    ],
)
def test_convert_since_to_int(since, expected):
    "The convert_since_to_int method should correctly convert the 'since' attribute to an integer."
    city = City("TestCity", since, "8000", "10000")
    assert city.convert_since_to_int() == expected


def test_is_growing_true():
    city = City("Graz", "1281", "226244", "300000")
    assert city.is_growing() is True


def test_is_growing_false_when_equal():
    city = City("Teststadt", "1900", "100000", "100000")
    assert city.is_growing() is False


def test_is_growing_false_when_shrinking():
    city = City("Kleinstadt", "1900", "120000", "100000")
    assert city.is_growing() is False

def test_as_dict_without_state():
    city = City("Graz", "1281", "226244", "300000")

    assert city.as_dict() == {
        "name": "Graz",
        "since": "1281",
        "population_2001": 226244,
        "population_2025": 300000,
        "state": None,
    }


def test_as_dict_with_state():
    from cities.state import State

    state = State("Steiermark")
    city = City("Graz", "1281", "226244", "300000")
    state.add_city(city)

    assert city.as_dict() == {
        "name": "Graz",
        "since": "1281",
        "population_2001": 226244,
        "population_2025": 300000,
        "state": "Steiermark",
    }