from cities.state import State
from cities.read_from_csv import read_states_from_csv


def test_read_states_from_csv_returns_dict():
    states = read_states_from_csv("staedte_oesterreich.csv")
    assert isinstance(states, dict)


def test_read_states_from_csv_contains_known_state():
    states = read_states_from_csv("staedte_oesterreich.csv")
    assert "Steiermark" in states
    assert isinstance(states["Steiermark"], State)


def test_read_states_from_csv_state_contains_cities():
    states = read_states_from_csv("staedte_oesterreich.csv")
    assert len(states["Steiermark"].cities) > 0


def test_read_states_from_csv_contains_graz_in_styria():
    states = read_states_from_csv("staedte_oesterreich.csv")
    city_names = [city.name for city in states["Steiermark"].cities]
    assert "Graz" in city_names