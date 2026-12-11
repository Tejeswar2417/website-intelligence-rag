# Website Intelligence AI

An AI-powered Website Intelligence platform that extracts information from a website and enables users to ask questions through a conversational RAG (Retrieval-Augmented Generation) interface.

## Features

- **Website Ingestion:** Extracts content from a given website URL.
- **Text Chunking:** Splits extracted content into smaller chunks for efficient retrieval.
- **Embeddings:** Converts text into vector representations using Sentence Transformers.
- **Vector Search:** Stores and retrieves relevant content using FAISS.
- **Conversational AI:** Answers user questions using locally hosted Llama 3.2 through Ollama.
- **Source-based Answers:** Uses retrieved website content to generate contextual responses.
- **RAG Evaluation:** Measures retrieval performance using Precision@K and Mean Reciprocal Rank (MRR).
- **AI Operations:** Tracks query history, success/failure status, and response latency.
- **REST API:** Provides backend endpoints using FastAPI.
- **Interactive UI:** Provides a Streamlit-based interface.

## Architecture

```text
Website URL
    |
    v
Website Scraper
    |
    v
Text Chunking
    |
    v
Embedding Generation
    |
    v
FAISS Vector Store
    |
    v
User Question
    |
    v
Semantic Retrieval
    |
    v
Ollama (Llama 3.2)
    |
    v
Answer with Sources
```

## Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Backend | FastAPI |
| Frontend | Streamlit |
| LLM | Llama 3.2 (1B) |
| LLM Runtime | Ollama |
| Embeddings | Sentence Transformers |
| Vector Database | FAISS |
| HTTP Client | HTTPX |
| Evaluation | Precision@K, MRR |
| Monitoring | Python Logging |
| Testing | Pytest |

## Project Structure

```text
website-intelligence-rag/
│
├── backend/
│   ├── main.py
│   └── services/
│
├── frontend/
│   └── app.py
│
├── evaluation/
│   └── evaluate_rag.py
│
├── monitoring/
│   ├── logger.py
│   └── dashboard.py
│
├── tests/
│
├── logs/
├── requirements.txt
└── README.md
```

## Local Setup

### 1. Clone the repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd website-intelligence-rag
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment (Windows)

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Install and download the Ollama model

Install Ollama, then run:

```bash
ollama pull llama3.2:1b
```

### 6. Start the backend

```bash
uvicorn backend.main:app --reload
```

Backend API: `http://127.0.0.1:8000`

API documentation: `http://127.0.0.1