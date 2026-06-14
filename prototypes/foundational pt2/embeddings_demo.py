from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

text = "Hive is a data warehouse system."

embedding = model.encode(text)

print(type(embedding))
print(embedding.shape)
print(embedding[:10])