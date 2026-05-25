"This module defines the City class."
import csv
import re


class City:
    "Represents a city with its name, market rights since a certain year, and population."

    def __init__(self, name, since, population_2001, population_2025):
        "Initialize a City instance."
        self.name = name.strip()
        self.since = since.strip() if since else None
        self.population_2001 = self._to_int(population_2001)
        self.population_2025 = self._to_int(population_2025)

    def __str__(self):
        "Returns a string representation of the City instance."
        return (
            f"City {self.name} has market rights since {self.since}, "
            f"had a population of {self.population_2001} in 2001 "
            f"and {self.population_2025} in 2025."
        )

    def is_growing(self):
        "Returns True if the population grew from 2001 to 2025, otherwise False."
        return self.population_2025 > self.population_2001

    def convert_since_to_int(self):
        """
        Converts the 'since' attribute, which may contain non-digit characters, into an integer year.
        """
        if self.since is None:
            return None
        m = re.search(r'(\d{1,2})\.?\s+(Jhdt|Jh)\.?', self.since)
        if m:
            new_value = str(int(m.group(1)) * 100 - 50)
        else:
            new_value = self.since

        if new_value.startswith(("ca.", "ca", "um", "ab", "seit")):
            new_value = self.since.split(" ")[-1].strip()
        if "/" in new_value:
            new_value = new_value.split("/")[0].strip()
        if "-" in new_value:
            new_value = new_value.split("-")[0].strip()

        try:
            return int(new_value)
        except ValueError:
            print(f"Warning: Could not convert '{self.since}' to int.")
            return None

    def _to_int(self, value: str) -> int | None:
        """Converts a string to an integer, handling common formatting."""
        try:
            return int(value.replace(".", "").replace(" ", ""))
        except ValueError:
            print(f"Warning: Could not convert '{value}' to int.")
            return None


if __name__ == "__main__":
    city = City("Vienna", "ca. 1380", "1548948", "1900000")
    print(city)
    print(f"Converted 'since' to int: {city.convert_since_to_int()}")

    cities = []
    with open("staedte_oesterreich.csv", "r", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        for row in reader:
            since_value = row["Markt seit"] if row["Markt seit"] else row["Stadt seit"]
            cities.append(
                City(
                    row["Stadt"],
                    since_value,
                    row["VZ 2001"],
                    row["POPREG 2025"],
                )
            )

    for city in cities:
        if city.convert_since_to_int() is None and city.since:
            print(f"City {city.name} has an invalid 'since' value: {city.since}")