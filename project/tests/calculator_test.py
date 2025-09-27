# test_calculator_tool.py

from tools.calculator_tool import scale_portions_to_calorie_range

def test_scale_portions_to_calorie_range():
    # Example input
    proposed_plan = {
        "Dosa": "1.5x",
        "Eggs": "1.5x",
        "Aloo Parantha": "1.5x"
    }
    calories_per_dish = {
        "Dosa": 168,
        "Eggs": 155,
        "Aloo Parantha": 250
    }
    calorie_min = 2000
    calorie_max = 4000

    scaled_plan, total_cals = scale_portions_to_calorie_range(
        proposed_plan,
        calories_per_dish,
        calorie_min,
        calorie_max
    )

    print("Scaled Plan:", scaled_plan)
    print("Total Calories:", total_cals)

if __name__ == "__main__":
    test_scale_portions_to_calorie_range()
