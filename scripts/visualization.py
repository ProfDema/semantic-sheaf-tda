import numpy as np
import networkx as nx
import matplotlib.pyplot as plt
from sklearn.metrics.pairwise import cosine_similarity

emb = np.load("data/embeddings.npy")

with open("data/concepts.txt") as f:
    concepts = [l.strip() for l in f]

sim = cosine_similarity(emb)

G = nx.Graph()

for i,a in enumerate(concepts):
    for j,b in enumerate(concepts):
        if i < j and sim[i,j] > 0.4:
            G.add_edge(a,b,weight=sim[i,j])

pos = nx.spring_layout(G)

nx.draw(G, pos, with_labels=True, node_size=1500)
plt.show()
