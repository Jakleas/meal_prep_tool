from dataclasses import dataclass

@dataclass
class Nutrition:
  calories: float
  protein: float
  fat: float
  carbs: float
  fiber: float

@dataclass
class Ingredient:
  name: Str
  raw: Nutrition
  cooked: Nutrition | None = None

def nutrition_per_gram(serving_grams: float, calories: float, protein: float, fat: float, carbs: float, fiber: float) -> Nutrition:
  if serving_grams <= 0:
    raise ValueError("serving grams must be greater than zero")

  return Nutrition(
    calories = calories / serving_grams,
    protein = protein / serving_grams,
    fat = fat / serving_grams,
    carbs = carbs / serving_grams,
    fiber = fiber / serving_grams,
  )
  


#Test nutrition and ingredient classes for 'chicken'

chicken_nutrition = nutrition_per_gram(
    serving_grams=112,
    calories=134,
    protein=25,
    fat=3,
    carbs=0,
    fiber=0
)
print(chicken_nutrition)

chicken = Ingredient(
    name="Chicken Breast",
    raw=chicken_nutrition,
    cooked = None
  )
print(chicken)

