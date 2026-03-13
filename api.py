import requests

def fetch_pokemon(name: str | int) -> dict | None:
    url = f"https://pokeapi.co/api/v2/pokemon/{name}"
    
    response = requests.get(url)
    if response.status_code != 200:
        return None
    
    data = response.json()

    return data 
