from sentence_transformers import SentenceTransformer
from sentence_transformers.util import cos_sim

model = SentenceTransformer("all-MiniLM-L6-v2")

s1 = "Hive is a data warehouse system."
s2 = "Hive is used for data warehousing."
s3 = "I like eating pizza."

e1 = model.encode(s1)
e2 = model.encode(s2)
e3 = model.encode(s3)

print("s1 vs s2: ", cos_sim(e1, e2))
print("s1 vs s3: ", cos_sim(e1, e3))

