---
title: Machine Learning Theory
order: 4
status: Current focus
summary: Understanding why and when learning algorithms work — optimization, learning dynamics and generalization.
# Collaborators from other OIST units or institutions. Add one line per person:
#   - { name: "Full Name", affiliation: "Unit name, OIST", url: "https://..." }
collaborators: []
---
Deep learning works remarkably well in practice, but many of its successes are still poorly understood. We develop theory that explains the behavior of learning algorithms and, in turn, leads to better and more reliable methods.

### Questions we study

- **Optimization:** how should step sizes be chosen, and why does gradient descent succeed even with step sizes that classical theory says are too large?
- **Learning dynamics and loss landscapes:** how do model width, hyperparameters and regularization shape the loss landscape of neural networks?
- **In-context learning:** how do the examples given to a model in its context affect what it predicts?
- **Structured models:** what can graph neural networks provably compute?

### Our approach

We pair mathematical analysis with careful experiments. Recent results include parameter-free clipped gradient descent based on Polyak step sizes (NeurIPS 2024), gradient descent with any step size for separable data under Fenchel–Young losses (NeurIPS 2025), and the effect of width-dependent hyperparameters and l₂-regularization on the loss landscape of two-layer ReLU networks (ICML 2026 workshop). Theory also underpins our work on [distributed optimization]({{ '/projects/distributed-optimization/' | relative_url }}) and [JEPA]({{ '/projects/jepa/' | relative_url }}).
