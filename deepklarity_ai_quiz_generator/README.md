# DeepKlarity - AI Wiki Quiz Generator

This repository contains a ready scaffold for the DeepKlarity assignment: an AI-powered Wikipedia quiz generator.

## Contents
- backend/: FastAPI backend (scraper, LLM integration placeholder, DB models)
- frontend/: React + Vite + Tailwind UI (Generate Quiz, History, Quiz display)
- sample_data/: example URLs and a mock output JSON
- README files in backend/frontend with setup instructions

## Notes
- The LLM call (Gemini via LangChain) is left as a placeholder in backend/llm_quiz_generator.py — you must insert your API integration and API key.
- By default the backend uses SQLite (quiz_history.db). Set DATABASE_URL to use Postgres/MySQL.

## To create and run the full project:
1. Setup backend (see backend/README.md).
2. Setup frontend (see frontend/README.md).
3. Start backend on port 8000, then run frontend dev server.

Good luck — tell me if you want me to implement the Gemini LangChain call exactly (provide langchain package version and model).
