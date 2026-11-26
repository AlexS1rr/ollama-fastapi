from fastapi import FastAPI
from pydantic import BaseModel
import requests

app = FastAPI()

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "qwen2.5:3b"

class Question(BaseModel):
    prompt: str

@app.post("/ask")
def ask(question: Question):
    data = {
    "model": MODEL,
    "prompt": question.prompt,
    "stream": False
    }

    response = requests.post(OLLAMA_URL, json=data)
    result = response.json()

    if "error" in result:
        return {"error": result["error"]}

    return {"answer": result["response"]}



