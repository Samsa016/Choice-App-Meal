from datetime import datetime

from pydantic import BaseModel


class PantryItemCreate(BaseModel):
    name: str
    quantity: str | None = None


class PantryItemResponse(BaseModel):
    id: int
    name: str
    quantity: str | None
    created_at: datetime

    model_config = {"from_attributes": True}


class RecipeCard(BaseModel):
    id: int
    title: str
    image: str
    ready_in_minutes: int
    used_ingredient_count: int
    missed_ingredient_count: int


class Ingredient(BaseModel):
    name: str
    amount: str
    in_pantry: bool = False


class RecipeStep(BaseModel):
    number: int
    description: str


class RecipeDetail(BaseModel):
    id: int
    title: str
    image: str
    ready_in_minutes: int
    servings: int
    summary: str
    ingredients: list[Ingredient]
    steps: list[RecipeStep]
