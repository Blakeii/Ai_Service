from fastapi import FastAPI
from models.schemas import UserStatsRequest, NutritionResponse
from services.nutrition_calculator import calculate_bmr, calculate_tdee, calculate_target_macros

app = FastAPI(
    title="AI Nutrition API",
    description="Calculates macros, filters allergens, and ranks products.",
    version="1.0.0"
)

@app.post("/api/v1/calculate-nutrition", response_model=NutritionResponse)
def calculate_nutrition(user_stats: UserStatsRequest):
    # 1. Calculate BMR
    bmr = calculate_bmr(
        user_stats.weight_kg, 
        user_stats.height_cm, 
        user_stats.age_years, 
        user_stats.gender
    )
    
    # 2. Calculate TDEE
    tdee = calculate_tdee(bmr, user_stats.activity_level)
    
    # 3. Get final macros based on goal
    macros = calculate_target_macros(tdee, user_stats.goal, user_stats.gender)
    
    return {
        "bmr": round(bmr, 2),
        "tdee": round(tdee, 2),
        **macros
    }

# Run this using: uvicorn main:app --reload