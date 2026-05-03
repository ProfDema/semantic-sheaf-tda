from sentence_transformers import SentenceTransformer
import numpy as np

concepts = [
    "Newton",
    "Newton-Okounkov body",
    "Okounkov body",
    "algebraic geometry",
    "convex body",
    "Oklahoma",
    "Oklahoma City",
    "US state",
    "geography"
]

model = SentenceTransformer("all-MiniLM-L6-v2")

emb = model.encode(concepts)
emb = emb / np.linalg.norm(emb, axis=1, keepdims=True)

np.save("data/embeddings.npy", emb)

with open("data/concepts.txt", "w") as f:
    for c in concepts:
        f.write(c + "\n")

print("Embeddings saved.")
