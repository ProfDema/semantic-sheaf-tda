# Semantic Sheaf + TDA Diagnostics for LLM Embeddings

This repository explores a proof-of-concept method for detecting **semantic inconsistencies** in embedding spaces using:

- Topological Data Analysis (TDA)
- Sheaf-inspired consistency metrics

## Motivation

Embedding similarity alone does not guarantee semantic compatibility. For example:

- "Newton-Okounkov body" (math)
- "Oklahoma" (geography)

may appear close in embedding space due to lexical overlap, but are semantically incompatible.

We propose:

> **Bad Bridge = Topological proximity + Sheaf inconsistency**

## Key Idea

1. Use TDA to identify **clusters and bridges**
2. Use a sheaf-style consistency metric to measure **failure to glue**
3. Rank suspicious semantic relationships

---

## Installation

```bash
pip install -r requirements.txt
