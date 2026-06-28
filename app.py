import streamlit as st
from services.profile_services import QUESTIONS
from services.workout_service import generate_workout
from services.workout_logger import save_workout, laod_workouts
from services.coach_services import analyze_progress
import pandas as pd
# Page Config

st.set_page_config(
    page_title="GymBuddy Lite",
    layout="centered"
)

st.title("GymBudyy Lite")

# Session State init

if "profile" not in st.session_state:
    st.session_state.profile = {}

if "current_question" not in st.session_state:
    st.session_state.current_question = 0

if "workout_plan" not in st.session_state:
    st.session_state.workout_plan = None

# Get current QUESTIONS

current_index = st.session_state.current_question

# Ask QUESTIONS 1/1

if current_index < len(QUESTIONS):

    questions = QUESTIONS[current_index]

    st.subheader(questions["question"])

    answer = st.text_input(
        label="Your Answer",
        key=f"answer_{current_index}"

    )

    if st.button("Next"):

        if answer.strip():

            field = questions["field"]

            st.session_state.profile[field] = answer

            st.session_state.current_question += 1

            st.rerun()
        
        else:
            st.warning("Please enter an answer.")


# Profile Completed

else: 
    st.success("Profile Completed")
    st.subheader("Your Fitness Profile")
    profile = st.session_state.profile

    st.info(
        f"""

        Goal: {profile['goal']}
        
        Weight: {profile['weight']} kg
        
        Training Days: {profile['days_per_week']}

        Experience: {profile['experience']}

        """
    )
    st.divider()

    # WOrkout Generator
    st.subheader("Generate Workout")

    workout_type = st.selectbox(
        "Select Workout Type", 
        [
            "Push Day",
            "Pull Day",
            "Leg Day", 
            "Full Body"
        ]
    )


    if st.button("Generate Workout"):

        st.session_state.workout_plan = generate_workout(
            st.session_state.profile, 
            workout_type
        )
    if st.session_state.get("workout_plan"):

        st.markdown(st.session_state.workout_plan)
        st.divider()

        # Workout Logger

        st.subheader("Log Workout")

        exercise = st.text_input("Exercise")

        weight = st.number_input(
            "Weight(KG)",
            min_value=0.0,
            step=2.5
        )

        reps = st.number_input(
            "Reps",
            min_value=1,
            step=1
        )

        if st.button("Save Workout"):

            save_workout(
                exercise,
                weight,
                reps,
            )

            st.success("Workout Saved")

            st.rerun()

        st.divider()

        # Workout History

        st.subheader("Workout History")

        workouts = laod_workouts()

        if workouts:

            for workouts in workouts:

                st.write(
                    f"""
                    {workouts['exercise']} |
                    {workouts['weight']} kg x 
                    {workouts["reps"]} reps
                    """
                )
        else:

            st.info("No Workouts logged yet")
    else:
        st.divider()
        st.info("Generate a workout first to unlock workout logging and history.")

    
    workouts = laod_workouts()

#Dashboard

    if workouts:
        df = pd.DataFrame(workouts)
    
        st.divider()
        st.subheader("Dashboard")

        col1, col2, col3, = st.columns(3)

        with col1:
            st.metric(
                "Total Workouts",
                len(df)
            )
        with col2:
            st.metric(
                "Exercise Tracked",
                df["exercise"].nunique()
            )

        with col3:
            st.metric(
                "Current Goal",
                st.session_state.profile["goal"]
            )
        st.divider()

        selected_exercise = st.selectbox(
            "Select Exercise", 
            df["exercise"].unique()
        )

        exercise_df = df[
            df["exercise"] == selected_exercise
        ]

        st.subheader(
            f"{selected_exercise} Progress"
        )

        st.line_chart(
            exercise_df["weight"]
        )

        st.metric(
            "Best Lift",
            f"{exercise_df['weight'].max()} kg"
        )

# AI Progress Coach
    
    st.divider()

    st.header("AI Progress Coach")

    if st.button("Analyze My Progress"):
        from services.coach_services import analyze_progress

        analysis = analyze_progress(
            st.session_state.profile
        )
        # st.write(type(analysis)) #For Debugging 

        st.subheader("Strengths")
        for item in analysis.strengths:
            st.success(item)
        
        st.subheader("Weaknesses")
        for item in analysis.weaknesses:
            st.warning(item)

        st.subheader("Recommendations")
        for item in analysis.recommendations:
            st.info(item)

        st.subheader("Next Steps")
        for item in analysis.next_steps:
            st.write(f"• {item}")

        