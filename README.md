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
    style E fill:#dcfce7,stroke:#16a34a,color:#145