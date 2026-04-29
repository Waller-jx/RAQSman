from fastapi import FastAPI
from pydantic import BaseModel
from agent.agent import build

app = FastAPI()
agent = build()

class Req(BaseModel):
    q: str

@app.post("/ask")
def ask(r: Req):
    return {"answer": agent.run(r.q)}
