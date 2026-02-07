from fastapi import APIRouter
from ai.deepseek import ask_deepseek
import os
from dotenv import load_dotenv

# .env file load
load_dotenv()

# API key read
DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY")

router = APIRouter()

@router.post("/chat")
def chat(question: str):
    answer = ask_deepseek(question)
    return {"answer": answer}
