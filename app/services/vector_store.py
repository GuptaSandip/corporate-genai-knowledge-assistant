import faiss
import numpy as np


class VectorStore:
    def __init__(self, dimension: int):
        self.dimension = dimension
        self.index = faiss.IndexFlatL2(dimension)
        self.metadata = []

    def add_vector(self, vector: list, metadata: dict):
        self.index.add(np.array([vector]).astype("float32"))
        self.metadata.append(metadata)

    def search(self, query_vector: list, top_k: int = 3):
        if self.index.ntotal == 0:
            return []

        distances, indices = self.index.search(
            np.array([query_vector]).astype("float32"),
            top_k
        )

        results = []
        for idx in indices[0]:
            if idx == -1:
                continue
            if idx >= len(self.metadata):
                continue   # PREVENT CRASH
            results.append(self.metadata[idx])

        return results
