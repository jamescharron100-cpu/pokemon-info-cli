def extract_basic_info(data):
    types = []
    for entry in data["types"]:
        types.append(entry["type"]["name"])

    abilities = []
    for entry in data["abilities"]:
        ability_name = entry["ability"]["name"]
        if entry["is_hidden"]:
            ability_name = f"{ability_name} (hidden)"
        abilities.append(ability_name)
    
    artwork = data["sprites"]["other"]["official-artwork"]["front_default"]
    shiny_artwork = data["sprites"]["other"]["official-artwork"]["front_shiny"]

    return {
        "name": data["name"],
        "height": data["height"],
        "weight": data["weight"],
        "types": types,
        "abilities": abilities,
        "artwork": artwork,
        "shiny": shiny_artwork
    }


def extract_stats(data):
    stats = {}
    for stat in data["stats"]:
        stat_name = stat["stat"]["name"]
        value = stat["base_stat"]
        stats[stat_name] = value
    return stats