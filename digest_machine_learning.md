# 📡 ResearchRadar Digest: Machine Learning (2026-10-26)

### Reinforcement Learning & Post-Training Systems

* **Pinpoint rounding alignment fixes LLM RL divergence:** Discrepancies between inference and training execution engines often introduce subtle numerical divergence, turning intended on-policy RL updates off-policy and causing training collapse. [Where Rounding Happens Matters](http://arxiv.org/abs/2610.32951v1) reveals that full-stack unification or switching global precision is unnecessary; aligning rounding behavior at specifically localized operations within the execution graph is sufficient to stabilize BF16 reinforcement learning across mismatched inference and training runtimes.
* **Standardized benchmarking for robust RL:** Evaluating how RL policies withstand distribution shifts has long suffered from fragmented baselines. The release of [RobustRLlib](http://arxiv.org/abs/2610.32971v1) introduces a unified framework and benchmark containing 17 representative robust online algorithms, establishing consistent empirical boundaries for policy robustness under real-world shifts and disruptions.

### Embodied AI: Failure Recovery and Data Collection

* **Zero-retraining recovery for frozen Vision-Language-Action (VLA) models:** Generalist robot manipulation policies typically fail permanently once they encounter an out-of-distribution state. [If at First You Don't Succeed, Backtrack](http://arxiv.org/abs/2610.32941v1) introduces a mechanism that detects task failure and reverses execution to a safe state using only a lightweight prediction head trained on outcome labels. It requires no recovery demonstration data, external supervisor policies, or fine-tuning of the underlying base VLA model.
* **Portable physical interfaces for dexterous robot data collection:** Gathering demonstration data for multi-fingered hands has historically required either heavy teleoperation rigs or noisy vision-based retargeting from human hands. [DexPort](http://arxiv.org/abs/2610.32969v1) introduces a portable, handheld capture interface that records directly executable multi-joint actions without full teleoperation infrastructure, reducing operator cognitive burden while bypassing kinematics retargeting errors.

### Core Algorithms & Representation Learning

* **First fully polynomial-time algorithm for ReLU combinations:** In theoretical deep learning, learning depth-2 ReLU networks under Gaussian inputs has historically hit exponential computational bottlenecks. [Learning Positive Linear Combinations of ReLUs in Fully Polynomial Time](http://arxiv.org/abs/2610.32940v1) proves that positive linear combinations of $k$ arbitrary ReLU activations in $\mathbb{R}^d$ can be PAC-learned in $\mathrm{poly}(d, k, 1/\epsilon)$ sample and time complexity, resolving a long-standing efficiency barrier.
* **Single-step flow matching for few-shot anomaly detection:** Traditional visual anomaly detection relies on storing nearest-neighbor exemplars or executing multi-step diffusion sampling. [Flownomaly](http://arxiv.org/abs/2610.32964v1) reformulates defect isolation as conditional-mean recovery over frozen DINOv2 feature representations, training a conditional velocity field that maps noise to normal counterfactual features in a single step with minimal normal exemplars.

---

### Worth Reading First

1. **[Where Rounding Happens Matters: Rounding-Location Alignment Stabilizes LLM Reinforcement Learning](http://arxiv.org/abs/2610.32951v1)** – Essential reading for ML infrastructure teams optimizing PPO/RL post-training setups across decoupled inference and training clusters.
2. **[If at First You Don't Succeed, Backtrack: Lightweight Recovery for Frozen VLAs](http://arxiv.org/abs/2610.32941v1)** – A refreshingly simple, demonstration-free approach to handling edge-case policy failures in robotic foundation models.
3. **[Learning Positive Linear Combinations of ReLUs in Fully Polynomial Time](http://arxiv.org/abs/2610.32940v1)** – A major theoretical breakthrough that establishes full polynomial guarantees for learning basic neural network architectures.
