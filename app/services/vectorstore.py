from dotenv import load_dotenv
from langchain_chroma import Chroma
from langchain_google_genai import GoogleGenerativeAIEmbeddings
import os

print("Current directory:", os.getcwd())
print("Chroma exists:", os.path.exists("./chroma_db"))

load_dotenv()

embeddings = GoogleGenerativeAIEmbeddings(
    model="models/gemini-embedding-001"
)

vectorstore = Chroma(
    persist_directory="./chroma_db",
    embedding_function=embeddings,
)

print("Current directory:", os.getcwd())
print("Chroma exists:", os.path.exists("./chroma_db"))