import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

emb = np.load("data/embeddings.npy")
W_math = np.load("data/W_math.npy")
W_geo = np.load("data/W_geo.npy")

with open("data/concepts.txt") as f:
    concepts = [l.strip() for l in f]

idx = {c:i for i,c in enumerate(concepts)}

sim = cosine_similarity(emb)

def rho(x, W):
    return W @ x

def inconsistency(a, b):
    xa = emb[idx[a]]
    xb = emb[idx[b]]
    return np.linalg.norm(rho(xa, W_math) - rho(xb, W_geo))

print("\n=== Bad Bridges ===")

for i,a in enumerate(concepts):
    for j,b in enumerate(concepts):
        if i < j:
            s = sim[i,j]
            inc = inconsistency(a,b)

            if s > 0.4 and inc > 0.2:
                print(f"{a} <-> {b} | sim={s:.3f} | inc={inc:.3f}")
