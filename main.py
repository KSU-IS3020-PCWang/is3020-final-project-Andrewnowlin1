"""
IronLog: Command-Line Workout Split and Progressive Overload Tracker
IS 3020 - Application Development I (Fall 2026)
Author: Andrew Nowlin
"""

import csv
from datetime import datetime

FILENAME = "workouts.csv"
SUMMARY_FILE = "weekly_summary.txt"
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
    """Load workout records from a CSV file and cast numeric fields."""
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
    except (ValueError, KeyError) as err:
        print(f"Error reading '{filename}': {err}. Starting with an empty log.")
    return workouts


def save_workouts(filename, workouts):
    """Write all workout dictionaries to the CSV file."""
    try:
        with open(filename, mode="w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
            writer.writeheader()
            writer.writerows(workouts)
        print(f"Saved {len(workouts)} workout(s) to {filename}.")
    except OSError as err:
        print(f"Error saving file: {err}")


def get_next_id(workouts):
    """Return the next available integer record ID."""
    return max((entry["id"] for entry in workouts), default=0) + 1


def prompt_date():
    """Prompt for a valid YYYY-MM-DD date string (defaults to today)."""
    today = datetime.today().strftime("%Y-%m-%d")
    while True:
        raw = input(f"Date (YYYY-MM-DD) [Enter for {today}]: ").strip()
        if not raw:
            return today
        try:
            datetime.strptime(raw, "%Y-%m-%d")
            return raw
        except ValueError:
            print("Invalid date format. Please use YYYY-MM-DD.")


def prompt_non_negative(prompt_text, cast_type):
    """Prompt until the user enters a valid non-negative int or float."""
    while True:
        try:
            value = cast_type(input(prompt_text).strip())
            if value < 0:
                print("Value cannot be negative.")
                continue
            return value
        except ValueError:
            print("Invalid number. Please try again.")


def add_workout_entry(workouts):
    """Collect validated strength or cardio data and append a new workout record."""
    date = prompt_date()

    while True:
        split_day = input("Split day (Push/Pull/Legs/Cardio): ").strip().title()
        if split_day in VALID_SPLITS:
            break
        print("Invalid split day. Choose Push, Pull, Legs, or Cardio.")

    while True:
        exercise = input("Exercise name: ").strip()
        if exercise:
            break
        print("Exercise name cannot be empty.")

    if split_day == "Cardio":
        sets = 0
        reps = 0
        weight_lbs = 0.0
        duration_min = prompt_non_negative("Duration (minutes): ", float)
    else:
        sets = prompt_non_negative("Sets: ", int)
        reps = prompt_non_negative("Reps: ", int)
        weight_lbs = prompt_non_negative("Weight (lbs): ", float)
        duration_min = 0.0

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
    print(f"\nLogged ID #{entry['id']}: {entry['exercise']} ({entry['split_day']}) on {entry['date']}.")


def view_workouts_by_split(workouts):
    """Display workouts filtered by split category or show all records."""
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
        f"\n{'ID':<4} {'Date':<12} {'Split':<8} {'Exercise':<22} "
        f"{'Sets':<5} {'Reps':<5} {'Weight':<8} {'Volume':<10} {'Min':<6}"
    )
    print("-" * 88)
    for w in filtered:
        print(
            f"{w['id']:<4} {w['date']:<12} {w['split_day']:<8} {w['exercise']:<22} "
            f"{w['sets']:<5} {w['reps']:<5} {w['weight_lbs']:<8.1f} "
            f"{w['volume_lbs']:<10.1f} {w['duration_min']:<6.1f}"
        )


def calculate_exercise_stats(workouts):
    """Display session count, top weight/reps, peak volume, and cardio minutes for an exercise."""
    if not workouts:
        print("No workouts logged yet.")
        return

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
        f"Top Weight:            {best_weight_entry['weight_lbs']:.1f} lbs "
        f"x {best_weight_entry['reps']} reps"
    )
    print(f"Peak Session Volume:   {peak_volume:,.1f} lbs")
    print(f"Total Cardio Minutes:  {total_cardio_min:.1f} min")


