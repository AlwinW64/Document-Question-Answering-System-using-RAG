
from sentence_transformers import SentenceTransformer

from ingest import ingest
from retrieve import retrieve
from embedding import build_index
from generate import generate
from prompt_builder import build_prompt



model = SentenceTransformer("all-MiniLM-L6-v2")

data = "prototypes/full_working_prototype1/data/sample_pdf.pdf"

titanic = "prototypes/full_working_prototype1/data/titanic.pdf"

chunks = ingest(titanic, "fixed", 500, 75)

index = build_index(chunks, model)


question = input("Ask a question: ")
#question = "Which Hadoop component supports SQL-like queries?"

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


print("\nRetrieved Chunks:\n")

for chunk in retrieved_chunks:
    print(chunk)
    print("-" * 50)


answer = generate(prompt)

print(answer)