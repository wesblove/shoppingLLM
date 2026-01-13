from pathlib import Path
from fastapi import FastAPI
from pydantic import BaseModel

# If you use a .env file for OPENAI_API_KEY, this makes sure it's loaded
from dotenv import load_dotenv
load_dotenv()

from src.LLMassistant import LLMAssistant

app = FastAPI(title="Shopping Route Optimization API", version="1.0.0")

# Point to your existing storeMap.json (repo_root/data/storeMap.json)
REPO_ROOT = Path(__file__).resolve().parent.parent
JSON_PATH = REPO_ROOT / "data" / "storeMap.json"

assistant = LLMAssistant(debug=False)  # keep your current behavior


class RouteRequest(BaseModel):
    user_text: str


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/route")
def route(req: RouteRequest):
    summary = assistant.run_session(req.user_text)
    return {"summary": summary}
