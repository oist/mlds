---
layout: project
project: jepa
order: 1
title: Joint Embedding Predictive Architecture
status: Current focus
summary: 画素やトークンではなく、表現空間で予測することで学習する自己教師あり学習。
permalink: /ja/projects/jepa/
---
多くの自己教師あり学習は、入力（画素やトークン）を再構成するか、正例と負例を対比させて学習します。**Joint Embedding Predictive Architecture（JEPA）** は別のアプローチをとります。エンコーダーがデータの各部分を表現空間に写し、予測器がある部分の表現から別の部分の表現を予測するように学習します。予測の対象が生データではなく抽象的な表現なので、予測できない細部を無視して、本当に重要な構造に集中できます。

### 取り組んでいる問い

- 表現空間での予測はなぜうまくいくのか。自明な解への崩壊（collapse）をどう避けているのか。
- JEPA 型の表現は、意味的・時間的・階層的な構造をどのように捉えているのか。
- 予測符号化や脳における時間的予測など、神経科学の知見をより良いアーキテクチャの設計にどう生かせるか。

### アプローチ

理論と実験を組み合わせて研究しています。これまでの研究 **PhiNets**（ICLR 2025）では、時間的予測仮説に基づく脳に着想を得た非対照学習の手法を提案しました。これは JEPA と密接に関係しています。

**PhiJEPA**（arXiv 2026）は、PhiNet の2段階の予測をマスク付き Transformer に持ち込んだ手法です。まばらで画質を劣化させた文脈から、Transformer ブロックが独立に劣化させた教師ビューの隠れたトークンを予測し、トークンごとの MLP がその予測をきれいな教師トークンに写します。ImageNet-1K で事前学習した PhiJEPA は、PASCAL VOC の線形セグメンテーションで 69.3 mIoU を達成し、評価した I-JEPA や DSeq-JEPA のチェックポイントを上回りました。しかも学習の計算量は I-JEPA より 25% 少なくて済みます。予測器を深くすれば ViT-L や ViT-H にもスケールし、iBOT ViT-L を含め、評価した ViT-L・ViT-H のチェックポイントの中で最も高い VOC mIoU を、より少ない学習計算量で達成しました。さらに、通常の JEPA では捨ててしまう事前学習の予測器を、場面の隠れた部分の補完に再利用できるため、[世界モデル]({{ '/ja/projects/world-models/' | relative_url }})にも役立ちます。

コードと事前学習済みモデルを公開しています：[コード（GitHub）](https://github.com/oist/PhiJEPA) · モデル（Hugging Face）：[ViT-B/16](https://huggingface.co/OIST-MLDS-Unit/phijepa-vitb16)、[ViT-L/16](https://huggingface.co/OIST-MLDS-Unit/phijepa-vitl16)、[ViT-H/16](https://huggingface.co/OIST-MLDS-Unit/phijepa-vith16) · [論文（arXiv）](https://arxiv.org/abs/2611.27516)
