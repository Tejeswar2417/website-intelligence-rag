from evaluation.evaluate_rag import evaluate_retrieval, TEST_CASES
import time
from monitoring.logger import log_query
from fastapi import FastAPI, HTTPException
from datetime import datetime
from pydantic import BaseModel, HttpUrl

from backend.services.scraper import scrape_website
from backend.services.rag_pipeline import WebsiteRAG

app = FastAPI(
    title="Website Intelligence RAG",
    description="Enterprise AI-powered Website Intelligence Platform",
    version="1.0.0"
)

# Create one RAG instance
rag = WebsiteRAG()


class ScrapeRequest(BaseModel):
    url: HttpUrl



class AskRequest(BaseModel):
    question: str
    top_k: int = 3
    history: list[dict] = []


class CompareRequest(BaseModel):
    website_a: str
    website_b: str



@app.get("/")
def home():
    return {
        "message": "Website Intelligence RAG API is running!",
        "status": "healthy",
        "timestamp": datetime.now().isoformat()
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "backend"
    }


@app.post("/scrape")
def scrape_url(request: ScrapeRequest):
    result = scrape_website(str(request.url))
    return result


@app.post("/ingest")
def ingest_website(request: ScrapeRequest):
    result = rag.ingest_website(str(request.url))

    if result["status"] == "error":
        raise HTTPException(status_code=400, detail=result["message"])

    return result



@app.post("/ask")
def ask_question(request: AskRequest):

    start_time = time.perf_counter()

    try:
        if not request.question.strip():
            raise HTTPException(
                status_code=400,
                detail="Question cannot be empty"
            )

        results = rag.retrieve(
            request.question,
            top_k=request.top_k
        )

        if not results:
            raise HTTPException(
                status_code=400,
                detail="No website content found. Please ingest a website first."
            )

        answer = rag.generate_answer(
    request.question,
    results,
    history=request.history
)
        response_time = time.perf_counter() - start_time

        log_query(
            request.question,
            response_time,
            "success"
        )

        return {
            "question": request.question,
            "websites": rag.websites,
            "answer": answer,
            "sources": results,
            "response_time": round(response_time, 2)
        }

    except HTTPException:
        response_time = time.perf_counter() - start_time

        log_query(
            request.question,
            response_time,
            "failed"
        )
        raise


    except Exception:
        response_time = time.perf_counter() - start_time

        log_query(
            request.question,
            response_time,
            "error"
        )
        raise
@app.post("/evaluate")
def run_evaluation():

    if rag.vector_store.index.ntotal == 0:
        raise HTTPException(
            status_code=400,
            detail="Please index a website before running evaluation."
        )

    try:
        results = evaluate_retrieval(
            rag.vector_store,
            TEST_CASES,
            top_k=3
        )

        return {
            "status": "success",
            "metrics": results
        }

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )

@app.post("/compare")
def compare_websites(request: CompareRequest):

    if request.website_a == request.website_b:
        raise HTTPException(
            status_code=400,
            detail="Please select two different websites."
        )

    if request.website_a not in [site["url"] for site in rag.websites]:
        raise HTTPException(
            status_code=404,
            detail="Website A is not indexed."
        )

    if request.website_b not in [site["url"] for site in rag.websites]:
        raise HTTPException(
            status_code=404,
            detail="Website B is not indexed."
        )

    result = rag.compare_websites(
        request.website_a,
        request.website_b
    )

    if "error" in result:
        raise HTTPException(
            status_code=500,
            detail=result["error"]
        )

    return result
