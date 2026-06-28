# 🏋️ GymBuddy Lite

An AI-powered fitness coaching application built using **Python, Streamlit, LangChain, Groq, and Pydantic**. GymBuddy Lite helps users generate personalized workout plans, track workouts, analyze progress, and receive AI-powered fitness recommendations.

---

## 🚀 Features

### 👤 Fitness Profile Onboarding

- Multi-step onboarding flow
- Collects:
  - Fitness Goal
  - Weight
  - Training Days Per Week
  - Experience Level

- Stores user profile using Streamlit Session State

### 🤖 AI Workout Generator

- Generates personalized workout plans using Groq LLM
- Supports:
  - Push Day
  - Pull Day
  - Leg Day
  - Full Body Workouts

- Uses LangChain Prompt Templates for dynamic prompt generation

### 📝 Workout Logger

- Log exercises performed
- Track:
  - Exercise Name
  - Weight Lifted
  - Repetitions

- Stores workout data in JSON format

### 📈 Workout Analytics Dashboard

- Total workouts tracked
- Exercises tracked
- Best lift achieved
- Exercise-specific progress charts
- Interactive analytics using Pandas and Streamlit

### 🧠 AI Progress Coach

- Analyzes workout history
- Identifies:
  - Strengths
  - Weaknesses
  - Recommendations
  - Next Steps

- Uses historical workout data for personalized feedback

### 📦 Structured Outputs with Pydantic

- AI responses are validated using Pydantic models
- Prevents inconsistent LLM outputs
- Produces structured fitness insights

---

## 🏗️ Project Architecture

```text
GymBuddy Lite
│
├── app.py
│
├── data/
│   └── workouts.json
│
├── prompts/
│   ├── workout_prompt.py
│   └── coach_prompt.py
│
├── schemas/
│   └── progress_schema.py
│
├── services/
│   ├── profile_services.py
│   ├── workout_service.py
│   ├── workout_logger.py
│   └── coach_services.py
│
├── llm.py
│
└── README.md
```

---

## 🛠️ Tech Stack

### Frontend

- Streamlit

### Backend

- Python

### AI Framework

- LangChain

### LLM

- Groq

### Data Validation

- Pydantic

### Data Analysis

- Pandas

### Storage

- JSON

### Version Control

- Git & GitHub

---

## 📊 Workflow

```text
User Profile
      ↓
Workout Generation
      ↓
Workout Logging
      ↓
Workout History
      ↓
Analytics Dashboard
      ↓
AI Progress Coach
      ↓
Structured Output
```

---

## 🧠 Key Concepts Demonstrated

### Generative AI

- Prompt Engineering
- Context Injection
- Personalized Responses

### LangChain

- Prompt Templates
- Structured Outputs

### Pydantic

- Schema Validation
- Typed AI Responses

### Streamlit

- Session State Management
- Interactive UI Components

### Data Analytics

- Pandas DataFrames
- Progress Tracking
- Visualization

---

## ⚙️ Installation

### Clone Repository

```bash
git clone <your-repository-url>
cd gymbuddy-lite
```

### Create Virtual Environment

```bash
uv venv
source .venv/bin/activate
```

### Install Dependencies

```bash
uv sync
```

### Environment Variables

Create a `.env` file:

```env
GROQ_API_KEY=your_api_key
```

### Run Application

```bash
streamlit run app.py
```

---

## 📸 Screenshots

### Fitness Profile Setup

- Multi-step onboarding flow

### Workout Generator

- AI-generated personalized workout plans

### Workout Logger

- Track exercises, weights, and reps

### Dashboard

- Workout analytics and progress tracking

### AI Progress Coach

- Structured fitness insights powered by LLMs

---

## 🎯 Learning Outcomes

This project demonstrates:

- Building AI-powered applications with LangChain
- Prompt Engineering
- Structured Outputs with Pydantic
- State Management using Streamlit
- Data Persistence
- Analytics Dashboards
- Real-world AI application architecture

---

## 🔮 Future Improvements

- User Authentication
- Database Integration (PostgreSQL)
- Nutrition Coach
- Workout Plan Export (PDF)
- Multi-user Support
- Agentic AI Coach
- RAG-based Fitness Knowledge Base

---

## 👨‍💻 Author

**Uppada Venkateshwara**

Aspiring AI Engineer | GenAI Developer | Building AI-powered applications using LangChain, LLMs, and Agentic AI.
