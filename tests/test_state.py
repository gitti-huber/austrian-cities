from cities.city import City
from cities.state import State


def test_init():
    state = State("Steiermark")
    assert state.name == "Steiermark"
    assert state.cities == []


def test_add_city():
    state = State("Steiermark")
    city = City("Graz", "1281", "226244", "300000")

    state.add_city(city)

    assert len(state.cities) == 1
    assert state.cities[0] == city


def test_add_city_sets_state():
    state = State("Steiermark")
    city = City("Graz", "1281", "226244", "300000")

    state.add_city(city)

    assert city.state == state