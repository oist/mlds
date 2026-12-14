---
title: Joint Embedding Predictive Architectures
order: 1
status: Current focus
summary: Self-supervised learning that predicts in representation space rather than in pixels or tokens.
# Collaborators from other OIST units or institutions. Add one line per person:
#   - { name: "Full Name", affiliation: "Unit name, OIST", url: "https://..." }
collaborators: []
---
Most self-supervised methods either reconstruct the input (pixels, tokens) or contrast positive and negative pairs. **Joint Embedding Predictive Architectures (JEPA)** take a different route: an encoder maps parts of the data into a representation space, and a predictor learns to predict the representation of one part from another. Because the target is an abstract representation rather than raw data, the model can ignore unpredictable details and focus on the structure that matters.

### Questions we study

- What makes prediction in representation space work, and how do these models avoid collapsing to trivial solutions?
- What kinds of structure (semantic, temporal, hierarchical) do JEPA-style representations capture?
- How can ideas from neuroscience, such as predictive coding and temporal prediction in the brain, guide the design of better architectures?

### Our approach

We combine theory and experiments. Our earlier work on **PhiNets** (ICLR 2025) proposed a brain-inspired non-contrastive learner based on the temporal prediction hypothesis, which is closely related to JEPA, and we build on it toward models that learn useful representations from large amounts of unlabeled data, including video and time series.
