# Usage Guide + Sample Output

This document walks through how to run the pipeline and interpret results.

---

# 🚀 Quick Start

Activate your environment:

```bash
source .venv/bin/activate

Run the full pipeline:

python scripts/01_make_concepts.py
python scripts/02_embed_concepts.py
python scripts/03_tda_persistence.py
python scripts/04_learn_restriction_maps.py
python scripts/05_detect_bad_bridges.py
python scripts/06_visualize_graph.py
