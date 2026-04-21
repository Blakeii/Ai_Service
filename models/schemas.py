from pydantic import BaseModel, Field

class UserStatsRequest(BaseModel):
    weight_kg: float = Field(..., gt=20, description="Weight in kg")
    height_cm: float = Field(..., gt=50, description="Height in cm")
    age_years: int = Field(..., gt=10, description="Age in years")
    gender: str = Field(..., description="'male' or 'female'")
    activity_level: str = Field(..., description="sedentary, light, moderate, active, very_active")
    goal: str = Field(..., description="lose_weight, maintain, gain_muscle")

class NutritionResponse(BaseModel):
    bmr: float
    tdee: float
    target_calories: int
    protein_g: int
    carbs_g: int
    fats_g: int