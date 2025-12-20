from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from llm_client import ask_llm

app = FastAPI()

# Allow React to talk to Python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def health():
    return {"status": "Backend running mission 0 is complete"}

@app.post("/chat")
def chats(payload: dict):
    user_message = payload["message"]
    reply = ask_llm(user_message)
    return {"reply": reply}