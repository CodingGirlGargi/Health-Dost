from datetime import datetime

def get_current_day_slot():
    now = datetime.now()
    day = now.strftime("%A")
    hour = now.hour
    # hour = 23
    if 6 <= hour <= 10:
        slot = "Breakfast"
    elif 11 <= hour <= 15:
        slot = "Lunch"
    elif 19<= hour <=22:
        slot = "Dinner"
    else:
        slot = "Null"
    return day, slot
