import logging
import os

os.makedirs("logs", exist_ok=True)

logging.basicConfig(
    filename="logs/rag_monitoring.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger("RAG_Monitoring")


def log_query(question, response_time, status):

    logger.info(
        f"Question: {question} | "
        f"Response Time: {response_time:.2f}s | "
        f"Status: {status}"
    )