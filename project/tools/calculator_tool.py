def scale_portions_to_calorie_range(proposed_plan, calories_per_dish, calorie_min, calorie_max):
    scaling = {"Full": 1.0, "Half": 0.5, "1.5x": 1.5}
    numeric_plan = {}
    total_cals = 0
    for dish, portion in proposed_plan.items():
        factor = scaling.get(portion, 1.0)
        dish_cals = calories_per_dish.get(dish, 0) * factor
        numeric_plan[dish] = round(dish_cals)
        total_cals += dish_cals

    if total_cals < calorie_min or total_cals > calorie_max:
        scale_factor = (calorie_min + calorie_max) / 2 / total_cals
        for dish in numeric_plan:
            numeric_plan[dish] = round(numeric_plan[dish] * scale_factor)
        total_cals = sum(numeric_plan.values())

    return numeric_plan, total_cals
