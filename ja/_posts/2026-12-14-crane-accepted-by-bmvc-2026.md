---
title: "BMVC 2026 に論文が採択されました！"
date: 2026-12-14 11:00:00 +0900
categories: [Accepted papers]
---
以下の論文が British Machine Vision Conference（BMVC 2026）に採択されました。Alireza さん、Mohammad さん、おめでとうございます！

- Alireza Salehi, Mohammadreza Salehi, Reshad Hosseini, Cees G. M. Snoek, Makoto Yamada, & Mohammad Sabokrou. **[Crane: Context-Guided Prompt Learning and Attention Refinement for Zero-Shot Anomaly Detection](https://arxiv.org/abs/2504.11055).** In *BMVC*, 2026.

ゼロショット異常検知は、学習時に見たことのない分野の画像から、欠陥などの異常を見つけて位置を特定するタスクです。CLIP に基づく手法は画像単位の検知は得意ですが、小さな異常やわずかな異常の位置の特定は苦手でした。Crane は、局所的な構造をよりよく保てるよう相関に基づくアテンションで CLIP の画像エンコーダーを調整し、学習可能な「正常」「異常」のプロンプトを画像全体の文脈に条件づけ、さらに異常に関係するパッチの特徴を画像全体の表現に取り込みます。DINOv2 の空間的な相関も利用する拡張版 Crane+ では、位置の特定の精度がさらに上がります。7つの産業用ベンチマークで、Crane は最も強い比較手法に対して画像単位の平均 AP を 4.5% 改善し、Crane+ はピクセル単位の平均 AUPRO を 9.0% 改善しました。
