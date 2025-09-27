import requests
import os
from dotenv import load_dotenv

load_dotenv()

NUTRITIONIX_APP_ID = os.getenv("NUTRITIONIX_APP_ID")
NUTRITIONIX_API_KEY = os.getenv("NUTRITIONIX_API_KEY")

def get_calories_for_dish(dish):
    url = "https://trackapi.nutritionix.com/v2/natural/nutrients"
    headers = {
        "x-app-id": NUTRITIONIX_APP_ID,
        "x-app-key": NUTRITIONIX_API_KEY,
        "Content-Type": "application/json"
    }
    data = {"query": dish, "timezone": "US/Eastern"}
    try:
        r = requests.post(url, headers=headers, json=data)
        r.raise_for_status()
        items = r.json().get("foods", [])
        if items:
            return items[0]["nf_calories"]
    except requests.exceptions.RequestException:
        return 0
    return 0
