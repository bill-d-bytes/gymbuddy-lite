import json
from pathlib import Path

WORKOUT_FILE = Path("data/workouts.json")

def laod_workouts():
    with open(WORKOUT_FILE, "r") as file:
        return json.load(file)
    
def save_workout(exercise, weight, reps):

    workouts = laod_workouts()

    workouts.append(
        {
            "exercise": exercise,
            "weight": weight,
            "reps": reps
        }
    )

    with open(WORKOUT_FILE, "w") as file:
        json.dump(workouts, file, indent=4)