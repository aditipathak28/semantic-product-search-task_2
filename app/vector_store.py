import faiss
import numpy as np

DIMENSION = 384
index = faiss.IndexFlatL2(DIMENSION)

product_ids = []

def add_embedding(embedding, product_id):
    vector = np.array([embedding]).astype("float32")
    index.add(vector)
    product_ids.append(product_id)

def search_embedding(embedding, top_k=5):
    vector = np.array([embedding]).astype("float32")
    _, indices = index.search(vector, top_k)
    return [product_ids[i] for i in indices[0]]
