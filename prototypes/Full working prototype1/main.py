
from sentence_transformers import SentenceTransformer
import faiss
import numpy as np
from retrieve import retrieve
from generate import generate
from prompt_builder import build_prompt

from text_extract import text, make_chunks

model = SentenceTransformer("all-MiniLM-L6-v2")

chunks = make_chunks(text)

# Create embeddings
chunk_embeddings = model.encode(chunks)

chunk_embeddings = np.array(
    chunk_embeddings,
    dtype=np.float32
)

# Build index
dimension = chunk_embeddings.shape[1]

index = faiss.IndexFlatL2(dimension)

index.add(chunk_embeddings)



question = input("Ask a question: ")

retrieved_chunks = retrieve(
    question,
    model,
    index,
    chunks
)

context = "\n\n".join(retrieved_chunks)

prompt = build_prompt(
    context,
    question
)

answer = generate(prompt)

print(answer)