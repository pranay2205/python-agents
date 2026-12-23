from fastapi import FastAPI,Header
from pydantic import BaseModel
from agents.agent import reply_to

app = FastAPI()

class ChatRequest(BaseModel):
    message: str

@app.post("/api/chat")
def chat(request: ChatRequest, session_id: str = Header(..., alias="X-Session-ID")):
    return {"reply": reply_to(request.message,session_id)}

