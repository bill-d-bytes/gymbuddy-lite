# Receive profile
# Build prompt
# Call LLM
# Return workout plan

from llm import llm
from prompts.workouts_prompt import workout_prompt

def generate_workout(profile: dict, workout_types: str):

    prompt = workout_prompt.format(
        goal = profile["goal"],
        weight = profile["weight"],
        days_per_week=profile["days_per_week"],
        experience=profile["experience"],
        workout_type = workout_types
    )

    response = llm.invoke(prompt)

    return response.content