from fastapi import FastAPI
from pydantic import BaseModel
from agents.orchestrator import run_agent

app = FastAPI()

class Query(BaseModel):
    user_id: str
    query: str

@app.get("/")
def home():
    return {"message": "Career Copilot AI running"}

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/")
def query(q: Query):
    return run_agent(q.query, q.user_id)