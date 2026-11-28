from dataclasses import dataclass

@dataclass
class Nutrition:
  calories: float
  protien: float
  fat: float
  carbs: float
  fiber: float


chicken_nutrition = Nutrition(
    calories=134 / 112,
    protein=25 / 112,
    fat=3 / 112,
    carbs=0 / 112,
    fiber=0 / 112
)

print(chicken_nutrition)
