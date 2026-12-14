---
title: World Models
order: 2
status: Current focus
summary: Learning predictive models of how the world evolves, to support planning, reasoning and decision making.
# Collaborators from other OIST units or institutions. Add one line per person:
#   - { name: "Full Name", affiliation: "Unit name, OIST", url: "https://..." }
collaborators: []
---
A **world model** is a learned model of how an environment changes over time and in response to actions. With a good world model, an agent can imagine the consequences of its actions before taking them, which is the basis of planning, efficient reinforcement learning and robust forecasting.

### Questions we study

- How can world models be learned from observation alone, using self-supervised objectives such as those of [Joint Embedding Predictive Architectures]({{ '/projects/jepa/' | relative_url }})?
- How should a model decide what to predict, and at which level of abstraction, when parts of the future are inherently unpredictable?
- How do we use learned world models for planning, control and long-horizon forecasting, and how far can we trust them?

### Our approach

We see world models as the natural next step from representation learning: once a model has a good representation of the present, it can learn to predict how that representation evolves. We study this in settings ranging from reinforcement learning to scientific time series, where accurate and interpretable forecasts matter.

For example, in **PhiJEPA** (arXiv 2026) we use our JEPA encoder as the frozen backbone of a world model (DINO-WM) on the PushT manipulation task, and reuse its pre-training predictor to fill in occluded parts of the scene without fine-tuning. Under simultaneous object occlusion and blur, this raises open-loop planning success from 33% to 65%.
