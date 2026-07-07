import faiss
import numpy as np

def build_index(chunks, model):


    chunk_embeddings = model.encode(chunks)

    chunk_embeddings = np.array(
        chunk_embeddings,
        dtype=np.float32
    )

    dimension = chunk_embeddings.shape[1]

    index = faiss.IndexFlatL2(dimension)

    index.add(chunk_embeddings)

    return index
    
    
