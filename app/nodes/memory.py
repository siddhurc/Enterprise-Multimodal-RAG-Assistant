from langchain_core.messages import HumanMessage

def memory_node(state):

    history = state.get(
        "chat_history",
        []
    )

    history.append(
        HumanMessage(
            content=state["question"]
        )
    )

    return {
        "chat_history": history
    }