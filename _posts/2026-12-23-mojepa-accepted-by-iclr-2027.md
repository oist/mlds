---
title: "A paper accepted by ICLR 2027!"
date: 2026-12-23 08:00:00 +0900
categories: [Accepted papers]
---
The following paper has been accepted by ICLR 2027! Congratulations to all the authors!

- Hao Li, Jennifer Rozenblit, Yuzhou Chen, Makoto Yamada, Hao Jiang, & Yulia Gel. **[MoJEPA: Joint-Embedding Predictive Learning for Dynamic Graphs with Discrete Morse Theory](https://openreview.net/forum?id=QVudSYUo68).** In *ICLR*, 2027.

MoJEPA brings [joint-embedding predictive architectures (JEPA)]({{ '/projects/jepa/' | relative_url }}) to self-supervised pretraining on dynamic graphs. On a dynamic graph, masking interactions also removes the relational evidence needed to predict them, and the interactions available at any one time are limited. MoJEPA masks interactions only partially, so the model can predict missing evidence from the relations that remain visible, and introduces a *Morse reference context*: using discrete Morse theory, it reduces the relations observed across a time window to a sparse rooted forest, so that relations seen at other times can still support prediction at the target time. MoJEPA leads on all 9 within-dataset tasks and on 15 of 18 transfer directions, with relative gains over the strongest baseline of up to 13.13% within datasets and 12.27% in transfer.
