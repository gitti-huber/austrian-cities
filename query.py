from cities.read_from_csv import read_states_from_csv


def state_phrase(state_name):
    phrases = {
        "Burgenland": "im Burgenland",
        "Kärnten": "in Kärnten",
        "Niederösterreich": "in Niederösterreich",
        "Oberösterreich": "in Oberösterreich",
        "Salzburg": "in Salzburg",
        "Steiermark": "in der Steiermark",
        "Tirol": "in Tirol",
        "Vorarlberg": "in Vorarlberg",
        "Wien": "in Wien",
    }
    return phrases.get(state_name, f"in {state_name}")


def list_states(states):
    print("Bundesländer:")
    for state_name in sorted(states):
        print("-", state_name)


def list_cities_in_state(states, state_name):
    print(f"\nStädte {state_phrase(state_name)}:")
    for city in states[state_name].cities:
        print("-", city.name)


def list_cities_in_all_states(states):
    for state_name in sorted(states):
        list_cities_in_state(states, state_name)


def count_cities_per_state(states):
    print("\nAnzahl der Städte pro Bundesland:")
    for state_name, state in sorted(states.items()):
        print(f"{state_name}: {len(state.cities)}")


def list_growing_cities_in_state(states, state_name):
    print(f"\nWachsende Städte {state_phrase(state_name)}:")
    found = False
    for city in states[state_name].cities:
        if city.is_growing():
            print(f"- {city.name} ({city.population_2001} -> {city.population_2025})")
            found = True
    if not found:
        print("- Keine")


def list_growing_cities_in_all_states(states):
    for state_name in sorted(states):
        list_growing_cities_in_state(states, state_name)


def biggest_city_per_state(states):
    print("\nGrößte Stadt pro Bundesland (nach population_2025):")
    for state_name, state in sorted(states.items()):
        biggest = max(state.cities, key=lambda city: city.population_2025)
        print(f"{state_name}: {biggest.name} ({biggest.population_2025})")


def main():
    states = read_states_from_csv("staedte_oesterreich.csv")

    list_states(states)
    list_cities_in_all_states(states)
    count_cities_per_state(states)
    list_growing_cities_in_all_states(states)
    biggest_city_per_state(states)


if __name__ == "__main__":
    main()