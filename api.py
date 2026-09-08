import requests


def fetch_pokemon(name: str | int) -> dict | None:
    url = f"https://pokeapi.co/api/v2/pokemon/{name}"
    response = requests.get(url, timeout=5)
    if response.status_code == 404:
        return None

    response.raise_for_status()
    data = response.json()

    return data
