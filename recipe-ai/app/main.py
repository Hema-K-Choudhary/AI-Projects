from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException
from dotenv import load_dotenv
import os

from app.schemas import RecipeRequest, RecipeResponse
from app.gemini_service import generate_recipes

load_dotenv()


@asynccontextmanager
async def lifespan(app: FastAPI):
    if not os.getenv("GEMINI_API_KEY"):
        raise RuntimeError("GEMINI_API_KEY is missing")
    yield


app = FastAPI(
    title="Low Calorie Recipe Generator",
    description="Generate healthy recipes using Gemini AI",
    version="1.0.0",
    lifespan=lifespan
)


@app.get("/health")
async def health_check():
    return {"status": "healthy"}


@app.post("/generate-recipes", response_model=RecipeResponse)
async def get_recipes(request: RecipeRequest):

    try:
        result = await generate_recipes(
            ingredients=request.ingredients,
            max_calories=request.max_calories,
            number_of_dishes=request.number_of_dishes,
            diet=request.diet
        )

        return result

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Recipe generation failed: {str(e)}"
        )