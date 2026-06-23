# # app/ingest.py

# app/ingest.py

from pathlib import Path

from dotenv import load_dotenv

from langchain_chroma import Chroma
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from app.loaders.image_loader import extract_text
from langchain_core.documents import Document

from app.loaders.pdf_loader import load_pdf

load_dotenv()

# --------------------------------------------------
# Embeddings
# --------------------------------------------------

embeddings = GoogleGenerativeAIEmbeddings(
    model="models/gemini-embedding-001"
)

# --------------------------------------------------
# Text Splitter
# --------------------------------------------------

splitter = RecursiveCharacterTextSplitter(
    chunk_size=300,
    chunk_overlap=100
)

all_chunks = []

# --------------------------------------------------
# Load PDFs
# --------------------------------------------------

for file in Path("data/pdfs").glob("*.pdf"):

    print(f"\nProcessing: {file.name}")

    documents = load_pdf(str(file))

    # --------------------------------------------------
    # Add custom metadata
    # --------------------------------------------------

    for doc in documents:

        doc.metadata["source"] = file.name

        if file.name == "employee_handbook.pdf":
            doc.metadata["department"] = "hr"

        elif file.name == "engineering_runbook.pdf":
            doc.metadata["department"] = "engineering"

        elif file.name == "finance_policy.pdf":
            doc.metadata["department"] = "finance"

    # --------------------------------------------------
    # Chunk documents
    # --------------------------------------------------

    chunks = splitter.split_documents(documents)

    all_chunks.extend(chunks)



# -------------------------------------
# OCR Image Ingestion
# -------------------------------------

for image_file in Path("data/images").glob("*"):

    text = extract_text(image_file)

    doc = Document(
        page_content=text,
        metadata={
    "source": image_file.name,
    "department": "operations",
    "type": "image",
    "modality": "ocr"
}
    )

    chunks = splitter.split_documents([doc])

    all_chunks.extend(chunks)


# --------------------------------------------------
# Verify chunks
# --------------------------------------------------

print("\n----- CHUNKS -----\n")

for chunk in all_chunks:

    print(chunk.metadata)

    print(
        chunk.page_content[:100]
        .replace("\n", " ")
    )

    print("------------")

# --------------------------------------------------
# Create Vector Store
# --------------------------------------------------

vectorstore = Chroma.from_documents(
    documents=all_chunks,
    embedding=embeddings,
    persist_directory="./chroma_db"
)

print(f"\nNumber of chunks: {len(all_chunks)}")
print("Documents indexed successfully")


















































# from pathlib import Path
# from dotenv import load_dotenv
# from langchain_chroma import Chroma
# from langchain_google_genai import GoogleGenerativeAIEmbeddings
# from langchain_core.documents import Document
# from langchain_text_splitters import RecursiveCharacterTextSplitter

# from loaders.pdf_loader import load_pdf

# load_dotenv()

# embeddings = GoogleGenerativeAIEmbeddings(
#     model="models/gemini-embedding-001"
# )

# with open("data/employee_handbook.txt", "r") as f:
#     text = f.read()


# splitter = RecursiveCharacterTextSplitter(
#     chunk_size=300,
#     chunk_overlap=100
# )

# all_chunks = []

# for file in Path("data/pdfs").glob("*.pdf"):
#     documents = load_pdf(file)

#     if file.name == "employee_handbook.pdf":
#         metadata = {
#             "source": file.name,
#             "department": "hr"
#         }

#     elif file.name == "engineering_runbook.pdf":
#         metadata = {
#             "source": file.name,
#             "department": "engineering"
#         }

#     elif file.name == "finance_policy.pdf":
#         metadata = {
#             "source": file.name,
#             "department": "finance"
#         }

#     # chunks = splitter.create_documents(
#     #     [text],
#     #     metadatas=[metadata]
#     # )
#     chunks = splitter.split_documents(documents)

#     all_chunks.extend(chunks)

# # for file in Path("data").glob("*.txt"):

# #     with open(file, "r", encoding="utf-8") as f:
# #         text = f.read()
# #         print(f)

# #     chunks = splitter.create_documents(
# #         [text],
# #         metadatas=[
# #             {
# #                 "source": file.name
# #             }
# #         ]
# #     )

# #     all_chunks.extend(chunks)

# # print("----- CHUNKS -----")

# # for chunk in all_chunks:
# #     print(chunk.metadata)
# #     print(chunk.page_content[:100])
# #     print("------------")

# print("----- CHUNKS -----")
# for chunk in all_chunks:
#     print(chunk.metadata)

# # chunks = splitter.create_documents(
# #     [text],
# #     metadatas=[{"source": "employee_handbook"}]
# # )

# # docs = [
# #     Document(
# #         page_content=text,
# #         metadata={"source": "employee_handbook"}
# #     )
# # ]

# vectorstore = Chroma.from_documents(
#     documents=all_chunks,
#     embedding=embeddings,
#     persist_directory="./chroma_db"
# )

# print(f"Number of chunks: {len(all_chunks)}")
# print("Documents indexed successfully")