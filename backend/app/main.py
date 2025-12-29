import sys
from fastapi import FastAPI, Request, HTTPException, status
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from starlette.middleware.sessions import SessionMiddleware
from fastapi.responses import RedirectResponse
import os
from dotenv import load_dotenv
import secrets
import base64
import httpx

# Load .env (local dev)
load_dotenv()

ALLOW_ORIGINS = os.getenv("ALLOW_ORIGINS", "http://localhost:5173")
GITHUB_CLIENT_ID = os.getenv("GITHUB_CLIENT_ID")
GITHUB_CLIENT_SECRET = os.getenv("GITHUB_CLIENT_SECRET")
GITHUB_REDIRECT_URI = os.getenv("GITHUB_REDIRECT_URI", "http://localhost:8000/auth/github/callback")
FRONTEND_URL = os.getenv("FRONTEND_URL", "http://localhost:5173")

SESSION_SECRET = os.getenv("SESSION_SECRET", "change-me")

app = FastAPI(title="SuccessFriends Backend")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[ALLOW_ORIGINS],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Simple server-side sessions (for demo/MVP). Use a proper session store in production.
app.add_middleware(SessionMiddleware, secret_key=SESSION_SECRET)


class GenerateRequest(BaseModel):
    prompt: str
    options: dict | None = None


class GenerateResponse(BaseModel):
    prompt: str
    message: str


@app.get("/health")
async def health():
    return {"status": "ok"}


@app.post("/api/generate", response_model=GenerateResponse)
async def generate(req: GenerateRequest):
    """Placeholder generate endpoint. We'll wire OpenAI next."""
    # TODO: call OpenAI with req.prompt and req.options
    return GenerateResponse(prompt=req.prompt, message="Placeholder response from FastAPI backend")


# --- GitHub OAuth flow & push support ---
@app.get("/auth/github/login")
async def github_login(request: Request):
    """Start OAuth by redirecting the user to GitHub's authorize URL."""
    if not GITHUB_CLIENT_ID:
        raise HTTPException(status_code=500, detail="GitHub OAuth not configured on server")
    state = secrets.token_urlsafe(16)
    request.session["oauth_state"] = state
    authorize_url = (
        f"https://github.com/login/oauth/authorize?client_id={GITHUB_CLIENT_ID}"
        f"&redirect_uri={GITHUB_REDIRECT_URI}&state={state}&scope=repo"
    )
    return RedirectResponse(authorize_url)


@app.get("/auth/github/callback")
async def github_callback(request: Request, code: str | None = None, state: str | None = None):
    """Handle GitHub callback and exchange code for an access token."""
    if not code:
        raise HTTPException(status_code=400, detail="Missing code in callback")
    saved_state = request.session.get("oauth_state")
    if not state or state != saved_state:
        raise HTTPException(status_code=400, detail="Invalid OAuth state")

    async with httpx.AsyncClient() as client:
        token_url = "https://github.com/login/oauth/access_token"
        payload = {
            "client_id": GITHUB_CLIENT_ID,
            "client_secret": GITHUB_CLIENT_SECRET,
            "code": code,
            "redirect_uri": GITHUB_REDIRECT_URI,
        }
        headers = {"Accept": "application/json"}
        resp = await client.post(token_url, data=payload, headers=headers, timeout=10.0)
        if resp.status_code != 200:
            raise HTTPException(status_code=502, detail="Failed to exchange code for token")
        token_data = resp.json()
        access_token = token_data.get("access_token")
        if not access_token:
            raise HTTPException(status_code=502, detail="No access token returned from GitHub")

    # Store token in server-side session
    request.session["github_token"] = access_token

    # Redirect back to frontend
    return RedirectResponse(f"{FRONTEND_URL}/?github=connected")


class GitHubFile(BaseModel):
    path: str
    content: str


class GitHubPushRequest(BaseModel):
    owner: str
    repo: str
    branch: str | None = "main"
    commit_message: str = "Add generated files"
    files: list[GitHubFile]


class GitHubPushResponse(BaseModel):
    pushed: list[str]


@app.post("/api/github-push", response_model=GitHubPushResponse)
async def github_push(request: Request, body: GitHubPushRequest):
    """Push files to the authenticated user's GitHub repository using the Contents API.
    For each file in `body.files`, we PUT to /repos/{owner}/{repo}/contents/{path}.
    """
    token = request.session.get("github_token")
    if not token:
        raise HTTPException(status_code=401, detail="Not authenticated with GitHub")

    headers = {"Authorization": f"token {token}", "Accept": "application/vnd.github+json"}
    pushed = []
    async with httpx.AsyncClient() as client:
        for file in body.files:
            get_url = f"https://api.github.com/repos/{body.owner}/{body.repo}/contents/{file.path}"
            # Check if file exists to obtain sha
            r_get = await client.get(get_url, headers=headers, params={"ref": body.branch})
            sha = None
            if r_get.status_code == 200:
                sha = r_get.json().get("sha")

            content_b64 = base64.b64encode(file.content.encode()).decode()
            payload = {"message": body.commit_message, "content": content_b64, "branch": body.branch}
            if sha:
                payload["sha"] = sha

            r_put = await client.put(get_url, headers=headers, json=payload)
            if r_put.status_code not in (200, 201):
                raise HTTPException(status_code=502, detail=f"GitHub API error: {r_put.status_code} {r_put.text}")
            pushed.append(file.path)

    return GitHubPushResponse(pushed=pushed)


@app.get("/auth/github/status")
async def github_status(request: Request):
    token = request.session.get("github_token")
    if not token:
        return {"connected": False}
    async with httpx.AsyncClient() as client:
        r = await client.get("https://api.github.com/user", headers={"Authorization": f"token {token}"})
        if r.status_code != 200:
            return {"connected": False}
        data = r.json()
        return {"connected": True, "login": data.get("login")}

