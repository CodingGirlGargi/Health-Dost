from mcp import MCPAgent, Tool
from tools.time_tool import get_current_day_slot
from tools.menu_tool import extract_menu_for_day_slot
from tools.nutrition_tool import get_calories_for_dish
from tools.food_planner_tool import plan_meal_with_llm
from tools.calculator_tool import scale_portions_to_calorie_range

# Wrap each function as MCP Tool
time_tool = Tool("Time Tool", get_current_day_slot, "Returns current day and meal slot")
menu_tool = Tool("Menu Tool", extract_menu_for_day_slot, "Extract dishes for a day and meal slot")
nutrition_tool = Tool("Nutrition Tool", get_calories_for_dish, "Get calories for a dish")
meal_planner_tool = Tool("Meal Planner Tool", plan_meal_with_llm, "LLM plans meal for calorie range")
calculator_tool = Tool("Calculator Tool", scale_portions_to_calorie_range, "Scales portions to calorie range")

# Create agent and register tools
agent = MCPAgent("MealPlannerAgent")
agent.register_tools([time_tool, menu_tool, nutrition_tool, meal_planner_tool, calculator_tool])

def run_agent(menu_pdf_path, meal_pref, calorie_min, calorie_max, max_loops=3):
    """
    Run the MCP agent to plan a meal
    """
    prompt = f"""
    You are a meal planning AI.
    Menu PDF path: {menu_pdf_path}
    Meal preference: {meal_pref}
    Calorie range: {calorie_min}-{calorie_max} kcal
    Maximum loops: {max_loops}

    Steps:
    1. Determine the current day and meal slot.
    2. Extract dishes from the menu PDF for that day and slot.
    3. Get calorie info for each dish.
    4. Plan a meal using LLM.
    5. Scale portions to meet calorie range.
    Return the final meal plan as a dict of {{dish: portion}}.
    """

    result = agent.run(prompt)
    return result
