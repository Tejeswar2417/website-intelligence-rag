
def evaluate_retrieval(vector_store, test_cases, top_k=3):

    precision_scores = []
    reciprocal_ranks = []
    evaluation_results = []

    for test in test_cases:
        question = test["question"]
        expected_keyword = test["expected_keyword"].lower()

        from backend.services.embedder import generate_embeddings

        query_embedding = generate_embeddings([question])

        results = vector_store.search(
            query_embedding,
            top_k=top_k
        )

        relevant_count = 0
        reciprocal_rank = 0
        retrieved_results = []

        for rank, result in enumerate(results, start=1):
            content = result["content"].lower()
            is_relevant = expected_keyword in content

            if is_relevant:
                relevant_count += 1

                if reciprocal_rank == 0:
                    reciprocal_rank = 1 / rank

            retrieved_results.append({
                "rank": rank,
                "relevant": is_relevant,
                "score": round(result["score"], 3),
                "content": result["content"][:200]
            })

        precision = relevant_count / top_k

        precision_scores.append(precision)
        reciprocal_ranks.append(reciprocal_rank)

        evaluation_results.append({
            "question": question,
            "precision": round(precision, 2),
            "reciprocal_rank": round(reciprocal_rank, 2),
            "results": retrieved_results
        })

    precision_at_k = sum(precision_scores) / len(precision_scores)
    mrr = sum(reciprocal_ranks) / len(reciprocal_ranks)

    return {
        "precision_at_k": round(precision_at_k, 2),
        "mrr": round(mrr, 2),
        "total_questions": len(test_cases),
        "evaluations": evaluation_results
    }


TEST_CASES = [
    {
        "question": "What is Python?",
        "expected_keyword": "programming language"
    },
    {
        "question": "What is Python used for?",
        "expected_keyword": "software development"
    },
    {
        "question": "Who maintains Python?",
        "expected_keyword": "python software foundation"
    }
]


if __name__ == "__main__":
    from backend.services.rag_pipeline import WebsiteRAG

    test_rag = WebsiteRAG()

    result = test_rag.ingest_website(
        "https://www.python.org/about/"
    )

    print("\nWebsite ingestion:", result)

    if result["status"] == "success":
        metrics = evaluate_retrieval(
            test_rag.vector_store,
            TEST_CASES,
            top_k=3
        )

        print("\n========== RAG EVALUATION ==========")
        print("Precision@3:", metrics["precision_at_k"])
        print("MRR:", metrics["mrr"])
