import streamlit as st
import json
import os
from mcp import run_agent

# Create menus folder if not exists
os.makedirs("menus", exist_ok=True)
if not os.path.exists("menus.json"):
    with open("menus.json", "w") as f:
        json.dump([], f)

st.title("🍽️ Agentic Mess Menu Planner")

# --- Menu Selection / Upload ---
with open("menus.json") as f:
    saved_menus = json.load(f)
menu_names = [m["name"] for m in saved_menus]

uploaded_pdf = st.file_uploader("Upload new menu PDF", type=["pdf"])
menu_select = st.selectbox("Or select existing menu", ["--None--"] + menu_names)

if uploaded_pdf:
    menu_name = st.text_input("Name for this menu")
else:
    menu_name = None

# --- Meal Preference & Calorie Range ---
meal_pref = st.radio("Meal preference", ["Veg", "Non-Veg"])
calorie_min = st.number_input("Calorie range min", value=650, step=50)
calorie_max = st.number_input("Calorie range max", value=750, step=50)

if st.button("Get Food Plan"):
    if not (uploaded_pdf or menu_select != "--None--"):
        st.error("Please upload or select a menu")
    else:
        # Save uploaded menu
        if uploaded_pdf:
            if not menu_name:
                st.error("Please provide a name for the menu")
                st.stop()
            pdf_path = f"menus/{menu_name}.pdf"
            with open(pdf_path, "wb") as f:
                f.write(uploaded_pdf.getbuffer())
            # Update menus.json
            saved_menus.append({"name": menu_name, "file_path": pdf_path})
            with open("menus.json", "w") as f:
                json.dump(saved_menus, f)
        else:
            # Use selected menu
            menu_entry = next((m for m in saved_menus if m["name"] == menu_select), None)
            if not menu_entry:
                st.error("Selected menu not found")
                st.stop()
            pdf_path = menu_entry["file_path"]

        # Run agent (MCP server)
        output_plan = run_agent(
            menu_pdf_path=pdf_path,
            meal_pref=meal_pref,
            calorie_min=calorie_min,
            calorie_max=calorie_max
        )

        st.subheader("Recommended Food Plan")
        if output_plan:
            for dish, portion in output_plan.items():
                st.write(f"{dish}: {portion}")
        else:
            st.info("No plan could be generated for the given constraints.")
