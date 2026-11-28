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


#Test nutrition and ingredient classes for 'chicken'
chicken_nutrition = Nutrition(
    calories=134 / 112,
    protein=25 / 112,
    fat=3 / 112,
    carbs=0 / 112,
    fiber=0 / 112
  )
print(chicken_nutrition)

chicken = Ingredient(
    name="Chicken Breast",
    raw=chicken_nutrition
  )
print(chicken)

