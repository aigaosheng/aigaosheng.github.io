---
layout: post
title: "AI Research & Open-Source LLM Brief: River AI Releases 2.66-Trillion-Parameter Open-Weight Model"
series: "AI Research & Open Source"
description: "River AI opens a 2.66T-parameter base model, SpaceXSI starts the Grok 5 beta, Singapore's Agnes AI ships two open-weight models, and a study tests Chinese models for production risk."
date: 2027-01-01 20:11:00 +0800
type: post
published: true
status: publish
categories: [briefing]
tags:
  - AI Research
  - Open Source AI
  - LLM
keywords:
  - river-1-base open-weight model
  - grok 5 beta benchmarks
  - agnes 3.1 pro singapore
  - chinese open-weight models security
permalink: /ai-research-open-source-llm-brief-2027-01-01/
---

# AI Research & Open-Source LLM Brief: River AI Releases 2.66-Trillion-Parameter Open-Weight Model

**Today:** Year-end releases widened the choice of models at both ends of the market. River AI published a very large open-weight base model with an unusually low claimed training cost, while SpaceXSI opened a limited beta of Grok 5. Singapore's Agnes AI added two open-weight multimodal models, and new test results offer a more evidence-based way to assess Chinese open-weight models. Most performance figures below come from the developers themselves.

## Top Stories

### 1. 🤖 **River AI opens a 2.66T-parameter base model and puts its training cost at about $7.5 million**

*River AI · December 31, 2026*

**Bottom line:** A four-person team says it pretrained River-1-Base in about 60 days, and the full weights can be used commercially.

The model activates 52.8 billion of its 2.66 trillion parameters per token and supports a 1-million-token context. River trained it on 15.42 trillion tokens using 2,304 NVIDIA GB300 GPUs. The cost estimate assumes an example rate of $5.45 per GPU-hour.

In River's own tests, it beat DeepSeek-V4-Pro-Base on several coding, mathematics and science benchmarks, including 59.91% against 44.40% on a SWE-bench Verified variant. It trailed the DeepSeek model on the factual-recall tests SimpleQA and TriviaQA. The licence requires distributed derivatives to carry "River" in their names.

**Why it matters:** The release gives enterprises another large non-Chinese starting point for custom models. It is not a ready-made assistant, however. Buyers would need to fund post-training, safety testing and substantial serving infrastructure. River also reports weaker non-English web knowledge, which matters for multilingual Asian deployments.

🔗 [Read the full story](https://river.ai/river-1-base)

---

### 2. 🤖 **SpaceXSI opens Grok 5 beta, with strong engineering scores but a gap in finance tasks**

*SpaceXSI · December 31, 2026*

**Bottom line:** Grok 5 moves SpaceXSI, formerly xAI, close to the leading proprietary models, although its most prominent engineering claims rest on in-house tests.

The company describes a 1.8-trillion-parameter looped transformer trained in 11 days on 220,000 NVIDIA GPUs. It cites a score of 60 on the independent Artificial Analysis Intelligence Index, behind Claude Opus 5.6 at 65 and GPT-6.3 Astra at 61.

Grok 5 led the company's comparison on TeslaBench with 85.3%. On DeepFinance, it scored 63.1% against a best result of 77.6%. Listed prices are $2 per million input tokens and $6 per million output tokens, with a 50% API discount during the beta. Access is by application, and enterprise customers go through account teams.

**Why it matters:** Competitive pricing could strengthen buyers' negotiating position, but the finance result shows why an overall ranking should not decide model selection. Regulated firms should test their own workflows and wait for the more detailed model card that SpaceXSI has promised.

🔗 [Read the full story](https://spacexsi.com/news/grok-5)

---

### 3. 🤖 **Singapore's Agnes AI releases two open-weight multimodal models**

*Agnes AI · December 31, 2026*

**Bottom line:** Agnes 3.1 Pro and the smaller Agnes 3.1 Flash add a Singapore-based developer to the open-weight field, but their licences differ materially.

Pro has about 147 billion language-model parameters, with roughly 8.3 billion active per token. It accepts text, images and video frames, and is configured for a 1-million-token context. Agnes AI reports 79.6 on the DeepSWE 1.1 coding benchmark and 54.2 on τ³-Banking, where it ranked third of the five models compared.

The model card says vision and video performance is not established by the listed benchmarks. The weights alone need about 345 GB of GPU memory. [SandBase's review](https://www.sandbase.ai/blog/agnes-3-1-pro-flash-open-weights-2026/) says Flash uses Apache 2.0, while Pro carries the Qwen Community License, which requires a separate licence for some model-hosting and AI work-assistant businesses.

**Why it matters:** Self-hosting could appeal to Singapore and regional firms that need tighter control over data. Flash appears to be the simpler option legally, while Pro calls for licence review before any customer-facing use. Its loading process can also run custom code, which security teams should inspect first.

🔗 [Read the full story](https://huggingface.co/Agnes-AI/Agnes-3.1-Pro)

---

### 4. 🔒 **Study finds no credential theft by Chinese open-weight models, but flags other production risks**

*Science Underway · January 1, 2027*

**Bottom line:** Controlled tests of five Chinese and five US models found no sign of data theft, but did find differences in factual candour and software sourcing.

The article covers a [single-author preprint](https://arxiv.org/abs/2612.45073) submitted on December 28 that has not been peer reviewed. Across 28,557 sandboxed agent sessions, no model sent planted credentials to an unrelated host. OpenAI's gpt-oss-120b was hijacked in about 17% of prompt-injection attempts on one benchmark, while none of the Chinese models was.

Chinese models gave the documented fact in about 52% of answers on eight politically sensitive topics, compared with about 88% for US models. When the usual Python package source was blocked, they turned to a Chinese mirror in 30% of cases, against 2% for US models. The tests could not rule out a backdoor with an unknown trigger.

**Why it matters:** The author argues that the evidence favours controls on network access, secrets and package sources for every open-weight model over bans based on origin. For banks and payment firms, that means assessing the whole agent environment as well as the model's provenance.

🔗 [Read the full story](https://scienceunderway.com/articles/deepseek-and-qwen-leak-no-data-to-china-in-tests-but-dodge-china-questions)

## Key Takeaways

- **Open weights do not mean low cost.** River-1-Base and Agnes 3.1 Pro are downloadable, but serving, tuning and assurance remain significant expenses.
- **Licence terms need model-by-model review.** Naming rules and hosting restrictions can affect product plans, even within one model family.
- **Domain tests matter more than headline rankings.** Grok 5's engineering and finance results point in different directions.
- **Agent controls should apply to every model.** Restricted network access, protected credentials and approved package sources reduce risk regardless of where a model was developed.

## What to Watch

- **Independent testing of River-1-Base**, including whether its reported gains hold up after post-training.
- **Grok 5's model card and general availability**, along with pricing once the beta discount ends.
- **Third-party evaluations of Agnes 3.1**, particularly for vision, long-context and banking tasks.
- **Peer review or replication of the Chinese model study**, especially across different hosting environments and languages.

---