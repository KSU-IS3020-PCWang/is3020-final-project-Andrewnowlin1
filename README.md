# IronLog: Command-Line Workout Split and Progressive Overload Tracker

**Student:** Andrew Nowlin  
**Course:** IS 3020 – Application Development I (Section W01, Fall 2026)

## Overview
IronLog is a menu-driven Python command-line application for tracking structured weekly training splits (Push, Pull, Legs, and Cardio) and monitoring progressive overload. All workout records are stored locally in `workouts.csv`.

## Features
- **CSV Persistence (`load_workouts`, `save_workouts`):** Automatically loads existing logs on startup and saves changes to `workouts.csv`.
- **Add Workout Entry (`add_workout_entry`):** Validates dates, split categories, and non-negative numeric inputs, and automatically calculates session volume (`sets × reps × weight_lbs`).
- **View Workouts by Split (`view_workouts_by_split`):** Displays a formatted table filtered by `Push`, `Pull`, `Legs`, `Cardio`, or `All`.
- **Exercise Statistics (`calculate_exercise_stats`):** Shows total sessions, top weight and reps, peak session volume, and total cardio minutes for any exercise.
- **Edit or Delete Records (`update_or_delete_entry`):** Updates numeric fields (with automatic volume recalculation) or removes entries by record ID.
- **1RM Estimator (`estimate_one_rep_max`):** Estimates one-rep max using the Epley formula (`weight × (1 + reps / 30)`) and displays 75%, 85%, and 90% training load targets.
- **Weekly Summary Export (`export_weekly_summary`):** Summarizes sets, tonnage, and cardio minutes by split day and exports the report to `weekly_summary.txt`.

## How to Run
1. Open the project folder in PyCharm.
2. Run `main.py` using Python 3.
3. Follow the on-screen menu prompts (options `1`–`7`).

## Project Files
- `main.py` — Main Python application.
- `workouts.csv` — Sample workout log data.
- `weekly_summary.txt` — Generated when running Option 6.
- `README.md` — Project documentation.
- `AI_USAGE.md` — Documentation of AI-assisted improvements.
