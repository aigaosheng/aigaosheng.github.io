---

layout: post
title: "AI Research & Open-Source LLM Brief: Kakao Releases 1.3B Omnimodal Model Kanana-2-o"
series: "AI Research & Open Source"
description: "Daily brief on open-weight models, multimodal AI releases, and AI research developments across global and Asian labs."
date: 2026-12-12 21:43:00 +0800
type: post
published: true
status: publish
categories: [briefing]
tags:

- AI Research
- Open Source AI
- LLM
keywords:
- open source llm
- omnimodal ai
- kakao kanana
- cloudflare clef 2
permalink: /ai-research-open-source-llm-brief-2026-12-12/

---

# AI Research & Open-Source LLM Brief: Kakao Releases 1.3B Omnimodal Model Kanana-2-o

**Today:** Kakao open-sourced its compact 1.3B omnimodal model Kanana-2-o on Hugging Face for on-device text, vision, and speech workflows, while Cloudflare rolled out Clef 2 on Workers AI under an Apache 2.0 weight release.

## Top Stories

### 1. 🤖 **Kakao Releases 1.3B Omnimodal Model Kanana-2-o for On-Device AI**

*Kakao · December 11, 2026*

**Bottom line:** Kakao released weights for Kanana-2-o-1.3b on Hugging Face, combining text, image, and audio understanding in a lightweight model tailored for local execution and Korean-language tasks.

Built on Kakao's Kanana-2-1.3b-instruct language model alongside compact vision and audio encoders, the model supports multi-speaker speech transcription for up to seven speakers over 20-minute sessions, streaming speech translation, and text or speech tool calling via an OpenAI-compatible interface. Kakao also published a 4-bit quantized variant and a speculative decoding draft checkpoint to lower memory use and speed up generation on resource-constrained hardware.

**Why it matters:** Running multimodal and voice-capable models locally reduces external data transmission and latency for mobile and edge deployments, offering regional enterprises an option to test compact voice-and-vision assistants without relying solely on cloud APIs.

🔗 [Read the full story](https://www.kakaocorp.com/page/detail/12224)

---

### 2. 🤖 **Cloudflare Launches Clef 2 Decision Model on Workers AI**

*Cloudflare Developers · December 11, 2026*

**Bottom line:** Cloudflare introduced Clef 2 on Workers AI and published its open weights under an Apache 2.0 license, targeting structured classification, routing, and multi-image evaluation.

Built on a mixture-of-experts Qwen4 backbone with a 65,536-token context window, Clef 2 accepts text, JSON, and up to 32 images per request—up from four in the original Clef—while returning probability scores across predefined choices. Cloudflare priced the hosted model on Workers AI at $0.24 per million input tokens with no charge for output tokens and reported speedups of 1.9x to 2.7x over Clef on long-input benchmarks.

**Why it matters:** Separating structured decision scoring and multi-image triage from open-ended text generation gives engineering and operations teams a lower-cost, higher-throughput building block for document routing, compliance screening, and workflow automation.

🔗 [Read the full story](https://developers.cloudflare.com/changelog/post/2026-12-11-clef-2-workers-ai/)

## Key Takeaways

* Lightweight, specialized open-weight models—such as compact omnimodal and structured decision models—are expanding practical deployment options beyond massive general-purpose checkpoints.
* Quantization and speculative decoding continue to be paired with open-weight releases to make local and edge inference viable on tighter memory budgets.
* Structured probability outputs and multi-image batching are increasingly tailored to deterministic routing and verification steps in production pipelines.

## What to Watch

Watch how enterprises evaluate compact open-weight models like Kanana-2-o-1.3b and Clef 2 against proprietary frontier APIs on domain-specific accuracy, latency under load, and license terms before moving from pilots to production.