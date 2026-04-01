import os
import json
import httpx
from typing import Optional
from ..schemas import RecipeCard, RecipeDetail, Ingredient, RecipeStep

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY", "")
OPENROUTER_API_URL = "https://openrouter.ai/api/v1/chat/completions"
MODEL = os.getenv("OPENROUTER_MODEL", "meta-llama/llama-3-8b-instruct:free") # Using a free model by default

# In-memory storage for generated recipes
GENERATED_RECIPES: dict[int, dict] = {}
_recipe_id_counter = 1


def _normalize(text: str) -> str:
    return text.lower().strip()


async def search_by_ingredients(pantry_ingredients: list[str]) -> list[RecipeCard]:
    if not OPENROUTER_API_KEY:
        return [] # Or raise an error indicating API key is missing
        
    global _recipe_id_counter
    
    ingredients_str = ", ".join(pantry_ingredients)
    
    prompt = (
        f"You are a helpful culinary AI. I have the following ingredients in my pantry: {ingredients_str}. "
        "Suggest 3 recipes I can make. Respond ONLY with valid JSON, an array of objects. "
        "Each object must have these exactly named keys: "
        "'title' (string), "
        "'ready_in_minutes' (number), "
        "'servings' (number), "
        "'summary' (short description in Russian), "
        "'ingredients' (array of objects with 'name' and 'amount'), "
        "'steps' (array of strings, each string is a step description in Russian). "
        "Titles and all text must be in Russian. Do not add markdown like ```json."
    )
    
    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "HTTP-Referer": "http://localhost:3000",
        "X-Title": "Choice App Meal",
    }
    
    payload = {
        "model": MODEL,
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0.7
    }
    
    try:
        async with httpx.AsyncClient(timeout=30.0) as client:
            response = await client.post(OPENROUTER_API_URL, headers=headers, json=payload)
            response.raise_for_status()
            data = response.json()
            
            content = data["choices"][0]["message"]["content"].strip()
            # Strip potential markdown formatting just in case
            if content.startswith("```json"):
                content = content[7:]
            if content.endswith("```"):
                content = content[:-3]
            content = content.strip()
            
            recipes_data = json.loads(content)
            
            pantry_set = {_normalize(i) for i in pantry_ingredients}
            results = []
            
            for r_data in recipes_data:
                recipe_id = _recipe_id_counter
                _recipe_id_counter += 1
                
                # Pre-calculate used/missed for the card
                recipe_ingredients = {_normalize(ing["name"]) for ing in r_data.get("ingredients", [])}
                used = recipe_ingredients & pantry_set
                missed = recipe_ingredients - pantry_set
                
                # Image generation or mocking (since LLM cannot generate images easily without DALL-E)
                image_url = "https://images.unsplash.com/photo-1495521821757-a1efb6729352?w=600" # Placeholder
                
                # Store full data for details endpoint
                GENERATED_RECIPES[recipe_id] = {
                    "data": r_data,
                    "image": image_url
                }
                
                results.append(
                    RecipeCard(
                        id=recipe_id,
                        title=r_data.get("title", "Unknown Recipe"),
                        image=image_url,
                        ready_in_minutes=r_data.get("ready_in_minutes", 30),
                        used_ingredient_count=len(used),
                        missed_ingredient_count=len(missed),
                    )
                )
            
            # Sort by best matched
            results.sort(key=lambda r: r.used_ingredient_count, reverse=True)
            return results
            
    except Exception as e:
        print(f"Error generating recipes via OpenRouter: {e}")
        return []


async def get_recipe_detail(recipe_id: int, pantry_ingredients: list[str] | None = None) -> Optional[RecipeDetail]:
    if recipe_id not in GENERATED_RECIPES:
        return None
        
    recipe = GENERATED_RECIPES[recipe_id]
    r_data = recipe["data"]
    pantry_set = {_normalize(i) for i in (pantry_ingredients or [])}
    
    ingredients = [
        Ingredient(
            name=ing.get("name", ""),
            amount=ing.get("amount", ""),
            in_pantry=_normalize(ing.get("name", "")) in pantry_set,
        )
        for ing in r_data.get("ingredients", [])
    ]
    
    steps = [
        RecipeStep(number=idx + 1, description=desc)
        for idx, desc in enumerate(r_data.get("steps", []))
    ]
    
    return RecipeDetail(
        id=recipe_id,
        title=r_data.get("title", "Unknown Recipe"),
        image=recipe["image"],
        ready_in_minutes=r_data.get("ready_in_minutes", 30),
        servings=r_data.get("servings", 2),
        summary=r_data.get("summary", ""),
        ingredients=ingredients,
        steps=steps,
    )
