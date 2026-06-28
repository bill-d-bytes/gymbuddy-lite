from llm import llm
from prompts.coach_prompt import coach_prompt
from services.workout_logger import laod_workouts
from schemas.progress_schema import ProgressAnalysis

def analyze_progress(profile) -> ProgressAnalysis:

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

    structured_llm = llm.with_structured_output(ProgressAnalysis)

    response = structured_llm.invoke(prompt)

    return ProgressAnalysis.parse_obj(response)