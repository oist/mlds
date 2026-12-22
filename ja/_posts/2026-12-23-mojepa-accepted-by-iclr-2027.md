---
title: "ICLR 2027 に論文が採択されました！"
date: 2026-12-23 08:00:00 +0900
categories: [Accepted papers]
---
以下の論文が ICLR 2027 に採択されました。著者の皆さん、おめでとうございます！

- Hao Li, Jennifer Rozenblit, Yuzhou Chen, Makoto Yamada, Hao Jiang, & Yulia Gel. **[MoJEPA: Joint-Embedding Predictive Learning for Dynamic Graphs with Discrete Morse Theory](https://openreview.net/forum?id=QVudSYUo68).** In *ICLR*, 2027.

MoJEPA は、[Joint Embedding Predictive Architecture（JEPA）]({{ '/ja/projects/jepa/' | relative_url }})を動的グラフの自己教師あり事前学習に応用した手法です。動的グラフでは、相互作用をマスクすると予測に必要な関係の手がかりも一緒に失われ、また各時刻で使える相互作用も限られます。MoJEPA は相互作用を部分的にだけマスクし、見えている関係から欠けた情報を予測できるようにします。さらに、離散モース理論を使って、ある時間幅で観測された関係をまばらな根付き森に縮約する「Morse reference context」を導入し、別の時刻に観測された関係も対象時刻の予測に生かせるようにしました。MoJEPA は、データセット内の9タスクすべてと、18の転移設定のうち15で最高の性能を示し、最も強い比較手法に対してデータセット内の予測で最大 13.13%、転移で最大 12.27% 改善しました。
