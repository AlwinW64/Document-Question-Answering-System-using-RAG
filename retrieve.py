# retrieve.py

import numpy as np

def retrieve(question, model, index, chunks, k=5):
    query_embedding = model.encode([question])

    query_embedding = np.array(
        query_embedding,
        dtype=np.float32
    )

    distances, indices = index.search(
        query_embedding,
        k=k
    )

    retrieved_chunks = []

    for idx in indices[0]:
        retrieved_chunks.append(chunks[idx])

    return retrieved_chunks