# 🌐 Website Intelligence AI

**An AI-powered Website Intelligence Platform built using Retrieval-Augmented Generation (RAG).**

Transform website content into an intelligent knowledge source. Ingest a website, ask questions in natural language, and receive contextual answers grounded in the website's content.

---

## 🚀 Features

- **Website Ingestion:** Extracts content from a website URL.
- **Text Chunking:** Splits extracted content into manageable chunks.
- **Embedding Generation:** Converts text into vector representations using Sentence Transformers.
- **Vector Search:** Stores and retrieves relevant content using FAISS.
- **Conversational AI:** Generates contextual answers using Llama 3.2 through Ollama.
- **Source-based Answers:** Provides relevant retrieved website content as sources.
- **RAG Evaluation:** Measures retrieval quality using Precision@K and Mean Reciprocal Rank (MRR).
- **AI Operations:** Tracks query history, success/failure status, and response latency.
- **REST API:** Exposes backend functionality through FastAPI.
- **Interactive Interface:** Provides a conversational Streamlit application.

---

## 🏗️ Architecture

```mermaid
flowchart TD
    A["Website URL"] --> B["Website Scraper"]
    B --> C["Text Chunking"]
    C --> D["Embedding Generation"]
    D --> E[("FAISS Vector Store")]

    F["User Question"] --> G["Semantic Retrieval"]
    E --> G
    G --> H["Relevant Context"]
    H --> I["Ollama - Llama 3.2"]
    I --> J["Answer with Sources"]

    style A fill:#dbeafe,stroke:#2563eb,color:#1e3a8a
    style E fill:#dcfce7,stroke:#16a34a,color:#14532d
    style I fill:#fef3c7,stroke:#d97706,color:#78350f
    style J fill:#d1fae5,stroke:#059669,color:#064e3b
```

---

## 🛠️ Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Backend Framework | FastAPI |
| Frontend Framework | Streamlit |
| Large Language Model | Llama 3.2 (1B) |
| LLM Runtime | Ollama |
| Embedding Model | Sentence Transformers |
| Vector Store | FAISS |
| HTTP Client | HTTPX |
| Evaluation | Precision@K, MRR |
| Monitoring | Python Logging |
| Testing | Pytest |

---

## 📁 Project Structure

```text
website-intelligence-rag/
├── app/
│   ├── main.py
│   └── pages/
├── backend/
│   ├── main.py
│   └── services/
├── config/
├── evaluation/
│   └── evaluate_rag.py
├── frontend/
│   └── app.py
├── monitoring/
│   ├── logger.py
│   └── dashboard.py
├── tests/
├── architecture.mmd
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
└── README.md
```

---

## ⚙️ Local Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Tejeswar2417/website-intelligence-rag.git
cd website-intelligence-rag
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

### 3. Activate the Environment (Windows)

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Install Ollama and Download the Model

Install Ollama from https://ollama.com/

Download the model:

```bash
ollama pull llama3.2:1b
```

Ensure Ollama is running before starting the application.

### 6. Start the Backend

```bash
uvicorn backend.main:app --reload
```

Backend URL: http://127.0.0.1:8000

API Documentation: http://127.0.0.1:8000/docs

### 7. Start the Frontend

Open another terminal, activate the virtual environment, and run:

```bash
streamlit run frontend/app.py
```

---

## 📊 RAG Evaluation

The evaluation module measures retrieval performance using:

- **Precision@3:** Measures the relevance of retrieved documents among the top three results.
- **Mean Reciprocal Rank (MRR):** Measures the ranking position of the first relevant result.
- **Question-wise Results:** Displays retrieval performance for individual test questions.

A website must be ingested before running evaluation.

---

## 📈 AI Operations & Monitoring

The monitoring module provides visibility into application activity.

Metrics include:

- Total queries
- Successful queries
- Failed queries
- Average response time
- Recent query history

Monitoring logs are stored in:

```text
logs/rag_monitoring.log
```

---

## 🧪 Run Automated Tests

Execute the test suite:

```bash
python -m pytest tests/ -v
```

**Latest local verification: 9 tests passed.**

---

## ☁️ Deployment

The application currently runs locally using FastAPI, Streamlit, and Ollama.

Docker configuration files are included in the repository. AWS cloud deployment is planned as a future enhancement.

---

## 🎯 Project Objective

To demonstrate an end-to-end Retrieval-Augmented Generation application that converts website content into a conversational knowledge base using semantic search and locally hosted Large Language Models.

---

## 👨‍💻 Author

**Tejeswar**

GitHub: https://github.com/Tejeswar2417

Project Repository: https://github.com/Tejeswar2417/website-intelligence-rag