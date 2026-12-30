---
title: "PhiJEPA のコードと事前学習済みモデルを公開しました！"
date: 2026-12-27 10:00:00 +0900
categories: [Release]
---
**PhiJEPA** のコードと事前学習済みモデルを公開しました！

- コード：[github.com/oist/PhiJEPA](https://github.com/oist/PhiJEPA)
- 事前学習済みモデル（Hugging Face）：[ViT-B/16](https://huggingface.co/OIST-MLDS-Unit/phijepa-vitb16)、[ViT-L/16](https://huggingface.co/OIST-MLDS-Unit/phijepa-vitl16)、[ViT-H/16](https://huggingface.co/OIST-MLDS-Unit/phijepa-vith16)
- 論文：Makoto Yamada, Ayoub Rhim, & Yao-Hung Hubert Tsai. **[PhiJEPA: Robust Visual Representations for World Models via Denoising Latent Predictions](https://arxiv.org/abs/2611.27516).** arXiv preprint arXiv:2611.27516, 2026.

PhiJEPA は、PhiNets の2段階の予測をマスク付き Transformer に持ち込んだ [Joint Embedding Predictive Architecture（JEPA）]({{ '/ja/projects/jepa/' | relative_url }})です。ImageNet-1K で事前学習し、PASCAL VOC の線形セグメンテーションで 69.3 mIoU を達成しました。学習の計算量は I-JEPA より 25% 少なく、予測器を深くすれば ViT-L や ViT-H にもスケールします。[世界モデル]({{ '/ja/projects/world-models/' | relative_url }})（DINO-WM）の固定エンコーダーとして使うと、PushT と OGBench-Cube で最先端の視覚基盤モデルに匹敵し、さらに事前学習の予測器で場面の隠れた部分を補完することで、遮蔽やぼかしがある観測での計画性能が向上します。
