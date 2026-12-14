---
title: Distributed Optimization
order: 3
status: Current focus
summary: Training models across many devices and data owners efficiently, robustly and without sharing raw data.
# Collaborators from other OIST units or institutions. Add one line per person:
#   - { name: "Full Name", affiliation: "Unit name, OIST", url: "https://..." }
collaborators: []
---
Modern models are trained on data that is spread across many machines, institutions or devices. In **decentralized** and **federated learning**, nodes train a shared model by exchanging parameters or gradients instead of raw data. This raises hard problems: communication is expensive, data are heterogeneous across nodes, participants come and go, and some of them may be faulty or malicious.

### Questions we study

- **Communication efficiency:** which network topologies and compression schemes reach consensus fastest with the least communication?
- **Heterogeneous data:** how can optimizers such as momentum stay effective when every node sees a different data distribution?
- **Robustness:** how can training tolerate Byzantine (arbitrarily faulty) participants and partial participation?
- **Modern optimizers:** how do recent optimizers, such as LMO-based methods like Muon, carry over to the federated setting?

### Our approach

We design algorithms with provable convergence guarantees and test them on deep learning workloads. Examples include communication-efficient graph topologies for decentralized learning (NeurIPS 2023, NeurIPS 2025), momentum tracking for heterogeneous data (TMLR), decentralized learning with teleportation (ICLR 2025), federated learning with bias-corrected LMO-based optimization (ICLR 2026) and Byzantine-robust federated learning with delayed momentum aggregation (ICML 2026).
