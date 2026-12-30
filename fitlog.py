import json
import os
from datetime import date

DATA_FILE = "fitlog_data.json"


def load_data():
    if not os.path.exists(DATA_FILE):
        return {"meals": [], "workouts": []}
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_data(data):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)


def add_meal(data):
    name = input("Meal name: ").strip()
    calories = int(input("Calories (kcal): "))
    protein = float(input("Protein (g): "))
    carbs = float(input("Carbs (g): "))
    fat = float(input("Fat (g): "))

    entry = {
        "date": str(date.today()),
        "name": name,
        "calories": calories,
        "protein": protein,
        "carbs": carbs,
        "fat": fat,
    }
    data["meals"].append(entry)
    save_data(data)
    print(f"Saved meal: {name} ({calories} kcal)\n")


def add_workout(data):
    exercise = input("Exercise name: ").strip()
    sets = int(input("Sets: "))
    reps = int(input("Reps per set: "))
    weight = float(input("Weight (kg): "))
    volume = sets * reps * weight

    entry = {
        "date": str(date.today()),
        "exercise": exercise,
        "sets": sets,
        "reps": reps,
        "weight": weight,
        "volume": volume,
    }
    data["workouts"].append(entry)
    save_data(data)
    print(f"Saved workout: {exercise} — Total volume: {volume:.1f} kg\n")


def show_today_summary(data):
    today = str(date.today())
    meals = [m for m in data["meals"] if m["date"] == today]
    workouts = [w for w in data["workouts"] if w["date"] == today]

    total_cal = sum(m["calories"] for m in meals)
    total_p = sum(m["protein"] for m in meals)
    total_c = sum(m["carbs"] for m in meals)
    total_f = sum(m["fat"] for m in meals)
    total_vol = sum(w["volume"] for w in workouts)

    print(f"\n--- Summary for {today} ---")
    print(f"Calories: {total_cal} kcal | P: {total_p:.1f}g | C: {total_c:.1f}g | F: {total_f:.1f}g")
    print(f"Total Workout Volume: {total_vol:.1f} kg across {len(workouts)} exercise(s)\n")


def main():
    data = load_data()
    while True:
        print("1. Log a meal")
        print("2. Log a workout set")
        print("3. Show today's summary")
        print("4. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_meal(data)
        elif choice == "2":
            add_workout(data)
        elif choice == "3":
            show_today_summary(data)
        elif choice == "4":
            break
        else:
            print("Invalid option.\n")


if __name__ == "__main__":
    main()
