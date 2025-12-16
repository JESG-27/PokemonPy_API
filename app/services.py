import httpx
from app.models import Pokemon

BASE_URL = "https://pokeapi.co/api/v2/pokemon/"

async def get_pokemon_data(name: str) -> Pokemon:
    """
    Consulta la PokeAPI para obtener datos de un Pokémon por su nombre.
    
    :param name: Descripción
    :type name: str
    :return: Descripción
    :rtype: Pokemon
    """
    async with httpx.AsyncClient() as client:
        response = await client.get(f"{BASE_URL}{name.lower()}")

        if response.status_code == 404:
            raise ValueError(f"Pokémon '{name}' no encontrado.")
        
        response.raise_for_status()
        data = response.json()

        return Pokemon(
            name=data["name"],
            height=data["height"],
            weight=data["weight"],
            base_experience=data["base_experience"]
        )