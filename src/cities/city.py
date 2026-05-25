"""
This module defines the City class using Python's dataclass.
"""

from dataclasses import dataclass
import re
from typing import Any


@dataclass
class City:
    """
    Represents a city with its name, market rights since a certain year, and population.
    """

    name: str
    since: str
    population_2001: int | str
    population_2025: int | str
    state: Any = None  # This will be set when the city is added to a state

    def __post_init__(self):
        """
        Post-initialization processing to clean up and convert attributes.
        """
        self.name = self.name.strip()
        self.since = self.since.strip() if self.since else None
        if isinstance(self.population_2001, str):
            self.population_2001 = self._to_int(self.population_2001)
        if isinstance(self.population_2025, str):
            self.population_2025 = self._to_int(self.population_2025)

    def set_state(self, state: Any) -> None:
        """
        Associates the city with a state.
        """
        self.state = state

    # def __str__(self):
    #     """
    #     Returns a string representation of the City instance.
    #     """
    #     return f"City {self.name} has market rights since {self.since} and has a population of {self.population_2025}."

    def convert_since_to_int(self):
        """
        Converts the 'since' attribute, which may contain non-digit characters, into an integer year.
        """
        if self.since is None:
            return None
        m = re.search(r"(\d{1,2})\.?\s+(Jhdt|Jh)\.?", self.since)
        if m:
            new_value = str(
                int(m.group(1)) * 100 - 50
            )  # Convert century to year (e.g., "15. Jhdt." -> 1450)
        else:
            new_value = self.since
        if new_value.startswith(("ca.", "ca", "um", "ab", "seit")):
            # Handle cases like "ca. 1380", "um 1380", "ab 1380", "seit 1380"
            new_value = self.since.split(" ")[-1].strip()
        if "/" in new_value:
            # Handle cases like "1380/1739" by taking the first part
            new_value = new_value.split("/")[0].strip()
        if "-" in new_value:
            # Handle cases like "1380-1739" by taking the first part
            new_value = new_value.split("-")[0].strip()

        try:
            return int(new_value)
        except ValueError:
            print(f"Warning: Could not convert '{self.since}' to int.")
            return None

    def is_growing(self) -> bool:
        """Determines if the city's population was growing since 2001."""
        return self.population_2025 > self.population_2001

    def as_dict(self) -> dict:
        """Returns a dictionary representation of the city."""
        return {
            "name": self.name,
            "since": self.since,
            "population_2001": self.population_2001,
            "population_2025": self.population_2025,
            "state": self.state.name if self.state else None,
        }

    def _to_int(self, value: str) -> int | None:
        """
        Converts a string to an integer, handling common formatting.
        """
        try:
            return int(value.replace(".", "").replace(" ", ""))
        except ValueError:
            return None


if __name__ == "__main__":
    city = City(name="Example City", since="15. Jhdt.", population_2001="1.000", population_2025="1.500")
    print(city)
    print(f"Is the city growing? {'Yes' if city.is_growing() else 'No'}")