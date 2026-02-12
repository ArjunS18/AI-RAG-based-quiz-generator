import faiss
import numpy as np

class FAISSStore:
    def __init__(self, dim=1536):
        self.index = faiss.IndexFlatL2(dim)
        self.texts = []

    def add(self, vector, text, source_file):
        #print("Vector shape:", np.array(vector).shape)
        #print("Index dimension:", self.index.d)

        vector = np.array(vector, dtype="float32")

        if vector.ndim == 1:
            vector = vector.reshape(1, -1)

        self.index.add(vector)
        self.texts.append({
            "text": text,
            "source_file": source_file
        })

    def search(self, vector, k=3):
        if self.index.ntotal == 0:
            return []

        k = min(k, self.index.ntotal)

        D, I = self.index.search(np.array([vector]).astype("float32"), k)

        results = []
        for i in I[0]:
            if 0 <= i < len(self.texts):
                results.append(self.texts[i])

        return results
