from urllib import response
from langchain_core.messages import AIMessage
from app.graph import state
from app.services.llm import llm

def generate_answer(state):

    context = ""

    for doc, score in state["retrieved_docs"]:
        context += f"""
Source: {doc.metadata['source']}

Content:
{doc.page_content}

---
"""
        
    history_text = ""

    for msg in state.get(
        "chat_history",
        []
    ):

        content = msg.content

        if isinstance(content, list):

            for item in content:

                if isinstance(item, dict):

                    history_text += item.get(
                        "text",
                        ""
                    )

        else:

            history_text += str(content)

        history_text += "\n"

    prompt = f"""
You are a company knowledge assistant.

Conversation History:

{history_text}

Context:

{context}

Question:

{state["question"]}
"""

    response = llm.invoke(prompt)

    history = state.get(
    "chat_history",
    []
)

    history.append(
        AIMessage(
            content=response.content
    )
)

    return {
        "context": context,
        "answer": response.content,
        "chat_history": history
    }