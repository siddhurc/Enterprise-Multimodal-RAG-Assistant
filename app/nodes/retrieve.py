from app.services.vectorstore import vectorstore

def retrieve(state):

    docs_with_scores = vectorstore.similarity_search_with_score(
        state["question"],
        k=5,
        filter=state["retrieval_filter"]
    )

    print("\nQUESTION:", state["question"])
    print("FILTER:", state["retrieval_filter"])

    for doc, score in docs_with_scores:
        print("\nSCORE:", score)
        print(doc.metadata)
        print(doc.page_content[:200])

    return {
        "retrieved_docs": docs_with_scores
    }