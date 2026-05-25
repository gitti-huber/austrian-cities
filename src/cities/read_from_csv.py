"""
Generate a dictionary of State objects containing City objects from a CSV file.

The keys of the dictionary are the names of the states (Bundesländer).
"""

import csv

from cities.city import City
from cities.state import State


def read_states_from_csv(file_path: str) -> dict[str, State]:
    """
    Reads states and their cities from a CSV file and returns a dictionary of State objects.

    Args:
        file_path (str): Path to the CSV file.

    Returns:
        dict[str, State]: A dictionary mapping state names to State objects.
    """
    states = {}

    with open(file_path, mode="r", encoding="utf-8-sig") as csvfile:
        reader = csv.DictReader(csvfile)

        for row in reader:
            bundesland = row.get("Bundesland", "").strip()
            if not bundesland:
                continue

            since_value = row.get("Markt seit", "").strip() or row.get("Stadt seit", "").strip()

            city = City(
                name=row.get("Stadt", "").strip(),
                since=since_value,
                population_2001=row.get("VZ 2001", "").strip(),
                population_2025=row.get("POPREG 2025", "").strip(),
            )

            if bundesland not in states:
                states[bundesland] = State(name=bundesland)

            states[bundesland].add_city(city)

    return states


if __name__ == "__main__":
    states = read_states_from_csv("staedte_oesterreich.csv")
    for state in states.values():
        print(state)