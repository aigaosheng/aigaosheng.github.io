---

layout: post
title: "AI Research & Open-Source LLM Brief: Alibaba Opens Qwen4-35B-A3B Model"
series: "AI Research & Open Source"
description: "Alibaba releases open-weight Qwen4-35B-A3B, Google launches MedGemma 2 open models, and Fujitsu unveils Kozuchi PHOTON."
date: 2026-12-05 21:41:00 +0800
type: post
published: true
status: publish
categories: [briefing]
tags:

- AI Research
- Open Source AI
- LLM
- Alibaba
- Google
keywords:
- qwen4-35b-a3b open weight model
- medgemma 2 open health model
- fujitsu kozuchi photon inference
- multimodal mixture of experts llm
permalink: /ai-research-open-source-llm-brief-2026-12-05/

---

# AI Research & Open-Source LLM Brief: Alibaba Opens Qwen4-35B-A3B Model

**Today:** New open-weight releases and inference architectures are pushing long-context efficiency and low-memory deployment across enterprise and edge workloads.

## Top Stories

### 1. 🤖 **Alibaba Releases Open-Weight Qwen4-35B-A3B With 1M Context**

*TechNode · Dec 4, 2026*

**Bottom line:** Alibaba released weights for Qwen4-35B-A3B under an Apache 2.0 license, offering a multimodal model with a context window exceeding one million tokens.

The model uses a sparse mixture-of-experts design with 35 billion total parameters and roughly 3 billion activated per token, paired with additional n-gram embeddings and a multi-token prediction component. It processes text, images, and video while combining linear and sparse attention to lower memory overhead over long sequences. Alibaba positions the release for coding, visual output generation, and extended agent workflows, with support across serving engines like vLLM and SGLang as well as local runtimes including Ollama and MLX.

**Why it matters:** Combining a 1-million-token window with a small active parameter footprint makes frontier-style open weights viable on tighter hardware budgets and local environments. For Asian engineering and fintech teams, low-cost open weights with Apache 2.0 terms expand options for self-hosted coding and document workflows.

[Read the full story](https://technode.com/2026/12/04/alibaba-opens-qwen4-35b-a3b-with-multimodal-input-and-million-token-context/)

---

### 2. 🤖 **Google Research Introduces MedGemma 2 Open Models for Healthcare**

*Google Research · Dec 4, 2026*

**Bottom line:** Google Research released MedGemma 2, an open model family built on Gemma 4 that adds native medical tool calling and improved clinical grounding.

The family ships in two sizes: a 26-billion-parameter mixture-of-experts variant activating 4 billion parameters per token for server and cloud deployments, and an E4B variant designed for edge devices and offline workstations. Google reported relative gains in grounded clinical question-answering over Gemma 4 across both sizes, alongside support for multi-step tool use and isolated code execution in evaluation harnesses. Developers can access the models via Google Cloud Model Garden and Hugging Face, including LiteRT-LM checkpoints for mobile and desktop runtimes.

**Why it matters:** Pairing compact, specialized open weights with tool-calling reliability helps regulated organizations run domain agents inside private cloud or on-device boundaries. Across Asia's healthcare and health-insurance ecosystems, on-device and VPC-hosted open models address data-privacy constraints while lowering latency.

[Read the full story](https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers/)

---

### 3. 🤖 **Fujitsu Accelerates Transformer LLMs Up to 10x With Kozuchi PHOTON**

*Fujitsu · Dec 4, 2026*

**Bottom line:** Fujitsu announced Kozuchi PHOTON, an architecture and model-conversion approach that accelerates transformer-based open-weight LLMs up to 10x in inference throughput.

Unveiled on December 4, 2026, the technology groups text hierarchically into meaningful units to cut computation and memory usage during inference while preserving accuracy. Fujitsu began customer proof-of-concept trials on the same day and noted it also built a 35-billion-parameter model from scratch using the approach alongside its Takane enterprise AI service.

**Why it matters:** Architecture-level inference compression that converts existing open-weight transformers can directly reduce GPU memory pressure and serving costs on long documents. For enterprises in Japan, Singapore, and wider Asia running high-volume document or compliance workloads, faster inference improves unit economics without retraining from scratch.

[Read the full story](https://global.fujitsu/en-global/pr/news/2026/12/04-02)

## Key Takeaways

* Open-weight model engineering is prioritizing sparse activation, long-context memory efficiency, and tool use rather than sheer parameter count alone.
* Specialized domain models and inference-conversion techniques are enabling tighter data locality across regulated and latency-sensitive workflows.
* Broad runtime compatibility across cloud model gardens and local inference engines is accelerating enterprise evaluation of open models.

## What to Watch

Watch independent benchmark evaluations and production feedback from Qwen4-35B-A3B deployments across long-context coding and agent tasks. Track results from Fujitsu's customer proof-of-concept trials with Kozuchi PHOTON and real-world clinical tool-use benchmarks for MedGemma 2.