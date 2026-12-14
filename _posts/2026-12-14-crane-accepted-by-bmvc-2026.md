---
title: "A paper accepted by BMVC 2026!"
date: 2026-12-14 11:00:00 +0900
categories: [Accepted papers]
---
The following paper has been accepted by the British Machine Vision Conference (BMVC 2026)! Congratulations, Alireza and Mohammad!

- Alireza Salehi, Mohammadreza Salehi, Reshad Hosseini, Cees G. M. Snoek, Makoto Yamada, & Mohammad Sabokrou. **[Crane: Context-Guided Prompt Learning and Attention Refinement for Zero-Shot Anomaly Detection](https://arxiv.org/abs/2504.11055).** In *BMVC*, 2026.

Zero-shot anomaly detection aims to find and localize defects in images from domains never seen during training. CLIP-based methods do this well at the image level, but struggle to localize small or subtle anomalies. Crane adapts CLIP's vision encoder with a correlation-based attention module that better preserves local structure, conditions the learnable normal and abnormal prompts on the global image context, and fuses anomaly-relevant patch features into the image-level representation. A variant, Crane+, also exploits spatial correlations from DINOv2 for even stronger localization. Across seven industrial benchmarks, Crane improves mean image-level AP by 4.5% over the strongest baseline, and Crane+ improves mean pixel-level AUPRO by 9.0%.
