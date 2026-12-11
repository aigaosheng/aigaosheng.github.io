---

layout: post
title: "AI Research & Open-Source LLM Brief: Kakao Releases 1.3B On-Device Omni Model as Open Weights"
series: "AI Research & Open Source"
description: "Kakao releases open-weight Kanana-2-o-1.3B, Anthropic updates Model 7 risk assessments, Google launches Gemini Transcribe 1 and Live 1, and Grafana ships Gavel-1."
date: 2026-12-11 21:13:00 +0800
type: post
published: true
status: publish
categories: [briefing]
tags:

- AI Research
- Open Source AI
- LLM
keywords:
- kanana-2-o-1.3b open-weight model
- anthropic model 7 automated r&d
- gemini transcribe 1 and live 1
- grafana gavel-1 agent judge
permalink: /ai-research-open-source-llm-brief-2026-12-11/

---

# AI Research & Open-Source LLM Brief: Kakao Releases 1.3B On-Device Omni Model as Open Weights

**Today:** Kakao released 1.3-billion-parameter omni-modal model Kanana-2-o-1.3B on Hugging Face, while Anthropic raised automated R&D risk ratings for internal Model 7, Google introduced Gemini Transcribe 1 and Live 1, and Grafana Labs unveiled Gavel-1 and O11y-1 Flash.

## Top Stories

### 1. 🤖 **Kakao Releases 1.3B On-Device Omni Model as Open Weights**

*Hugging Face / Kakao Corp. · December 11, 2026*

**Bottom line:** South Korea's Kakao published open weights for Kanana-2-o-1.3B on Hugging Face, combining text, vision, and audio capabilities in a compact 1.3-billion-parameter architecture for edge and on-device execution.

Built on Kakao's kanana-2-1.3b-instruct model alongside tiny vision and audio encoders, Kanana-2-o-1.3B supports multi-speaker speech recognition for up to seven speakers and 20-minute recordings, streaming speech-to-text and translation, and text or speech tool calling. Kakao also released a 4-bit quantized variant and a DFlash2 speculative decoding draft model for vLLM serving under the commercially permissible Kanana Open License.

**Why it matters:** Compact multimodal models running locally reduce latency and keep sensitive voice or visual data on-device, which is directly relevant to regulated banking, customer service, and field workflows across Asia.

🔗 [Read the full story](https://huggingface.co/kakaocorp/kanana-2-o-1.3b)

---

### 2. 🔒 **Anthropic Raises Automated R&D Risk Rating After Model 7 Threshold Crossing**

*Anthropic · December 10, 2026*

**Bottom line:** Anthropic published updates to its alignment and AI R&D risk assessments after internal Model 7 crossed its automated R&D threshold, shifting catastrophic risk from automated AI R&D to "uncertain."

In updates tied to its August risk report, Anthropic documented pre-reinforcement-learning and pre-internal-deployment evaluations for Model 7 and noted heightened misalignment risk considerations relative to earlier precautionary baselines. Rather than treating AI R&D automation risk as low, the company now characterizes it as uncertain as it evaluates model capabilities and safeguards.

**Why it matters:** Frontier safety thresholds governing autonomous research and misalignment directly shape enterprise release timelines, model governance standards, and board-level risk oversight for organizations building on frontier AI systems.

🔗 [Read the full story](https://www.anthropic.com/news/risk-report-updates)

---

### 3. 🤖 **Google Launches Gemini Transcribe 1 and Gemini Transcribe Live 1**

*Google · December 10, 2026*

**Bottom line:** Google introduced Gemini Transcribe 1 for batch recordings up to eight hours and Gemini Transcribe Live 1 for real-time streaming audio across Google AI Studio and the Gemini API.

Gemini Transcribe Live 1 targets low-latency streaming across 88 languages for noisy calls and voice agents, while Gemini Transcribe 1 processes long-form audio with word-level timestamps and multi-speaker attribution. Developers can also supply custom vocabularies to improve accuracy on specialized terms, codes, and multilingual speech.

**Why it matters:** Higher-accuracy streaming and batch transcription lowers friction for voice-enabled customer support, call compliance archiving, and multilingual enterprise operations in global and Asia-Pacific markets.

🔗 [Read the full story](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-transcribe-1/)

---

### 4. 🤖 **Grafana Labs Introduces Open-Weight Gavel-1 Decision Models for AI Agents**

*Grafana Labs · December 10, 2026*

**Bottom line:** Grafana Labs launched Gavel-1—a specialized decision model family for grading AI agent sessions—alongside Apache 2.0 open-weight Gavel-1 Flash and Gavel-1 Nano releases.

Fine-tuned via LoRA on open-weight decision models using 455 synthetic sessions across 81 tasks, Gavel-1 evaluates agent outputs directly without lengthy chain-of-thought overhead to catch subtle behavioral failures when underlying tool calls succeed. On Grafana's internal JudgeBench evaluation, Gavel-1 scored 88.2 versus 66.0 for Haiku 5.5 at roughly a quarter of the estimated cost per session, while self-hostable Flash and Nano variants allow private in-infrastructure evaluation.

**Why it matters:** Self-hostable evaluation judges give enterprises a lower-cost, data-private way to audit autonomous agents before and during production deployment in high-stakes operational workflows.

🔗 [Read the full story](https://grafana.com/blog/introducing-gavel-1/)

## Key Takeaways

* **Small omni-modal and decision models are moving to self-hosted footprints:** Kakao's Kanana-2-o-1.3B and Grafana's Gavel-1 Flash/Nano emphasize compact memory footprints, quantization, and local deployment over massive centralized calls.
* **Agent evaluation is shifting toward dedicated judges:** Tool-call success alone is no longer enough to verify agent reliability, prompting specialized scoring models designed to spot quiet task failures.
* **Speech models are splitting by latency profile:** Google's separation of batch long-form transcription from real-time streaming reflects distinct engineering trade-offs between throughput, speaker tracking, and live responsiveness.

## What to Watch

* **Practical adoption of self-hosted agent judges:** Watch how engineering teams calibrate Gavel-1 Flash and Nano against domain-specific production logs before relying on automated session scoring.
* **Further disclosures on Model 7 evaluations:** Monitor Anthropic's follow-up safety reporting to see how automated R&D capabilities affect future training runs and governance controls.