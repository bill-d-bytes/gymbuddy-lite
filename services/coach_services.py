from llm import llm
from prompts.coach_prompt import coach_prompt
from services.workout_logger import laod_workouts

def analyze_progress(profile):

    workouts = laod_workouts()

    workout_history = ""

    for workout in workouts:
        workout_history += (

            f"Date: {workout.get('date', 'Unknown')}, "
            f"Exercise: {workout['exercise']}, "
            f"Weight: {workout['weight']}kg, "
            f"Reps: {workout['reps']}\n"
        )
    
    prompt = coach_prompt.format(
        goal = profile["goal"],
        weight = profile["weight"],
        days_per_week = profile["days_per_week"],
        experience = profile["experience"],
        workout_history = workout_history,
    )

    response = llm.invoke(prompt)

    return response.content