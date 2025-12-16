from fastapi import APIRouter, HTTPException
from app.services import get_pokemon_data
from app.models import Pokemon

router = APIRouter(prefix="/pokemon", tags=["Pokemon"])

@router.get("/{name}", response_model=Pokemon)
async def fetch_pokemon(name: str):
    """
    Endpoint para obtener datos de un Pokémon por su nombre.
    """
    try:
        return await get_pokemon_data(name)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail="Error de servidor interno")