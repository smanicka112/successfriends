# SuccessFriends — Frontend

This is the React + Vite frontend for SuccessFriends.

Quick start:

1. cd frontend
2. npm install
3. npm run dev

The frontend expects an API at `/api/generate` for the MVP (we'll scaffold the FastAPI backend next).

GitHub OAuth

- The backend exposes `/auth/github/login` and `/auth/github/status` for OAuth flows and connection status. The frontend will redirect the browser to `/auth/github/login` to start the OAuth flow, and then can call `/api/github-push` (with credentials included) to push generated content to a repository.
