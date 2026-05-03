import numpy as np
from sklearn.decomposition import PCA

emb = np.load("data/embeddings.npy")

with open("data/concepts.txt") as f:
    concepts = [l.strip() for l in f]

idx = {c:i for i,c in enumerate(concepts)}

math_cluster = concepts[:5]
geo_cluster = concepts[5:]

def learn_projection(indices, k=3):
    X = emb[indices]
    X = X - X.mean(axis=0)
    pca = PCA(n_components=k)
    pca.fit(X)
    return pca.components_

math_ids = [idx[c] for c in math_cluster]
geo_ids = [idx[c] for c in geo_cluster]

W_math = learn_projection(math_ids)
W_geo = learn_projection(geo_ids)

np.save("data/W_math.npy", W_math)
np.save("data/W_geo.npy", W_geo)

print("Projection maps saved.")
