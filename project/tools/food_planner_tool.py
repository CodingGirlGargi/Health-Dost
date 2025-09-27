import os
import requests
import json

from dotenv import load_dotenv
load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

from google import genai
client = genai.Client(api_key=GEMINI_API_KEY)


# def plan_meal_with_llm(dishes, calories_per_dish, calorie_min, calorie_max):
#     prompt = f"""
#     You are a meal planner AI. The user has these dishes: {dishes}.
#     Calories per dish: {calories_per_dish}.
#     Target calorie range: {calorie_min}-{calorie_max}.
#     Suggest a meal plan with rough portions ('Full', 'Half', '1.5x') to meet range.
#     Return as a dict of {{dish: portion}}.
#     """
#     try:
#         response = requests.post(
#             "https://api.gemini.com/v1/llm",
#             headers={"Authorization": f"Bearer {GEMINI_API_KEY}"},
#             json={"prompt": prompt, "max_tokens": 300}
#         )
#         data = response.json()
#         return data.get("plan", {})
#     except requests.exceptions.RequestException:
#         return {}



# client = genai.Client(api_key=GEMINI_API_KEY)
# model="gemini-2.5-flash",
def plan_meal_with_llm(dishes, calories_per_dish, calorie_min, calorie_max):
    prompt = f"""
    You are a meal planner AI. The user has these dishes: {dishes}.
    Calories per dish: {calories_per_dish}.
    Target calorie range: {calorie_min}-{calorie_max}.
    Suggest a meal plan with rough portions ('Full', 'Half', '1.5x', etc) to meet range.
    Return as a dict of {{dish: portion}}.
    """
    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt,
        )
        # Gemini response text may be JSON string; parse if needed
        
        try:
            plan = json.loads(response.text)
            if isinstance(plan, dict):
                return plan
        except json.JSONDecodeError:
            # If response is not JSON, return raw text in dict
            return {"plan_text": response.text}
            return response.text
    except Exception as e:
        # print(f"Error: {e}")
        return {"Error":e}
