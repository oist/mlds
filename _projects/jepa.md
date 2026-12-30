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

We combine theory and experiments. Our earlier work on **PhiNets** (ICLR 2025) proposed a brain-inspired non-contrastive learner based on the temporal prediction hypothesis, which is closely related to JEPA.

**PhiJEPA** (arXiv 2026) brings PhiNet's two-stage prediction to masked Transformers: from sparse, photometrically corrupted context, a Transformer block predicts the hidden tokens of an independently corrupted teacher view, and a token-wise MLP then maps these predictions to clean teacher tokens. Pre-trained on ImageNet-1K, PhiJEPA reaches 69.3 mIoU on linear PASCAL VOC segmentation — higher than the I-JEPA and DSeq-JEPA checkpoints we evaluated — with 25% fewer training FLOPs than I-JEPA. With a deeper predictor it scales to ViT-L and ViT-H, reaching the highest VOC mIoU among the ViT-L and ViT-H checkpoints we evaluated, including iBOT ViT-L, with less training compute. Its pre-training predictor, which JEPAs usually discard, can also be reused to complete occluded parts of a scene, which makes it useful for [world models]({{ '/projects/world-models/' | relative_url }}).

The code and pre-trained models are publicly available: [code on GitHub](https://github.com/oist/PhiJEPA) · models on Hugging Face: [ViT-B/16](https://huggingface.co/OIST-MLDS-Unit/phijepa-vitb16), [ViT-L/16](https://huggingface.co/OIST-MLDS-Unit/phijepa-vitl16), [ViT-H/16](https://huggingface.co/OIST-MLDS-Unit/phijepa-vith16) · [paper on arXiv](https://arxiv.org/abs/2611.27516).
