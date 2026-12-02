import csv

FILENAME = "workouts.csv"
FIELDNAMES = [
    "id",
    "date",
    "split_day",
    "exercise",
    "sets",
    "reps",
    "weight_lbs",
    "volume_lbs",
    "duration_min",
]
VALID_SPLITS = ["Push", "Pull", "Legs", "Cardio"]


def load_workouts(filename):
    workouts = []
    try:
        with open(filename, mode="r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                workouts.append({
                    "id": int(row["id"]),
                    "date": row["date"],
                    "split_day": row["split_day"],
                    "exercise": row["exercise"],
                    "sets": int(row["sets"]),
                    "reps": int(row["reps"]),
                    "weight_lbs": float(row["weight_lbs"]),
                    "volume_lbs": float(row["volume_lbs"]),
                    "duration_min": float(row["duration_min"]),
                })
    except FileNotFoundError:
        print(f"No existing file '{filename}' found. Starting with an empty log.")
    return workouts


def save_workouts(filename, workouts):
    with open(filename, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
        writer.writeheader()
        writer.writerows(workouts)
    print(f"Saved {len(workouts)} workout(s) to {filename}.")


def get_next_id(workouts):
    if not workouts:
        return 1
    return max(entry["id"] for entry in workouts) + 1


def add_workout_entry(workouts):
    date = input("Date (YYYY-MM-DD): ").strip()

    while True:
        split_day = input("Split day (Push/Pull/Legs/Cardio): ").strip().title()
        if split_day in VALID_SPLITS:
            break
        print("Invalid split day. Choose Push, Pull, Legs, or Cardio.")

    exercise = input("Exercise name: ").strip()

    try:
        if split_day == "Cardio":
            sets = 0
            reps = 0
            weight_lbs = 0.0
            duration_min = float(input("Duration (minutes): "))
        else:
            sets = int(input("Sets: "))
            reps = int(input("Reps: "))
            weight_lbs = float(input("Weight (lbs): "))
            duration_min = 0.0
    except ValueError:
        print("Invalid numeric input. Entry cancelled.")
        return

    volume_lbs = round(sets * reps * weight_lbs, 2)
    entry = {
        "id": get_next_id(workouts),
        "date": date,
        "split_day": split_day,
        "exercise": exercise,
        "sets": sets,
        "reps": reps,
        "weight_lbs": weight_lbs,
        "volume_lbs": volume_lbs,
        "duration_min": duration_min,
    }
    workouts.append(entry)
    print("Added entry:", entry)


def view_workouts_by_split(workouts):
    if not workouts:
        print("No workouts logged yet.")
        return

    choice = input("Filter by split (Push/Pull/Legs/Cardio/All): ").strip().title()
    if choice == "All":
        filtered = workouts
    elif choice in VALID_SPLITS:
        filtered = [w for w in workouts if w["split_day"] == choice]
    else:
        print("Invalid split choice.")
        return

    if not filtered:
        print(f"No workouts found for '{choice}'.")
        return

    print(
        f"\n{'ID':<4} {'Date':<12} {'Split':<8} {'Exercise':<20} "
        f"{'Sets':<5} {'Reps':<5} {'Weight':<8} {'Volume':<10} {'Min':<6}"
    )
    print("-" * 86)
    for w in filtered:
        print(
            f"{w['id']:<4} {w['date']:<12} {w['split_day']:<8} {w['exercise']:<20} "
            f"{w['sets']:<5} {w['reps']:<5} {w['weight_lbs']:<8.1f} "
            f"{w['volume_lbs']:<10.1f} {w['duration_min']:<6.1f}"
        )


def calculate_exercise_stats(workouts):
    name = input("Enter exercise name: ").strip().lower()
    matches = [w for w in workouts if w["exercise"].lower() == name]

    if not matches:
        print(f"No records found for '{name}'.")
        return

    total_sessions = len(matches)
    best_weight_entry = max(matches, key=lambda x: (x["weight_lbs"], x["reps"]))
    peak_volume = max(w["volume_lbs"] for w in matches)
    total_cardio_min = sum(w["duration_min"] for w in matches)

    print(f"\n--- Stats for {matches[0]['exercise']} ---")
    print(f"Total Sessions Logged: {total_sessions}")
    print(
        f"Top Weight: {best_weight_entry['weight_lbs']} lbs "
        f"x {best_weight_entry['reps']} reps"
    )
    print(f"Peak Session Volume: {peak_volume:.1f} lbs")
    print(f"Total Cardio Minutes: {total_cardio_min:.1f} min")


def update_or_delete_entry(workouts):
    if not workouts:
        print("No workouts available to edit or delete.")
        return

    try:
        target_id = int(input("Enter record ID: "))
    except ValueError:
        print("Invalid ID.")
        return

    entry = next((w for w in workouts if w["id"] == target_id), None)
    if not entry:
        print(f"No record found with ID {target_id}.")
        return

    action = input("Choose action (edit/delete): ").strip().lower()
    if action == "delete":
        workouts.remove(entry)
        print(f"Deleted record ID {target_id}.")
    elif action == "edit":
        try:
            entry["sets"] = int(input(f"Sets ({entry['sets']}): ") or entry["sets"])
            entry["reps"] = int(input(f"Reps ({entry['reps']}): ") or entry["reps"])
            entry["weight_lbs"] = float(
                input(f"Weight lbs ({entry['weight_lbs']}): ") or entry["weight_lbs"]
            )
            entry["duration_min"] = float(
                input(f"Duration min ({entry['duration_min']}): ") or entry["duration_min"]
            )
            entry["volume_lbs"] = round(
                entry["sets"] * entry["reps"] * entry["weight_lbs"], 2
            )
            print("Updated entry:", entry)
        except ValueError:
            print("Invalid numeric value. Update cancelled.")
    else:
        print("Invalid action.")


def main():
    workouts = load_workouts(FILENAME)
    while True:
        print("\n=== IronLog Menu ===")
        print("1. Add Workout Entry")
        print("2. View Workouts by Split")
        print("3. Calculate Exercise Stats")
        print("4. Update or Delete Entry")
        print("5. Save and Exit")

        choice = input("Select an option (1-5): ").strip()
        if choice == "1":
            add_workout_entry(workouts)
            save_workouts(FILENAME, workouts)
        elif choice == "2":
            view_workouts_by_split(workouts)
        elif choice == "3":
            calculate_exercise_stats(workouts)
        elif choice == "4":
            update_or_delete_entry(workouts)
            save_workouts(FILENAME, workouts)
        elif choice == "5":
            save_workouts(FILENAME, workouts)
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please choose 1-5.")


if __name__ == "__main__":
    main()
