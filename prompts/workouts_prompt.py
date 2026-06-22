from langchain_core.prompts import PromptTemplate

workout_prompt = PromptTemplate(

    template="""

You are an expert fitness coach.

Create a personalized {workout_type} workout plan.

User Profile:
- Goal: {goal}
- Weight: {weight} kg
- Training Days Per Week: {days_per_week}
- Experience Level: {experience}

Instructions:
1. Recommend 5-6 exercises.
2. Include sets and reps.
3. Keep it suitable for the user's experience level.
4. Add a short progressive overload tip.
5. Format the response nicely.

Workout Plan:

""",

input_variables=[
    "goal",
        "weight",
        "days_per_week",
        "experience",
        "workout_type",
],



)