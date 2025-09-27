# test_time_tool.py

from tools.time_tool import get_current_day_slot

def test_get_current_day_slot():
    day, slot = get_current_day_slot()
    print(f"Today is {day} and the current meal slot is {slot}.")

if __name__ == "__main__":
    test_get_current_day_slot()
