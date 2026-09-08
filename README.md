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
- Specific messages for missing Pokémon, timeouts, connection failures, HTTP errors, and invalid JSON
- Returns to the menu after handled failures so users can retry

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
git clone https://github.com/jamescharron100-cpu/pokemon-info-cli.git
cd pokemon-info-cli
python3 -m pip install requests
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
Handles communication with PokéAPI and decodes the JSON response into a Python dictionary. Returns `None` for HTTP `404`; other request and JSON-decoding exceptions propagate to the caller.

**logic.py**  
Extracts useful data from the raw API response such as:

- types
- abilities
- stats
- artwork URLs

**main.py**  
Manages the command‑line interface, user input, formatting, and display. Both search and random lookup use `fetch_and_display_pokemon()`, which catches Requests exceptions and displays the appropriate message in one shared place.

---

## Error Handling

Requests use `timeout=5`, which sets five-second connection and read timeouts. This is not a five-second deadline for the entire operation; the read timeout limits waiting for incoming data.

`api.py` checks for `404` before calling `response.raise_for_status()`. Other `4xx` and `5xx` responses raise an `HTTPError` before JSON decoding is attempted. Connection failures, timeouts, and invalid JSON raise their own exception types.

The helper in `main.py` catches specific exceptions before the broader `RequestException` fallback. Handled failures return to the menu without attempting to display unavailable data. The fallback covers Requests-related failures, not arbitrary Python errors. Validation of the decoded Pokémon data structure is outside the current scope.

## Manual Validation

The following checks were performed during September 4–7, 2026:

| Scenario | Method | Observed result |
| --- | --- | --- |
| Valid name lookup | Requested Pikachu from PokéAPI | Pokémon information displayed; Enter returned to the menu |
| Missing Pokémon | Searched for `froggy` | Displayed `Pokémon not found.` and returned to the menu |
| Random lookup | Selected the random option; received Kingdra | Pokémon information displayed |
| Offline connection failure | Disabled Wi-Fi and searched for Pikachu | Displayed `Unable to connect to PokéAPI.` and returned to the menu |
| Recovery after connection failure | Restored Wi-Fi and retried in the same running session | Pikachu information displayed successfully |
| Timeout handler | Temporarily raised `requests.exceptions.Timeout` inside `fetch_pokemon()` | Displayed `Request timed out.` and returned to the menu |
| HTTP-error handling | Temporarily set the received response's status to `500` before `raise_for_status()` | Displayed the HTTP-error message and returned to the menu |
| JSON-error handler | Temporarily raised `requests.exceptions.JSONDecodeError` before decoding | Displayed `PokéAPI returned invalid data.` and returned to the menu |

All temporary test statements were removed after validation. The timeout and JSON tests simulated exceptions to verify the handlers; they did not measure real timeout timing or feed malformed JSON through the decoder. The HTTP test changed the local response object, not the remote server. The broad `RequestException` fallback was not separately tested. These were manual checks, not an automated test suite.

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
