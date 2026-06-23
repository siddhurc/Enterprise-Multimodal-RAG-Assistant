from fastapi import FastAPI
from pydantic import BaseModel

from app.graph.workflow import graph

app = FastAPI()


class AskRequest(BaseModel):
    question: str
    department: str


@app.post("/ask")
def ask(request: AskRequest):

    result = graph.invoke(
        {
            "question": request.question,
            "user_department": request.department,
            "chat_history": []
        }
    )

    return {
    "answer": result["answer"],
    "citations": result.get("citations", [])
}