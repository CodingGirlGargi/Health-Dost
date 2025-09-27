import sys
import os

# Add project root to sys.path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from tools.menu_tool import extract_menu_for_day_slot

# Path to your existing PDF
pdf_path = "menus/Gulmohar Mess Menu.pdf"  # Replace with your PDF file path

# --- Test Cases ---
# Example: Monday Breakfast Veg
dishes_veg_breakfast = extract_menu_for_day_slot(pdf_path, "Monday", "Breakfast", preference="Veg")
print("Monday Breakfast (Veg):", dishes_veg_breakfast)

# Example: Monday Breakfast Non-Veg
dishes_nonveg_breakfast = extract_menu_for_day_slot(pdf_path, "Monday", "Breakfast", preference="Non-Veg")
print("Monday Breakfast (Non-Veg):", dishes_nonveg_breakfast)

# Example: Monday Lunch Veg
dishes_veg_lunch = extract_menu_for_day_slot(pdf_path, "Monday", "Lunch", preference="Veg")
print("Monday Lunch (Veg):", dishes_veg_lunch)

# Example: Monday Lunch Non-Veg
dishes_nonveg_lunch = extract_menu_for_day_slot(pdf_path, "Monday", "Lunch", preference="Non-Veg")
print("Monday Lunch (Non-Veg):", dishes_nonveg_lunch)
