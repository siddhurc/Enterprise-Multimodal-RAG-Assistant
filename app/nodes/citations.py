def build_citations(state):

    citations = []

    for doc, score in state["retrieved_docs"]:

        source = doc.metadata.get("source")

        doc_type = doc.metadata.get(
            "type",
            "pdf"
        )

        if doc_type == "image":

            citations.append(
                f"{source} (Image)"
            )

        else:

            page = doc.metadata.get(
                "page",
                0
            )

            citations.append(
                f"{source} (Page {page + 1})"
            )

    return {
        "citations": list(set(citations))
    }