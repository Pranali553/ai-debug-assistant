# main.py

from fastapi import FastAPI
from pydantic import BaseModel
from transformers import pipeline
from service import DebugService
from history_store import get_history



app = FastAPI()

@app.get("/")
def home():
    return {"message": "AI Debug Assistant running"}

@app.get("/history")
def history():
    return get_history()

# ✅ lightweight model (stable)
generator = pipeline(
    "text-generation",
    model="google/flan-t5-small"
)

service = DebugService(generator)

class ErrorInput(BaseModel):
    error: str

@app.get("/")
def home():
    return {"message": "AI Debug Assistant running"}

@app.post("/analyze")
def analyze_error(input: ErrorInput):

    result = service.analyze(input.error)

    return {
    "root_cause": result["root_cause"],
    "explanation": result["explanation"],
    "fix": result["fix"],
    "source": result["source"]
}
   