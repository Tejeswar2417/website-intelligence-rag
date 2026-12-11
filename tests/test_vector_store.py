import numpy as np

from backend.services.vector_store import VectorStore


def test_add_documents():
    store = VectorStore(dimension=3)

    chunks = ["Python programming", "Java programming"]
    embeddings = np.array([
        [1, 0, 0],
        [0, 1, 0]
    ], dtype="float32")

    store.add_documents(chunks, embeddings)

    assert store.index.ntotal == 2


def test_search_documents():
    store = VectorStore(dimension=3)

    chunks = ["Python programming", "Java programming"]
    embeddings = np.array([
        [1, 0, 0],
        [0, 1, 0]
    ], dtype="float32")

    store.add_documents(chunks, embeddings)

    results = store.search(
        np.array([1, 0, 0], dtype="float32"),
        top_k=1
    )

    assert len(results) == 1
    assert results[0]["content"] == "Python programming"


def test_empty_vector_store():
    store = VectorStore(dimension=3)

    results = store.search(
        np.array([1, 0, 0], dtype="float32")
    )

    assert results == []


def test_similarity_score():
    store = VectorStore(dimension=3)

    store.add_documents(
        ["Python"],
        np.array([[1, 0, 0]], dtype="float32")
    )

    results = store.search(
        np.array([1, 0, 0], dtype="float32")
    )

    assert results[0]["score"] == 1.0