import csv


class City:
    def __init__(self, name, since, population):
        self.name = name
        self.since = since
        self.population = self._to_int(population)

    def __str__(self):
        return f"City  {self.name} has market rights since {self.since} and has a population of {self.population}."

    def convert_since_to_int(self):
        """
        Konvertiert einen Zellenwert aus 'Markt seit' / 'Stadt seit' in ein int-Jahr.

        Regeln:
        - Nicht-Ziffern werden entfernt.
        - Falls mehr als 4 Ziffern: von hinten kürzen, bis len <= 4.
        - Leere oder ungültige Werte -> None.
        """
        if self.since is None:
            return None

        s = str(self.since).strip()
        if s.lower() == "none" or s == "":
            return None

        # nur Ziffern behalten
        digits = ""
        for ch in s:
            if ch.isdigit():
                digits += ch

        # falls mehr als 4 Ziffern: von hinten kürzen
        while len(digits) > 4:
            digits = digits[:-1]

        return int(digits)

    def _to_int(self, value: str) -> int | None:
        """Converts a string to an integer, handling common formatting."""
        try:
            return int(value.replace(".", "").replace(" ", ""))
        except ValueError:
            print(f"Warning: Could not convert '{value}' to int.")
            return None


#c1 = City('Allentsteig', 1380, 1739)
#c2 = City('Altheim', 1582, 5092)
cities = []
with open('staedte_oesterreich.csv', 'r', encoding='utf-8-sig') as f:
    reader = csv.DictReader(f)
    for row in reader:
        cities.append(City(row['Stadt'], row['Markt seit'], row['POPREG 2025']))

for city in cities:
    print(city.since, city.convert_since_to_int(), city.population)