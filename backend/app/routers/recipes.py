from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from ..database import get_db
from ..models import PantryItem
from ..schemas import RecipeCard, RecipeDetail
from ..services.recipe_service import search_by_ingredients, get_recipe_detail

router = APIRouter(prefix="/api/recipes", tags=["recipes"])


@router.get("/search", response_model=list[RecipeCard])
async def search_recipes(db: Session = Depends(get_db)):
    items = db.query(PantryItem).all()
    ingredients = [item.name for item in items]
    if not ingredients:
        return []
    return await search_by_ingredients(ingredients)


@router.get("/{recipe_id}", response_model=RecipeDetail)
async def recipe_detail(recipe_id: int, db: Session = Depends(get_db)):
    items = db.query(PantryItem).all()
    pantry_ingredients = [item.name for item in items]
    recipe = await get_recipe_detail(recipe_id, pantry_ingredients)
    if not recipe:
        raise HTTPException(status_code=404, detail="Recipe not found")
    return recipe
