import os
from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(title="CuraNest FAQ Assistant", version="0.1.0")

class Question(BaseModel):
    question: str = Field(min_length=3, max_length=500)

@app.get("/health")
def health():
    return {"status": "ok", "service": "curanest-faq"}

@app.post("/assistant/ask")
def ask(payload: Question):
    # Safe demo response. Add curated, clinic-approved public FAQ content before production.
    return {
        "answer": "Thank you for your question. Please contact CuraNest directly for accurate service information. This assistant does not provide diagnosis, treatment or medication advice.",
        "question_received": True
    }
