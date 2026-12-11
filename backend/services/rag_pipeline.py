
import httpx

from backend.services.scraper import scrape_website
from backend.services.chunker import chunk_text
from backend.services.embedder import generate_embeddings
from backend.services.vector_store import VectorStore


class WebsiteRAG:

    def __init__(self):
        self.vector_store = VectorStore()
        self.websites = []

    def ingest_website(self, url: str):

        scraped_data = scrape_website(url)

        if scraped_data["status"] != "success":
            return scraped_data

        content = scraped_data["content"]

        if not content.strip():
            return {
                "status": "error",
                "message": "No readable content found."
            }

        chunks = chunk_text(content)

        if not chunks:
            return {
                "status": "error",
                "message": "Could not create text chunks."
            }

        embeddings = generate_embeddings(chunks)

        website_url = scraped_data["url"]
        website_title = scraped_data["title"]

        self.vector_store.add_documents(
            chunks,
            embeddings,
            source=website_url,
            title=website_title
        )

        if website_url not in [site["url"] for site in self.websites]:
            self.websites.append({
                "url": website_url,
                "title": website_title,
                "total_chunks": len(chunks)
            })

        return {
            "status": "success",
            "title": website_title,
            "url": website_url,
            "total_chunks": len(chunks),
            "total_websites": len(self.websites),
            "message": "Website successfully indexed!"
        }

    def retrieve(self, question: str, top_k: int = 3):

        if self.vector_store.index.ntotal == 0:
            return []

        question_embedding = generate_embeddings([question])

        return self.vector_store.search(
            question_embedding,
            top_k=top_k
        )



    def generate_answer(
        self,
        question: str,
        results: list,
        history: list = None
    ):

        if not results:
            return (
                "I couldn't find relevant information about this "
                "question in the indexed website."
            )

        # Build evidence from retrieved website chunks
        context_parts = []

        for index, item in enumerate(results, start=1):
            context_parts.append(
                f"""
SOURCE {index}
Website: {item.get('title', 'Website')}
Content:
{item.get('content', '')}
"""
            )

        context = "\n\n".join(context_parts)

        # Conversation history is used only to understand follow-ups
        conversation = ""

        if history:
            recent_history = history[-6:]

            conversation = "\n".join(
                [
                    f"{message['role'].upper()}: {message['content']}"
                    for message in recent_history
                    if message.get("role") in ["user", "assistant"]
                    and message.get("content")
                ]
            )

        prompt = f"""
You are Website Intelligence AI, a website-based RAG assistant.

YOUR PRIMARY RULE:
The retrieved website content is your ONLY source of factual information.

STRICT INSTRUCTIONS:

1. Answer ONLY the current question.
2. Use the provided website content as evidence.
3. Never invent facts or use outside knowledge.
4. Conversation history helps you understand follow-up questions.
   It is NOT a factual source.
5. Do not repeat previous answers unless the user asks you to.
6. If the website content does not contain the answer,
   clearly say:
   "I couldn't find this information in the indexed website."
7. Never contradict yourself.
8. Do not claim something is mentioned on the website
   unless it appears in the provided content.
9. Give a clear, natural and concise answer.
10. Use bullet points only when they improve readability.

PREVIOUS CONVERSATION:
{conversation}

RETRIEVED WEBSITE EVIDENCE:
{context}

CURRENT QUESTION:
{question}

Think carefully:
- Identify what the user is asking.
- Check whether the retrieved evidence supports the answer.
- Remove unsupported claims.
- Answer only what can be verified from the evidence.

FINAL ANSWER:
"""

        try:
            response = httpx.post(
                "http://localhost:11434/api/generate",
                json={
                    "model": "llama3.2:1b",
                    "prompt": prompt,
                    "stream": False,
                    "options": {
                        "num_predict": 220,
                        "temperature": 0.1
                    }
                },
                timeout=300
            )

            response.raise_for_status()

            return response.json()["response"].strip()

        except httpx.RequestError as error:
            return f"Could not connect to Ollama: {error}"

        except (httpx.HTTPStatusError, KeyError, ValueError) as error:
            return f"LLM generation failed: {error}"

    def compare_websites(self, website_a: str, website_b: str):

        query = "website overview purpose features services products and key information"

        query_embedding = generate_embeddings([query])

        all_results = self.vector_store.search(
            query_embedding,
            top_k=self.vector_store.index.ntotal
        )

        results_a = [
            item for item in all_results
            if item["source"] == website_a
        ][:5]

        results_b = [
            item for item in all_results
            if item["source"] == website_b
        ][:5]

        if not results_a or not results_b:
            return {
                "error": "Could not find enough content for both websites."
            }

        context_a = "\n\n".join(
            item["content"] for item in results_a
        )

        context_b = "\n\n".join(
            item["content"] for item in results_b
        )

        prompt = f"""
You are a professional website comparison AI.

Compare the following two websites using ONLY the provided content.

WEBSITE A: {website_a}
{context_a}

WEBSITE B: {website_b}
{context_b}

Provide the comparison in these sections:

1. Overview of both websites
2. Main purpose
3. Key features and services
4. Similarities
5. Important differences
6. Final comparison summary

Be clear, structured and informative.
Do not invent facts or unsupported information.

COMPARISON:
"""

        try:
            response = httpx.post(
                "http://localhost:11434/api/generate",
                json={
                    "model": "llama3.2:1b",
                    "prompt": prompt,
                    "stream": False,
                    "options": {
                        "num_predict": 400,
                        "temperature": 0.2
                    }
                },
                timeout=300
            )

            response.raise_for_status()

            return {
                "comparison": response.json()["response"],
                "website_a": website_a,
                "website_b": website_b,
                "sources": {
                    "website_a": results_a,
                    "website_b": results_b
                }
            }

        except httpx.RequestError as error:
            return {"error": f"Could not connect to Ollama: {error}"}

        except (httpx.HTTPStatusError, KeyError, ValueError) as error:
            return {"error": f"Comparison failed: {error}"}
