---
title: Trustworthy Machine Learning
order: 6
summary: Making models reliable and safe — anomaly and novelty detection, robustness, backdoors, explainability and fairness.
# Collaborators from other OIST units or institutions. Add one line per person:
#   - { name: "Full Name", affiliation: "Unit name, OIST", url: "https://..." }
collaborators: []
---
As machine learning is deployed in high-stakes settings, models must behave reliably when the world does not match their training data, and must resist manipulation.

### Questions we study

- **Anomaly and novelty detection:** how can a model recognize inputs that differ from anything it has seen, even under adversarial attack?
- **Backdoors and poisoning:** how can hidden triggers be planted in models (including in-context learning in LLMs), and how can we detect them?
- **Explainability and fairness:** how can we explain model decisions, and reduce bias in models and datasets?
- **Large language models:** how do jailbreak attacks work, and how can LLM outputs be watermarked?

### Our approach

We study both attacks and defenses, because understanding failure modes is the first step to preventing them. Recent work includes adversarially robust anomaly detection for images and video (ICLR 2025, NeurIPS 2025), scanning trojaned models with out-of-distribution samples (NeurIPS 2024), universal novelty detection (CVPR 2024) and watermarks for large language models (TMLR).
