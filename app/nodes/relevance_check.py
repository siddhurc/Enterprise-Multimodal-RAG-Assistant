def relevance_check(state):

    docs = state["retrieved_docs"]

    if len(docs) == 0:
        return {
            "is_relevant": False
        }

    best_score = docs[0][1]

    THRESHOLD = 0.75

    return {
        "is_relevant": best_score < THRESHOLD
    }