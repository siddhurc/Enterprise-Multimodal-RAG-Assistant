# Enterprise Multimodal RAG Assistant

## Overview

Enterprise Multimodal RAG Assistant is a production-oriented Retrieval-Augmented Generation (RAG) system built using LangGraph, LangChain, Gemini, ChromaDB, FastAPI, Docker, and OCR.

The system ingests company knowledge from multiple data sources, including PDFs and images, and provides secure, context-aware answers while enforcing Role-Based Access Control (RBAC).

Unlike simple "Chat with PDF" applications, this project demonstrates enterprise-grade AI engineering concepts such as:

* Multimodal document ingestion
* OCR-based image understanding
* Retrieval-Augmented Generation (RAG)
* LangGraph workflow orchestration
* Role-Based Access Control (RBAC)
* Conversational memory
* Source citations
* FastAPI deployment
* Docker containerization

---

## Features

### Multimodal Knowledge Ingestion

* PDF document ingestion
* OCR extraction from images using Tesseract
* Automatic chunking and embedding generation

### Retrieval-Augmented Generation (RAG)

* Gemini Embeddings
* ChromaDB vector database
* Semantic search retrieval

### Enterprise Security

* Role-Based Access Control (RBAC)
* Department-specific document access
* Retrieval filtering before generation

### Conversational AI

* Session-based memory
* Multi-turn conversations
* Context-aware responses

### Hallucination Reduction

* Relevance validation node
* Context grounding
* Retrieval-first architecture

### Explainability

* Source citations
* PDF page references
* Image references

### Deployment

* FastAPI REST API
* Dockerized deployment
* Swagger/OpenAPI documentation

---

## Technology Stack

| Category         | Technology        |
| ---------------- | ----------------- |
| LLM              | Gemini            |
| Framework        | LangChain         |
| Workflow Engine  | LangGraph         |
| Embeddings       | Gemini Embeddings |
| Vector Database  | ChromaDB          |
| API              | FastAPI           |
| OCR              | Tesseract OCR     |
| Containerization | Docker            |
| Language         | Python            |

---

## API Example

POST /ask

Request

{
"session_id": "user1",
"question": "What is the GPU usage?",
"department": "operations"
}

Response

{
"answer": "GPU 0 usage is 6%. GPU 1 usage is 0%.",
"citations": [
"incident_dashboard.png (Image)"
]
}

---

## Enterprise Concepts Demonstrated

### Retrieval-Augmented Generation (RAG)

The application retrieves relevant document chunks before generating answers, ensuring responses are grounded in enterprise knowledge.

### Role-Based Access Control

Users only retrieve documents belonging to their authorized department.

Example:

* HR → Employee Handbook
* Engineering → Runbooks
* Finance → Finance Policies

### OCR-Based Multimodal Retrieval

The system extracts text from images and stores them in the same vector database used for PDFs.

### Conversational Memory

Session-based memory allows users to ask follow-up questions without repeating context.

### Source Attribution

Every answer includes references to the originating document or image.

---

## Future Enhancements

* RAGAS Evaluation
* Hybrid Search (BM25 + Vector Search)
* Redis Session Store
* Streamlit UI
* CI/CD Pipeline
* Cloud Deployment

---

## Author

Siddhartha Choudhary

Master's in Artificial Intelligence & Machine Learning
Humber College

Built as a portfolio project demonstrating enterprise GenAI engineering concepts.





```mermaid
flowchart TD

A[PDF Documents] --> D[Ingestion Pipeline]
B[Images] --> C[OCR Extraction]
C --> D

D --> E[Chunking]
E --> F[Gemini Embeddings]
F --> G[ChromaDB]

H[User Query] --> I[Session Memory]
I --> J[RBAC Filter]
J --> K[Retriever]

G --> K

K --> L[Relevance Check]

L -->|Relevant| M[Gemini LLM]
L -->|Not Relevant| N[No Answer]

M --> O[Build Citations]
O --> P[FastAPI Response]

N --> P

P --> Q[Dockerized API]
```
