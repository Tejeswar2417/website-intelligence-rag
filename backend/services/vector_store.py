

import faiss
import numpy as np


class VectorStore:

    def __init__(self, dimension=384):
        self.dimension = dimension
        self.index = faiss.IndexFlatIP(dimension)
        self.documents = []

    def add_documents(self, chunks, embeddings, source=None, title=None):
        if not chunks:
            return

        vectors = np.asarray(embeddings, dtype="float32")

        if vectors.ndim != 2 or vectors.shape != (len(chunks), self.dimension):
            raise ValueError("Chunks and embeddings dimensions do not match")

        self.index.add(vectors)

        for chunk in chunks:
            self.documents.append({
                "content": chunk,
                "source": source,
                "title": title
            })

    def search(self, query_embedding, top_k=3):
        if self.index.ntotal == 0:
            return []

        vector = np.asarray(query_embedding, dtype="float32").reshape(1, -1)

        if vector.shape[1] != self.dimension:
            raise ValueError("Query embedding dimension does not match")

        scores, indices = self.index.search(
            vector,
            min(top_k, self.index.ntotal)
        )

        results = []

        for score, idx in zip(scores[0], indices[0]):
            if idx != -1:
                result = self.documents[idx].copy()
                result["score"] = float(score)
                results.append(result)

        return results
