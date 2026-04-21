def calculate_bmr(weight_kg: float, height_cm: float, age_years: int, gender: str) -> float:
    """Mifflin-St Jeor Equation"""
    if gender.lower() == "male":
        return (10 * weight_kg) + (6.25 * height_cm) - (5 * age_years) + 5
    else:
        return (10 * weight_kg) + (6.25 * height_cm) - (5 * age_years) - 161

def calculate_tdee(bmr: float, activity_level: str) -> float:
    """Total Daily Energy Expenditure"""
    activity_multipliers = {
        "sedentary": 1.2,       # Little to no exercise
        "light": 1.375,         # Light exercise 1-3 days/week
        "moderate": 1.55,       # Moderate exercise 3-5 days/week
        "active": 1.725,        # Heavy exercise 6-7 days/week
        "very_active": 1.9      # Very heavy exercise, physical job
    }
    multiplier = activity_multipliers.get(activity_level.lower(), 1.2)
    return bmr * multiplier

def calculate_target_macros(tdee: float, goal: str, gender: str) -> dict:
    """Adjusts calories based on goal and generates macro split"""
    
    # 1. Adjust Calories based on Goal
    if goal.lower() == "lose_weight":
        target_calories = tdee - 500  # 500 kcal deficit
    elif goal.lower() == "gain_muscle":
        target_calories = tdee + 300  # 300 kcal surplus
    else:
        target_calories = tdee        # Maintain weight
        
    # Health Safety Constraint
    min_calories = 1500 if gender.lower() == "male" else 1200
    target_calories = max(target_calories, min_calories)

    # 2. Macro Split (Balanced approach: 30% Protein, 35% Carbs, 35% Fats)
    # 1g Protein = 4 kcal, 1g Carbs = 4 kcal, 1g Fat = 9 kcal
    protein_cals = target_calories * 0.30
    carbs_cals = target_calories * 0.35
    fats_cals = target_calories * 0.35

    return {
        "target_calories": round(target_calories),
        "protein_g": round(protein_cals / 4),
        "carbs_g": round(carbs_cals / 4),
        "fats_g": round(fats_cals / 9)
    }