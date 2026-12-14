---
title: Optimal Transport
order: 5
summary: Fast and scalable ways to compare probability distributions, and their use in representation learning, NLP and vision.
# Collaborators from other OIST units or institutions. Add one line per person:
#   - { name: "Full Name", affiliation: "Unit name, OIST", url: "https://..." }
collaborators: []
---
**Optimal transport (OT)** measures how much "work" is needed to turn one distribution into another. The resulting Wasserstein distance is a powerful and geometrically meaningful way to compare sets of points, documents, images and shapes, but it is expensive to compute at scale.

### Questions we study

- How can Wasserstein distances be approximated in (near-)linear time, for example with tree-based and greedy methods?
- How can the ground metric itself be learned from data, with or without supervision?
- How can OT be used to learn structured representations, such as class hierarchies, and to build better loss functions?

### Our approach

A long line of our work develops **tree-Wasserstein** and **tree-sliced** distances, which make OT dramatically faster while keeping its geometry (NeurIPS 2019, ICML 2021, TMLR 2022, ICLR 2025). We apply these tools to document and word similarity, large-scale similarity search, few-shot classification, change detection on point clouds and structured representation learning.
