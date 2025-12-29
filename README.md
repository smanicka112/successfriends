# SuccessFriends

Web app to help people achieve fitness goals using OpenAI-powered generation.

## Stack

- Frontend: React + Vite (JavaScript)
- Backend: Python + FastAPI

## Quick start (frontend)

cd frontend
npm install
npm run dev

## Quick start (backend)

cd backend
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env

# then run:

uvicorn app.main:app --reload --port 8000

I'll scaffold the FastAPI backend next and wire up `/api/generate` to call OpenAI securely.
