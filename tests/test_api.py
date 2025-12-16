import pytest
from httpx import AsyncClient, ASGITransport
from app.main import app

@pytest.mark.asyncio
async def test_fetch_existing_pokemon_success():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        response = await ac.get("/pokemon/pikachu")
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "pikachu"
    assert "height" in data
    assert "weight" in data
    assert "base_experience" in data

@pytest.mark.asyncio
async def test_fetch_nonexistent_pokemon_not_found():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        response = await ac.get("/pokemon/unknownpokemon")
    assert response.status_code == 404
    data = response.json()
    assert data["detail"] == "Pokémon 'unknownpokemon' no encontrado."