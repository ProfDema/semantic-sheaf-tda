import numpy as np
from ripser import ripser
from persim import plot_diagrams
import matplotlib.pyplot as plt

emb = np.load("data/embeddings.npy")

result = ripser(emb, maxdim=1)
diagrams = result["dgms"]

plot_diagrams(diagrams, show=True)
