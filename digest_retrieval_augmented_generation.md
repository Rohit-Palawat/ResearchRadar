# 📡 ResearchRadar Digest: Retrieval Augmented Generation (2026-11-02)

Here is your weekly research digest on Retrieval-Augmented Generation (RAG).

### 1. Efficiency, Infrastructure, and Agentic RAG
* **Single-Backbone Reranking:** The [Glance](http://arxiv.org/abs/2610.40454v1) framework eliminates the need for separate reranking and generation models by equipping a shared backbone with a lightweight decision adapter, using short relevance probes to score candidate passages directly from a cached context.
* **The Agentic Context Problem:** Research into [Context as Infrastructure](http://arxiv.org/abs/2610.41172v1) shows that while search harnesses writing their own queries can hit high accuracy without vector indexes, they suffer from undisciplined loops that flood context windows, highlighting the urgent need for automated knowledge compilation layers.
* **Hardware Co-Design:** Meta detailed [Andromeda](https://engineering.fb.com/2026/10/28/ml-applications/meta-andromeda-next-gen-ads-retrieval-gpu-co-design/), its next-generation ads retrieval system achieving ranking-level performance at retrieval scale through strict model-system-GPU co-design.

### 2. Multi-Hop, Long-Form, and Multimodal Retrieval
* **Audio and Visual RAG:** RAG is expanding past flat text. [AudioHelix](http://arxiv.org/abs/2610.41390v1) introduces a hierarchical dual-graph framework for long-form audio reasoning, while [Pix2Evidence](http://arxiv.org/abs/2610.41335v1) tackles visually rich documents by encoding screenshot tiles alongside their text transcriptions to pinpoint exact visual evidence.
* **Coverage and Chain Retrieval:** To combat redundancy in complex queries, [Decompose, Estimate, Select](http://arxiv.org/abs/2610.40314v1) introduces coverage-aware context construction using subquestion matrices. Meanwhile, work on [On-Policy Training for Multi-Hop RAG](http://arxiv.org/abs/2610.40409v1) demonstrated that training chain embedding retrievers on their own historical mistakes outperforms complex graph systems without needing an LLM loop.

### 3. Robustness and Trustworthiness
* **Conformity Bias in Poisoned Contexts:** A study on [Language Model Conformity Bias](http://arxiv.org/abs/2610.41012v1) revealed that LLMs heavily cave to misinformation when a majority of retrieved documents endorse a poisoned claim, dramatically spiking error rates.
* **Flawed Security Metrics:** A critique of current RAG defenses ([Prevented is Not Protected](http://arxiv.org/abs/2610.40742v1)) shows that standard Attack Success Rate (ASR) metrics obscure critical defense-induced failures, proposing a matched-query protocol to properly evaluate clean versus poisoned responses.

---

### Worth reading first
1. [Context as Infrastructure: Knowledge Compilation for Retrieval in Agentic Systems with Harnesses](http://arxiv.org/abs/2610.41172v1) — Essential reading on shifting from static vector databases to dynamic, harness-driven agentic loops.
2. [Glance: The Generator Is Its Own Reranker](http://arxiv.org/abs/2610.40454v1) — A clever architectural shift to reduce latency and GPU overhead in RAG pipelines.
3. [Language Models Show Conformity Bias in RAG: When the Majority Endorses a Poisoned Claim](http://arxiv.org/abs/2610.41012v1) — A sobering look at how retrieval consensus can reliably trick modern LLMs into swallowing misinformation.
