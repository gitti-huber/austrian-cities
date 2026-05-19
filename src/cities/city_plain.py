"This module defines the City class."
import csv
import re

class City:
    "Represents a city with its name, market rights since a certain year, and population."
    def __init__(self, name, since, population):
        "Initialize a City instance."
        self.name = name.strip()
        self.since = since.strip() if since else None
        self.population = self._to_int(population)

    def __str__(self):
        "Returns a string representation of the City instance."
        return f"City  {self.name} has market rights since {self.since} and has a population of {self.population}."

    
    def convert_since_to_int(self):
        """
        Converts the 'since' attribute, which may contain non-digit characters, into an integer year.
        """
        if self.since is None:
            return None
        m = re.search(r'(\d{1,2})\.?\s+(Jhdt|Jh)\.?', self.since)
        if m:
            new_value = str(int(m.group(1)) * 100 - 50)  # Convert century to year (e.g., "15. Jhdt." -> 1450)

        else:
            new_value = self.since
        if new_value.startswith(('ca.', 'ca','um', 'ab', 'seit')):
            # Handle cases like "ca. 1380", "um 1380", "ab 1380", "seit 1380"
            new_value = self.since.split(' ')[-1].strip()
        if '/' in new_value:
            # Handle cases like "1380/1739" by taking the first part
            new_value = new_value.split('/')[0].strip()
        if '-' in new_value:
            # Handle cases like "1380-1739" by taking the first part
            new_value = new_value.split('-')[0].strip()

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
    # Example usage
    city = City("Vienna", "ca. 1380", "1.900.000")
    print(city)
    print(f"Converted 'since' to int: {city.convert_since_to_int()}")
    #c1 = City('Allentsteig', 1380, 1739)
    #c2 = City('Altheim', 1582, 5092)
    cities = []
    with open('staedte_oesterreich.csv', 'r', encoding='utf-8-sig') as f:
        reader = csv.DictReader(f)
        for row in reader:
            cities.append(City(row['Stadt'], row['Markt seit'], row['POPREG 2025']))

    for city in cities:
        if city.convert_since_to_int() is None and city.since:
            print(f"City {city.since}  has an invalid 'since' value: {city.since}")



c = City("Vienna", "ca. 1380", "1.900.000")
#print(f"{c!r}")            