# test_gemini_tool.py
import json 
import re
from tools.food_planner_tool import plan_meal_with_llm

def test_plan_meal_with_llm():
    # Example dishes and their calories
    dishes = ["Dosa", "Eggs", "Coffee"]
    calories_per_dish = {"Dosa": 168, "Eggs": 155, "Coffee": 250}
    calorie_min = 600
    calorie_max = 800

    plan = plan_meal_with_llm(dishes, calories_per_dish, calorie_min, calorie_max)
    # print(plan)
    plan_text = plan['plan_text']
    
    if plan_text:
        # print(plan_text)
        json_match = re.search(r"\{.*\}", plan_text, re.DOTALL)
        plan_dict = json.loads(json_match.group())
        print("For the calories of these dishes: ")
        for _, __ in calories_per_dish.items():
            print(f"{_}: {__}")
        for dish, portion in plan_dict.items():
            # if portion == "Full":
            #     portion = "1x"
            print(f"{dish}: {portion}")
        # print(plan_dict)
    else:
        print(plan["Error"])


if __name__ == "__main__":
    test_plan_meal_with_llm()
