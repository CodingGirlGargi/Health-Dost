import PyPDF2
import re

def extract_menu_for_day_slot(pdf_path, day, meal_slot, preference="Veg"):
    print("Yay i am inside the function.")
    text = ""
    with open(pdf_path, "rb") as f:
        reader = PyPDF2.PdfReader(f)
        for page in reader.pages:
            text += page.extract_text() + "\n"

    # Extract day section
    print(text)
    day_pattern = re.compile(rf"{day}.*?(?=Monday|Tuesday|Wednesday|Thursday|Friday|Saturday|Sunday|$)", re.S | re.I)
    match = day_pattern.search(text)
    if not match:
        return []

    section = match.group(0)
    # Extract meal slot
    slot_pattern = re.compile(rf"{meal_slot}:(.*?)(?:Breakfast|Lunch|Dinner|$)", re.S | re.I)
    slot_match = slot_pattern.search(section)
    if not slot_match:
        return []

    dishes = [d.strip() for d in slot_match.group(1).split(",") if d.strip()]
    # Filter by Veg/Non-Veg
    if preference.lower() == "veg":
        dishes = [d for d in dishes if not any(meat in d.lower() for meat in ["chicken", "egg", "fish", "mutton", "prawn"])]
    else:
        dishes = [d for d in dishes if any(meat in d.lower() for meat in ["chicken", "egg", "fish", "mutton", "prawn"])]
    return dishes
