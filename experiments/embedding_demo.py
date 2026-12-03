from sentence_transformers import SentenceTransformer, util

model = SentenceTransformer("all-MiniLM-L6-v2")

sentences = [
    "Net profit rose sharply this year.",
    "Earnings increased significantly in FY2024.",
    "The company opened three new offices in Asia.",
]

embeddings = model.encode(sentences)
print("Each sentence became", len(embeddings[0]), "numbers")

print("profit vs earnings:", float(util.cos_sim(embeddings[0], embeddings[1])))
print("profit vs offices :", float(util.cos_sim(embeddings[0], embeddings[2])))