# # app/query.py



from app.graph.workflow import graph

history = []

while True:

    question = input("\nYou: ")

    if question.lower() == "exit":
        break

    result = graph.invoke({
        "question": question,
        "user_department": "operations",
        "chat_history": history
    })

    print("\nAssistant:")
    print(result["answer"])

    print("\nSources:")
    for citation in result["citations"]:
        print(citation)

    history = result["chat_history"]




# from dotenv import load_dotenv

# from langchain_chroma import Chroma

# from langchain_google_genai import (
#     GoogleGenerativeAIEmbeddings,
#     ChatGoogleGenerativeAI,
# )

# load_dotenv()

# embeddings = GoogleGenerativeAIEmbeddings(
#     model="models/gemini-embedding-001"
# )

# vectorstore = Chroma(
#     persist_directory="./chroma_db",
#     embedding_function=embeddings,
# )

# retriever = vectorstore.as_retriever(
#     search_kwargs={"k": 2}
# )

# question = "Any info about incident tracker?"

# # docs = retriever.invoke(question)
# docs_with_scores = vectorstore.similarity_search_with_score(
#     question,
#     k=2 #this is the contenxt noice so 2 means w ill return 2 chunks of the document which are most relevant to the question
#     ,filter={
#         "department": "engineering"
#     }
# )

# print("\nRetrieved Chunks:\n")

# context = ""
# for doc, score in docs_with_scores:
#     context += f"""
# Source: {doc.metadata['source']}

# Content:
# {doc.page_content}

# ---
# """
#     print("----------")


# llm = ChatGoogleGenerativeAI(
#     model="gemini-3.1-flash-lite"
# )

# prompt = f"""
# You are a company knowledge assistant.

# Answer ONLY using the provided context.

# At the end provide the source document names used.

# Context:

# {context}

# Question:
# {question}
# """

# if len(docs_with_scores) == 0:
#     print("No documents found for current user permissions.")
#     exit()

# print("Calling Gemini...")

# response = llm.invoke(prompt)

# print("\nAnswer:\n")
# print(response.content)