def update_or_delete_entry(workouts):
    """Edit numeric fields or delete a workout record by its unique ID."""
    if not workouts:
        print("No workouts available to edit or delete.")
        return

    try:
        target_id = int(input("Enter record ID: ").strip())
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
            sets_in = input(f"Sets ({entry['sets']}): ").strip()
            reps_in = input(f"Reps ({entry['reps']}): ").strip()
            weight_in = input(f"Weight lbs ({entry['weight_lbs']}): ").strip()
            dur_in = input(f"Duration min ({entry['duration_min']}): ").strip()

            new_sets = int(sets_in) if sets_in else entry["sets"]
            new_reps = int(reps_in) if reps_in else entry["reps"]
            new_weight = float(weight_in) if weight_in else entry["weight_lbs"]
            new_dur = float(dur_in) if dur_in else entry["duration_min"]

            if min(new_sets, new_reps, new_weight, new_dur) < 0:
                print("Values cannot be negative. Update cancelled.")
                return

            entry["sets"] = new_sets
            entry["reps"] = new_reps
            entry["weight_lbs"] = new_weight
            entry["duration_min"] = new_dur
            entry["volume_lbs"] = round(new_sets * new_reps * new_weight, 2)
            print(f"Updated record ID {target_id}.")
        except ValueError:
            print("Invalid numeric value. Update cancelled.")
    else:
        print("Invalid action. Choose 'edit' or 'delete'.")


def estimate_one_rep_max(workouts):
    """Estimate 1RM using the Epley formula: weight * (1 + reps / 30)."""
    if not workouts:
        print("No workouts logged yet.")
        return

    name = input("Enter strength exercise name for 1RM estimate: ").strip().lower()
    matches = [
        w for w in workouts
        if w["exercise"].lower() == name and w["weight_lbs"] > 0 and w["reps"] > 0
    ]

    if not matches:
        print(f"No strength records found for '{name}'.")
        return

    best_entry = max(
        matches,
        key=lambda w: w["weight_lbs"] * (1 + w["reps"] / 30.0),
    )
    est_1rm = best_entry["weight_lbs"] * (1 + best_entry["reps"] / 30.0)

    print(f"\n--- Estimated 1RM for {best_entry['exercise']} ---")
    print(f"Best Logged Set: {best_entry['weight_lbs']:.1f} lbs x {best_entry['reps']} reps")
    print(f"Estimated 1RM:   {est_1rm:.1f} lbs")
    print("Training Load Targets:")
    print(f"  75% (Hypertrophy): {est_1rm * 0.75:.1f} lbs")
    print(f"  85% (Strength):    {est_1rm * 0.85:.1f} lbs")
    print(f"  90% (Heavy):       {est_1rm * 0.90:.1f} lbs")


def export_weekly_summary(workouts):
    """Aggregate sets, tonnage, and cardio minutes by split day and export to a text file."""
    if not workouts:
        print("No workouts logged yet.")
        return

    lines = ["=== IronLog Weekly Training Summary ===", ""]
    grand_sets = 0
    grand_volume = 0.0
    grand_cardio = 0.0

    for split in VALID_SPLITS:
        split_entries = [w for w in workouts if w["split_day"] == split]
        total_sets = sum(w["sets"] for w in split_entries)
        total_volume = sum(w["volume_lbs"] for w in split_entries)
        total_cardio = sum(w["duration_min"] for w in split_entries)

        grand_sets += total_sets
        grand_volume += total_volume
        grand_cardio += total_cardio

        lines.append(f"{split}:")
        lines.append(f"  Sessions:       {len(split_entries)}")
        lines.append(f"  Total Sets:     {total_sets}")
        lines.append(f"  Total Tonnage:  {total_volume:,.1f} lbs")
        lines.append(f"  Cardio Minutes: {total_cardio:.1f} min")
        lines.append("")

    lines.append("--- Overall Totals ---")
    lines.append(f"Total Sets:     {grand_sets}")
    lines.append(f"Total Tonnage:  {grand_volume:,.1f} lbs")
    lines.append(f"Cardio Minutes: {grand_cardio:.1f} min")

    report = "\n".join(lines)
    print("\n" + report)

    try:
        with open(SUMMARY_FILE, mode="w", encoding="utf-8") as file:
            file.write(report + "\n")
        print(f"\nSummary exported to '{SUMMARY_FILE}'.")
    except OSError as err:
        print(f"Error exporting summary: {err}")


def main():
    """Run the main IronLog CLI menu loop."""
    workouts = load_workouts(FILENAME)
    while True:
        print("\n=== IronLog: Workout & Progressive Overload Tracker ===")
        print("1. Add Workout Entry")
        print("2. View Workouts by Split")
        print("3. Calculate Exercise Stats")
        print("4. Update or Delete Entry")
        print("5. Estimate One-Rep Max (1RM)")
        print("6. Export Weekly Summary")
        print("7. Save and Exit")

        choice = input("Select an option (1-7): ").strip()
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
            estimate_one_rep_max(workouts)
        elif choice == "6":
            export_weekly_summary(workouts)
        elif choice == "7":
            save_workouts(FILENAME, workouts)
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please choose 1-7.")


if __name__ == "__main__":
    main()
