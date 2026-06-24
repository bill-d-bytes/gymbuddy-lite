from langchain_core.prompts import PromptTemplate

coach_prompt = PromptTemplate(
    template="""

You are an expert fitness coach.

Analyze the user's fitness profile and workout history.

User Profile:
Goal: {goal}
Weight: {weight} kg
Training Days: {days_per_week}
Experience Level: {experience}

Workout History:
{workout_history}

Tasks:
1. Identify progress patterns.
2. Identify possible plateaus.
3. Highlight strengths.
4. Suggest improvements.
5. Recommend the next steps.

Keep the response practical and easy to understand.
You are an expert fitness coach.

Analyze the user's fitness profile and workout history.

User Profile:
Goal: {goal}
Weight: {weight} kg
Training Days: {days_per_week}
Experience Level: {experience}

Workout History:
{workout_history}

Tasks:
1. Identify progress patterns.
2. Identify possible plateaus.
3. Highlight strengths.
4. Suggest improvements.
5. Recommend the next steps.

Keep the response practical and easy to understand.
    You are an expert fitness coach.

    Analyze the user's fitness profile and workout history.

    User Profile:
    Goal: {goal}
    Weight: {weight} kg
    Training Days: {days_per_week}
    Experience Level: {experience}

    Workout History:
    {workout_history}

    Tasks:
    1. Identify progress patterns.
    2. Identify possible plateaus.
    3. Highlight strengths.
    4. Suggest improvements.
    5. Recommend the next steps.

    Keep the response practical and easy to understand.

    """,
    input_variables= [
        "goal",
        "weight",
        "day_per_week",
        "experience",
        "workout_history"
    ]
        
    

)