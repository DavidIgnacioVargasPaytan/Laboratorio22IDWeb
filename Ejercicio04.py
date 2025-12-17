import requests

params = {"limit": 10} 
r = requests.get("https://pokeapi.co/api/v2/pokemon", params=params)
pokemons = r.json().get("results", [])

print("Primeros 10 Pokémon:")
for poke in pokemons:
    print(f"- {poke['name']}")