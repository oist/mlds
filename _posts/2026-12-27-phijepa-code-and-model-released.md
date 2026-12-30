---
title: "PhiJEPA code and pre-trained models released!"
date: 2026-12-27 10:00:00 +0900
categories: [Release]
---
We have released the code and pre-trained models for **PhiJEPA**!

- Code: [github.com/oist/PhiJEPA](https://github.com/oist/PhiJEPA)
- Pre-trained models on Hugging Face: [ViT-B/16](https://huggingface.co/OIST-MLDS-Unit/phijepa-vitb16), [ViT-L/16](https://huggingface.co/OIST-MLDS-Unit/phijepa-vitl16), [ViT-H/16](https://huggingface.co/OIST-MLDS-Unit/phijepa-vith16)
- Paper: Makoto Yamada, Ayoub Rhim, & Yao-Hung Hubert Tsai. **[PhiJEPA: Robust Visual Representations for World Models via Denoising Latent Predictions](https://arxiv.org/abs/2611.27516).** arXiv preprint arXiv:2611.27516, 2026.

PhiJEPA is a [joint-embedding predictive architecture (JEPA)]({{ '/projects/jepa/' | relative_url }}) that brings the two-stage prediction of PhiNets to masked Transformers. Pre-trained on ImageNet-1K, it reaches 69.3 mIoU on linear PASCAL VOC segmentation with 25% fewer training FLOPs than I-JEPA, and scales to ViT-L and ViT-H with a deeper predictor. As the frozen encoder of a [world model]({{ '/projects/world-models/' | relative_url }}) (DINO-WM), it is competitive with state-of-the-art vision foundation models on PushT and OGBench-Cube, and its pre-training predictor can be reused to complete occluded parts of a scene, improving planning under occlusion and blur.
