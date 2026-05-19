"""
This module defines the State class using Python's dataclass.
"""

from dataclasses import dataclass, field

from .city import City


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
        self.cities.append(city)
