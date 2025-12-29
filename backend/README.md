# SuccessFriends — Backend (FastAPI)

Quick start (local):

**Requires Python 3.12.x** (pydantic-core does not yet support Python 3.13). Use your system package manager, pyenv, or download the installer for Python 3.12.

1. python3.12 -m venv .venv
2. .\.venv\Scripts\activate
3. python -m pip install --upgrade pip
4. pip install -r requirements.txt
5. copy `.env.example` to `.env` and add `OPENAI_API_KEY`
6. uvicorn app.main:app --reload --port 8000

If you currently have Python 3.13 as your default, install Python 3.12 and create the virtual environment with the `python3.12` executable (or use pyenv: `pyenv install 3.12.x && pyenv local 3.12.x`).
Endpoints:

- GET /health - basic health check
- POST /api/generate - generate content (placeholder; OpenAI to be wired next)

GitHub OAuth & Push support

- GET /auth/github/login - redirect to GitHub to start OAuth
- GET /auth/github/callback - OAuth callback that stores access token in server session
- GET /auth/github/status - check connection status
- POST /api/github-push - push generated files to a GitHub repo (requires OAuth)

Setup notes

- Register an OAuth App in GitHub: https://github.com/settings/developers
  - Set the Authorization callback URL to `http://localhost:8000/auth/github/callback`
  - Add the `GITHUB_CLIENT_ID` and `GITHUB_CLIENT_SECRET` to your `.env`
- Set `SESSION_SECRET` in your `.env` to a strong secret to protect server-side sessions
- After running the server and visiting `/auth/github/login`, you'll be redirected to GitHub to authorize; the callback stores the token and redirects to the frontend.

Security note: This is an MVP implementation using server-side sessions stored in memory. For production, use a persistent session store, HTTPS, proper CSRF protections, and validate inputs thoroughly.
