from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from ai_troubleshooter.diagnose import diagnose
from ai_troubleshooter.logic.decision import decide

app = FastAPI(title="AI Troubleshooter API", version="0.1.0")

# CORS so Vite (5173) can call the API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
    allow_credentials=False,
)

class TextIn(BaseModel):
    text: str

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/diagnose")
def diagnose_endpoint(payload: TextIn):
    return diagnose(payload.text)

@app.post("/decide")
def decide_endpoint(payload: TextIn):
    return decide(payload.text)
