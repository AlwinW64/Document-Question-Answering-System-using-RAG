
chunks = [
    "Hive is a data warehouse system built on Hadoop.",
    "Hive supports SQL-like queries using HiveQL.",
    "HBase is a NoSQL database that runs on Hadoop.",
    "MapReduce is a programming model for distributed processing.",
    "Spark is an in-memory processing framework."
]


from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

chunk_embeddings = model.encode(chunks)

import numpy as np

chunk_embeddings = np.array(
    chunk_embeddings,
    dtype=np.float32
)



import faiss

dimension = chunk_embeddings.shape[1]

index = faiss.IndexFlatL2(dimension)

index.add(chunk_embeddings)


question = "Which Hadoop component supports SQL-like queries?"

query_embedding = model.encode([question])
query_embedding = np.array(
    query_embedding,
    dtype=np.float32
)

distances, indices = index.search(
    query_embedding,
    k=3
)

print(indices)

for idx in indices[0]:
    print(chunks[idx])