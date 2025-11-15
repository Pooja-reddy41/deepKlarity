# Backend - AI Wiki Quiz Generator

## Setup
1. Create virtualenv and install dependencies:
   ```
   python -m venv venv
   source venv/bin/activate  # Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

2. Copy `.env.example` to `.env` and set GEMINI_API_KEY and DATABASE_URL.

3. Implement the LLM call in `llm_quiz_generator.generate_quiz_via_llm` using your LangChain + Gemini setup.

4. Run the FastAPI server:
   ```
   uvicorn main:app --reload --port 8000
   ```

Endpoints:
- POST /generate_quiz  { "url": "<wikipedia url>" }
- GET  /history
- GET  /quiz/{id}
