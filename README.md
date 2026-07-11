# EduBoost RAG — AI Learning Assistant

This project is a **Retrieval-Augmented Generation (RAG) system** designed to support students by providing personalized, context-aware learning assistance.

It was developed as part of an academic project focused on building an intelligent e-learning platform.

---

# Overview

The system allows users to:

* Ask questions based on course documents
* Generate summaries and quizzes
* Receive personalized recommendations
* Estimate their learning level

It acts as a **smart tutoring assistant** powered by LLMs and semantic search.

---

# Tech Stack

* FastAPI (backend)
* LlamaIndex (RAG orchestration)
* ChromaDB (vector database)
* Ollama (local embeddings - nomic-embed-text)
* Groq (LLM inference - llama-3.1-8b-instant)

---

# Features

* Context-aware Q&A from documents
* Automatic summarization
* Quiz generation
* Personalized recommendations
* Level estimation

---

# API Endpoints

* `/ask` — Ask questions based on ingested documents
* `/ai/summary` — Generate summaries
* `/ai/quiz` — Generate quizzes
* `/ai/level` — Estimate student level
* `/ai/recommend` — Suggest learning improvements
* `/upload` / `/ingest` — Add new documents

---

# Document Ingestion

Supports:

* PDF
* DOCX
* PPTX
* TXT

Includes incremental indexing to preserve existing data when adding new files.

---

# Testing Approach

The system was tested using **structured mock data** simulating:

* Student profiles
* Course content
* Learning performance

This approach allowed validation of personalization and AI behavior independently.

---


# Author

Developed by [Your Name]
Software Engineering Student

---

# Future Improvements

* Integration with a full frontend/backend system
* Real user data
* Enhanced UI for chat interaction
