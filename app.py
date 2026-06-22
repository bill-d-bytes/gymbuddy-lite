import streamlit as st
from services.profile_services import QUESTIONS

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

    st.json(st.session_state.profile)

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

        from services.workout_service import generate_workout

        st.write("Profile Data:")
        st.write(st.session_state.profile)

        workout = generate_workout(st.session_state.profile, workout_type)

        st.markdown(workout)