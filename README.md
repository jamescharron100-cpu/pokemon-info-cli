# Pokémon Info CLI

A Python command‑line Pokédex that fetches real Pokémon data from the public **PokéAPI** and displays it in a clean, readable terminal interface.

This project was built as part of a structured learning roadmap focused on improving Python fundamentals, API usage, modular design, and CLI development.

---

## Features

- Search any Pokémon by name
- Fetch a random Pokémon
- Displays **National Pokédex number**
- Height shown in **meters and feet/inches**
- Weight shown in **kilograms and pounds**
- Lists **types and abilities**
- Clearly marks **hidden abilities**
- Displays the full **base stat block**
- Shows links to **official artwork and shiny artwork**
- Smart name normalization (handles tricky names like `mr mime`, `farfetch'd`, etc.)

---

## Example Output

```
Pokémon Info CLI
----------------
1. Search Pokémon
2. Random Pokémon
3. Exit
Choice: 1

Enter Pokémon name: greninja
Searching the Pokédex...

Name: Greninja
National Pokédex No. 658
Height: 1.5 m (4'11")
Weight: 40.0 kg (88.2 lbs)
Type: Water / Dark
Abilities: Torrent, Protean (Hidden)

Base Stats
----------
HP: 72
Attack: 95
Defense: 67
Sp. Atk: 103
Sp. Def: 71
Speed: 122

Artwork
-------
Default: https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/other/official-artwork/658.png
Shiny: https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/other/official-artwork/shiny/658.png
```

---

## Installation

Clone the repository and install the required dependency.

```bash
git clone https://github.com/jamescharron100-cpu/pokemon-cli.git
cd pokemon-cli
pip install requests
```

---

## Running the Program

Run the CLI with:

```bash
python3 main.py
```

You will be presented with a menu where you can:

- search for a Pokémon by name
- fetch a random Pokémon
- exit the program

---

## Project Structure

```
pokemon_cli/
│
├── main.py        # CLI interface and display logic
├── logic.py       # Data extraction and transformation
├── api.py         # Handles PokéAPI requests
└── README.md
```

### Module Responsibilities

**api.py**  
Handles communication with the PokéAPI and returns raw Pokémon JSON data.

**logic.py**  
Extracts useful data from the raw API response such as:
- types
- abilities
- stats
- artwork URLs

**main.py**  
Manages the command‑line interface, user input, formatting, and display.

---

## API Used

This project uses the free public API:

**PokéAPI**  
https://pokeapi.co

No API key is required.

---

## Future Improvements

Potential ideas for future iterations:

- Display Pokémon cries
- Show evolution chains
- Add move information
- Cache results locally
- Convert the CLI into a small web application

---

## Author

James Charron

Built as part of a daily software engineering practice routine focused on becoming job-ready as a developer.
