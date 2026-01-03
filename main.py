import requests
import json

# POKEMON API
user_input = input("Enter POKEMON name: ")
get_url = f"https://pokeapi.co/api/v2/pokemon/{user_input}"
response = requests.get(get_url)

data = response.json()
name = data["name"]
height = data["height"]
weight = data["weight"]
types = [t["type"]["name"] for t in data["types"]]

print(f"Name: {name}")
print(f"Height: {height}")
print(f"Weight: {weight}")
print(f"Types: {types}")


