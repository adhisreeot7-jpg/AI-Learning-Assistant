import requests
import streamlit as st

API_BASE_URL = "http://127.0.0.1:8000"

ACTIONS = {
    "Explain": "/explain",
    "Study Notes": "/notes",
    "Summary": "/summary",
    "Quiz": "/quiz",
    "Key Points": "/keypoints",
    "Ask Question": "/ask",
}


st.set_page_config(
    page_title="AI Learning Assistant",
    page_icon="📚",
    layout="centered",
)

st.title("AI Learning Assistant")
st.write("Study any topic using AI-generated explanations, notes, summaries, quizzes, and answers.")

topic = st.text_input("Enter a study topic", placeholder="Example: Python Loops")
action = st.selectbox("Choose an action", list(ACTIONS.keys()))

question = ""
if action == "Ask Question":
    question = st.text_area("Enter your follow-up question")

if st.button("Generate"):
    if not topic.strip():
        st.warning("Please enter a topic.")
    elif action == "Ask Question" and not question.strip():
        st.warning("Please enter your question.")
    else:
        endpoint = ACTIONS[action]
        payload = {"topic": topic}

        if action == "Ask Question":
            payload["question"] = question

        try:
            with st.spinner("Generating response..."):
                response = requests.post(f"{API_BASE_URL}{endpoint}", json=payload, timeout=60)

            if response.status_code == 200:
                data = response.json()
                st.subheader("Result")
                st.write(data["result"])
            else:
                st.error(response.json().get("detail", "Something went wrong."))

        except requests.exceptions.ConnectionError:
            st.error("Could not connect to FastAPI backend. Please start the backend server first.")
        except requests.exceptions.Timeout:
            st.error("The request took too long. Please try again.")
        except Exception as error:
            st.error(f"Unexpected error: {error}")