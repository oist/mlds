---
title: Machine Learning for Science
order: 7
summary: Using machine learning to make discoveries in biology, medicine and climate, together with researchers across OIST.
# Collaborators from other OIST units or institutions. Add one line per person:
#   - { name: "Full Name", affiliation: "Unit name, OIST", url: "https://..." }
collaborators: []
---
OIST is an interdisciplinary institute that is very strong in the natural sciences. This gives us the opportunity to work on scientific problems where machine learning can make a real difference, and where scientific questions in turn inspire new methods.

### Questions we study

- **High-dimensional biology:** how can we find the few genes or biomarkers that matter among tens of thousands of features, with statistical guarantees?
- **Climate and Earth observation:** how can contextual information such as satellite images improve forecasts — for example of tropical cyclone intensity — without hurting accuracy where simple signals are already reliable?
- **Imaging and change detection:** how can we detect meaningful changes in images and 3D point clouds?

### Our approach

We develop methods that are accurate *and* interpretable, so that scientists can trust and audit them. Examples include nonlinear feature selection for ultra-high-dimensional biological data (HSIC Lasso and its extensions), sparse minimum-redundancy maximum-relevance feature selection, and state-correction forecasting for tropical cyclone intensity (NeurIPS 2026 workshop, oral). In follow-up work (arXiv 2026), we study how to read such forecasts as a pressure-history term plus a context correction: the split is not unique, so we adopt a canonical decomposition that removes the part of the correction predictable from pressure history alone, leaving every forecast unchanged.

**Interested in collaborating?** If you are at OIST and have data or a scientific question where machine learning could help, please [get in touch]({{ '/contact/' | relative_url }}).
