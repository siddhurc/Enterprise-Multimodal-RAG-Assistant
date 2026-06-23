
from typing import TypedDict
from langchain_core.messages import BaseMessage

class GraphState(TypedDict):
    question: str
    user_department: str

    retrieval_filter: dict

    retrieved_docs: list

    context: str

    answer: str

    citations: list

    is_relevant: bool

    chat_history: list[BaseMessage]