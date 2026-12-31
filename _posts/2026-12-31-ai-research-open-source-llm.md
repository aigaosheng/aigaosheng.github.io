---
layout: post
title: "AI Research & Open-Source LLM Brief: China Telecom Opens Xing4.1-Flash Model Trained on Ascend Chips"
series: "AI Research & Open Source"
description: "China Telecom releases a 285-billion-parameter open-weight model trained on Ascend chips, Ant Group opens a faster-decoding vision-language model, and Alibaba launches hosted Qwen-Audio-4 speech models."
date: 2026-12-31 20:47:00 +0800
type: post
published: true
status: publish
categories: [briefing]
tags:
  - AI Research
  - Open Source AI
  - LLM
keywords:
  - open-weight models
  - china telecom xing4.1-flash
  - ant group llada3.0
  - qwen-audio-4 speech models
permalink: /ai-research-open-source-llm-brief-2026-12-31/
---

# AI Research & Open-Source LLM Brief: China Telecom Opens Xing4.1-Flash Model Trained on Ascend Chips

**Today:** Chinese developers lead this edition with three model releases. China Telecom and Ant Group have published large models under permissive licences, while Alibaba is offering its latest speech models only through hosted services. Many of the performance figures come from the developers, so buyers should test the models on their own workloads.

## Top Stories

### 1. 🤖 **China Telecom Releases a 285-Billion-Parameter Open Model Trained on Ascend**

*Pandaily · December 31, 2026*

**Bottom line:** China Telecom has released Xing4.1-Flash under the Apache 2.0 licence, giving enterprises another large open-weight option for coding and agent tasks.

The model has 285 billion parameters, of which 17 billion are active for each token, and supports a context of one million tokens. China Telecom says it was trained on 8,192 Ascend 910C chips using the MindSpore framework. Its published results show a score of 50 on Terminal-Bench 4.1, ahead of the DeepSeek and GLM models it was compared with. It trails DeepSeek slightly on two other tests. The model card combines leaderboard scores with internal evaluations, which limits direct comparison. At BF16 precision, the weights alone need about eight 80 GB GPUs.

**Why it matters:** The licence makes the model easier to consider for commercial self-hosting, but the hardware requirement will put it beyond many teams. The release also adds to the evidence that large models can be trained outside the most common chip and software stack. Buyers should confirm compatibility with their own serving systems.

🔗 [Read the full story](https://pandaily.com/china-telecom-xing4-1-flash-285b-ascend-open-weight-release)

---

### 2. 🔬 **Ant Group Opens a Vision-Language Model Designed for Faster Output**

*Pandaily · December 31, 2026*

**Bottom line:** Ant Group's inclusionAI team has released LLaDA3.0-Air-Preview under the MIT licence, with a decoding method it says more than triples speed on general tasks.

The model drafts several tokens in parallel, then checks them in a single pass, removing the need for a separate draft model. Against standard decoding on the same model, the team reports speed gains of 3.27 times on general tasks and 2.58 times on vision-language tasks. For agent tasks, it reports a gain of 2.44 times per model step. The team says results depend on workload, hardware and serving settings. Deployment requires a dedicated software branch and four GPUs. The team also advises users to check small labels, units and calculations in visual tasks.

**Why it matters:** Faster decoding could reduce response times in document processing and customer service. Financial firms should treat this as a preview: the team's own advice on checking figures is particularly relevant to invoices, statements and forms.

🔗 [Read the full story](https://pandaily.com/ant-group-inclusionai-llada3-air-preview-vision-language-model-open-source)

---

### 3. 💳 **Alibaba Launches Qwen-Audio-4 as a Hosted-Only Speech Family**

*MarkTechPost · December 31, 2026*

**Bottom line:** Alibaba's Qwen team has launched separate models for live conversation, transcription and speech generation, but has not released downloadable weights.

The transcription model covers 153 languages and the speech generation model covers 138. Live conversation is listed at US$0.039 per active minute, with background reasoning models billed separately. In blind listener voting run by Artificial Analysis, the speech generation model ranked first for provider voices, only four points ahead of its predecessor. Alibaba also claims first place on five of six measures of live conversation, but did not publish the individual scores.

**Why it matters:** Broad language coverage could suit multilingual contact centres in Asia. However, hosted-only access means customers need to assess data handling, regional availability and supplier dependence. Voice quality rankings also say little about accuracy on accented speech, financial terms or account details.

🔗 [Read the full story](https://www.marktechpost.com/2026/12/31/qwen-audio-4-live-asr-tts/)

## Key Takeaways

- **Permissive licences do not remove deployment costs.** Both open-weight releases need substantial GPU capacity, and Ant Group's model requires specialised serving software.
- **Efficiency is a competitive focus.** China Telecom activates a small share of its model for each token, while Ant Group is targeting faster decoding.
- **Openness varies by product.** Alibaba has kept its new speech models behind hosted services, while the other two developers have published weights.
- **Developer benchmarks are a starting point.** Mixed evaluation settings and undisclosed scores strengthen the case for in-house testing.

## What to Watch

- Independent tests of Xing4.1-Flash on coding and long-running agent tasks.
- Whether Ant Group's speed gains hold under production workloads with many simultaneous users.
- Whether mainstream serving tools add support for LLaDA3.0-Air-Preview without a dedicated branch.
- Whether Alibaba publishes detailed results for live conversation or releases weights for any Qwen-Audio-4 model.

