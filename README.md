# AI Learning Assistant

An AI-powered learning assistant that helps students understand and study any topic using FastAPI, Streamlit, Groq API, and a Llama model.

## Features

- Generate simple explanations
- Generate concise study notes
- Generate short summaries
- Generate 10 multiple-choice quiz questions with answers
- Generate key points for quick revision
- Ask follow-up questions about a topic

## Tech Stack

- Backend: FastAPI
- Frontend: Streamlit
- LLM Provider: Groq API
- Model: Llama 3.3 70B Versatile
- Environment Variables: python-dotenv

## Project Structure

```text
AI Learning Assistant
├── backend
│   └── app
│       ├── main.py
│       ├── models
│       │   └── learning_models.py
│       ├── routers
│       │   └── learning_router.py
│       ├── services
│       │   ├── groq_service.py
│       │   └── learning_service.py
│       └── utils
│           └── config.py
├── frontend
│   └── app.py
├── .env
├── .env.example
├── requirements.txt
└── README.md