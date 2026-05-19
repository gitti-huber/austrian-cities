"""
This module defines the State class using Python's dataclass.
"""

from dataclasses import dataclass, field

from cities.city import City


@dataclass
class State:
    """
    Represents a state (Bundesland) with its name and a list of cities.
    """

    name: str
    cities: list[City] = field(default_factory=list)

    def add_city(self, city: City) -> None:
        """
        Adds a City object to the state's list of cities.
        """
        self.cities.append(city) # Add the city to the state's list of cities
        city.set_state(self)  # Associate the city with this state

# Simple demo of the State and City classes
if __name__ == "__main__":
    state = State(name="Example State")
    city = City(name="Example City", since="15. Jhdt.", population_2001="1.000", population_2025="1.500")
    state.add_city(city)
    print(state)
    print(city)