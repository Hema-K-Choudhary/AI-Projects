import os
from google import genai
from google.genai import types
from app.schemas import RecipeResponse
from dotenv import load_dotenv

load_dotenv()
client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

MODEL = os.getenv("GEMINI_MODEL", "gemini-3.8-flash")


async def generate_recipes(
    ingredients: list[str],
    max_calories: int,
    number_of_dishes: int,
    diet: str
) -> RecipeResponse:

    prompt = f"""
    You are an expert nutritionist and chef.

    Suggest {number_of_dishes} low-calorie dishes using
    the following available ingredients:

    Ingredients: {", ".join(ingredients)}

    Requirements:
    - Maximum {max_calories} calories per serving.
    - Diet preference: {diet}.
    - Prefer using the available ingredients.
    - Suggest simple and healthy recipes.
    - Minimize oil, butter and high-calorie ingredients.
    - Provide realistic calorie estimates.
    - Mention ingredients that need to be added separately.
    - Do not suggest dishes that exceed the calorie limit.

    Generate suitable recipes.
    """

    response = await client.aio.models.generate_content(
        model=MODEL,
        contents=prompt,
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=RecipeResponse,
            temperature=0.7
        )
    )

    if response.parsed:
        return response.parsed

    raise ValueError("Gemini returned an empty response")