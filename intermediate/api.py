# Api

import requests

base_url = "https://pokeapi.co/api/v2/"

def get_pokemon_info(name):
    url = f"{base_url}/pokemon/{pokemon_name}"
    response = requests.get(url)
    print(response) # 200 Http (OK)

    if response.status_code == 200:
        pokemon_data = response.json() # convert to a python dictionary
        return pokemon_data
    else:
        print(f"Failed to retrieve data {response.status_code}")

pokemon_name = "pikachu"

pokemon_info = get_pokemon_info(pokemon_name)

if pokemon_info:
    print(f"Pokemon: {pokemon_info["name"]}")