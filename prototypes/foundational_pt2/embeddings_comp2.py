from sentence_transformers import SentenceTransformer
from sentence_transformers.util import cos_sim

model = SentenceTransformer("all-MiniLM-L6-v2")

chunks = [
    "Hive is a data warehouse system that supports SQL-like queries.",
    "HBase is a NoSQL database.",
    "MapReduce processes large datasets."
]

question = "Which Hadoop component supports SQL-like queries?"

qe = model.encode(question)

embeddings = []
cosims = []

for i in chunks:
    e = model.encode(i)
    embeddings.append(e)

for i in embeddings:
    sim = cos_sim(i, qe)
    cosims.append(sim)

for i in cosims:
    print(i)