from fastapi import FastAPI
from app.api import router as pokemon_router

app = FastAPI(
    title="PokemonPy API",
    description="Una API para obtener datos de Pokémon utilizando la PokeAPI.",
    version="1.0.0"
)

app.include_router(pokemon_router)