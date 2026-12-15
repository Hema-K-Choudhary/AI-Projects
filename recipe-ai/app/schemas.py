from pydantic import BaseModel, Field
from typing import List


class RecipeRequest(BaseModel):
    ingredients: List[str] = Field(
        min_length=1,
        description="Available ingredients"
    )
    max_calories: int = Field(default=400, gt=0)
    number_of_dishes: int = Field(default=5, ge=1, le=10)
    diet: str = "vegetarian"


class Recipe(BaseModel):
    name: str
    description: str
    calories_per_serving: int
    preparation_time_minutes: int
    ingredients_used: List[str]
    instructions: List[str]


class RecipeResponse(BaseModel):
    recipes: List[Recipe]