# test_nutrition_tool.py

from tools.nutrition_tool import get_calories_for_dish

def test_get_calories_for_dish():
    # dishes = ["Dosa", "Eggs", "Aloo Parantha"]
    dishes = ["Milk", "Apple", "Potato Capsicum Curry"]
    for dish in dishes:
        calories = get_calories_for_dish(dish)
        print(f"Calories in {dish}: {calories}")

if __name__ == "__main__":
    test_get_calories_for_dish()
