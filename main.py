import random
import time

import requests

from api import fetch_pokemon
from logic import extract_basic_info, extract_stats


def display_pokemon(data):
    """Print formatted Pokémon data to the CLI."""

    if data is None:
        print("Pokémon not found.")
        return

    info = extract_basic_info(data)
    height = format_height(info['height'])
    weight = format_weight(info['weight'])
    types_text = " / ".join(t.title() for t in info["types"])
    abilities_text = ", ".join(a.title() for a in info["abilities"])
    stats = extract_stats(data)

    print(f"\nName: {info['name'].capitalize()}")
    print(f"National Pokédex No. {data['id']}")
    print(height)
    print(weight)
    print(f"Type: {types_text}")
    print(f"Abilities: {abilities_text}")

    print("\nBase Stats")
    print("----------")
    for stat_name, value in stats.items():
        stat_name = format_stat_name(stat_name)
        print(f"{stat_name}: {value}")

    print("\nArtwork")
    print("-------")
    print(f"Default: {info['artwork']}")
    print(f"Shiny: {info['shiny']}")

    input("\nPress Enter to return to the menu...")


def format_height(height_dm):
    height = height_dm / 10
    total_feet = height * 3.28084
    feet = int(total_feet)
    inches = round((total_feet - feet) * 12)
    if inches == 12:
        feet += 1
        inches = 0

    return f"Height: {height:.1f} m ({feet}'{inches:02d}\")"


def format_weight(weight_hg):
    weight = weight_hg / 10
    return f"Weight: {weight:.1f} kg ({(weight * 2.20462):.1f} lbs)"


def format_stat_name(stat_name):
    if stat_name == "hp":
        return stat_name.upper()
    elif stat_name == "special-attack":
        return "Sp. Atk"
    elif stat_name == "special-defense":
        return "Sp. Def"
    else:
        return stat_name.capitalize()


def normalize_pokemon(name):
    """Normalize Pokémon names for API-friendly lookups."""

    normalized = name.lower()
    normalized = normalized.replace(" ", "-")
    normalized = normalized.replace("'", "")
    return normalized


def search_animation():
    """Show a short loading animation in the CLI."""

    for i in range(4):
        print("Searching the Pokédex" + ("." * i), end="\r")
        time.sleep(0.4)
    print()


def fetch_and_display_pokemon(identifier):
    try:
        data = fetch_pokemon(identifier)
    except requests.exceptions.Timeout:
        print("Request timed out.")
        return
    except requests.exceptions.JSONDecodeError:
        print("PokéAPI returned invalid data.")
        return
    except requests.exceptions.HTTPError:
        print("PokéAPI server/request error occurred.")
        return
    except requests.exceptions.ConnectionError:
        print("Unable to connect to PokéAPI.")
        return
    except requests.exceptions.RequestException:
        print("An unexpected error occurred.")
        return

    display_pokemon(data)


def main():
    """Run the interactive Pokémon info CLI menu."""

    while True:
        print("\nPokémon Info CLI")
        print("----------------")
        print("1. Search Pokémon")
        print("2. Random Pokémon")
        print("3. Exit")

        choice = input("Choice: ").strip()
        if choice == '1':
            name = input("Enter Pokémon name: ").strip()
            normalized_name = normalize_pokemon(name)
            search_animation()
            fetch_and_display_pokemon(normalized_name)

        elif choice == '2':
            pokemon_id = random.randint(1, 1025)
            search_animation()
            fetch_and_display_pokemon(pokemon_id)

        elif choice == '3':
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Enter 1, 2, or 3.")


if __name__ == "__main__":
    main()
