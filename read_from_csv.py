"""Generate a dict of all state objects containing all City objects from the CSV file. "

The key of the dict should be the name of the state (Bundesland).
"""
import csv

from cities.city import City
from cities.state import State


def read_states_from_csv(file_path: str) -> list["State"]:
    """
    Reads states and their cities from a CSV file and returns a dictionary of State objects.

    Args:
        file_path (str): Path to the CSV file.

    Returns:
        Dict[str, State]: A dictionary mapping state names to State objects.
    """

    states_ = {}

    with open(file_path, mode="r", encoding="utf-8-sig") as csvfile:
        reader = csv.DictReader(csvfile)

        for row in reader:
            bundesland = row.get("Bundesland")
            if not bundesland:  # just in case
                continue

            city = City(
                name=row.get("Stadt", "").strip(),
                since=row.get("Markt seit", "").strip(),
                population_2001=row.get("VZ 2001", "").strip(),
                population_2025=row.get("POPREG 2025", "").strip(),
            )

            if bundesland not in states_:
                states_[bundesland] = State(name=bundesland)
            states_[bundesland].add_city(city)

    return states_


if __name__ == "__main__":
    states = read_states_from_csv("staedte_oesterreich.csv")
    for state in states.values():
        print(state)
