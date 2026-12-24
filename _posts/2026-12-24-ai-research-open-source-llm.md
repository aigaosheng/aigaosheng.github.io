---
layout: post
title: "AI Research & Open-Source LLM Brief: Z.ai Opens GLM-5.4 Weights"
series: "AI Research & Open Source"
description: "Z.ai and Tencent release open weights under custom licences, Ant Group targets safer agents, and new benchmarks expose gaps in end-to-end agent work."
date: 2026-12-24 20:32:00 +0800
type: post
published: true
status: publish
categories: [briefing]
tags:
  - AI Research
  - Open Source AI
  - LLM
keywords:
  - glm-5.4 open weights
  - tencent hy4.1 flash
  - agent-venus ant group
  - ai agent benchmarks
  - open-weight model licensing
permalink: /ai-research-open-source-llm-brief-2026-12-24/
---

# AI Research & Open-Source LLM Brief: Z.ai Opens GLM-5.4 Weights

**Today:** Two Chinese labs released open weights within a day of each other, both under custom licences that restrict large model-hosting businesses. New research from Ant Group and Singapore's A*STAR focuses on making agents safer and more consistent, while two benchmarks show that agents still rarely finish complex work end to end.

## Top Stories

### 1. 🤖 **Z.ai Releases Open Weights for Its GLM-5.4 Flagship**

*Z.ai on Hugging Face · December 23, 2026*

**Bottom line:** Enterprises can now download and self-host Z.ai's flagship model, but its size and licence both need review first.

The repository lists about 754 billion parameters, and the configuration supports a context of roughly one million tokens. GLM-5.4 is Z.ai's first flagship on a "Loop Transformer" design, which passes data through a shared block of 28 layers twice. Z.ai says this delivers intelligence comparable to models with two to three trillion parameters. The model card gives no benchmark scores to support that claim.

The licence broadly permits commercial use and modification. The exception is any group that runs a model-as-a-service business and has more than US$1 billion in combined 12-month revenue. It must pass a Z.ai security review before any commercial use.

**Why it matters:** Self-hosting gives regulated firms more control over data and model versions. Large financial or technology groups should check whether any affiliate sells model access, because the revenue test covers affiliates too.

🔗 [Read the full story](https://huggingface.co/zai-org/GLM-5.4)

---

### 2. 🤖 **Tencent Opens Hy4.1 flash for Office and Computer-Use Tasks**

*Tencent on Hugging Face · December 24, 2026*

**Bottom line:** Tencent is offering a lower-cost open-weight model aimed at documents, spreadsheets, slides and desktop automation.

Hy4.1 flash has 220 billion total parameters, of which about 12 billion are active per token. It accepts text and images and supports a context of up to one million tokens. Tencent reports a 74.9% success rate on the OSWorld 2.1 computer-use benchmark, up 6.8 points from Hy4 flash. It says coordination across several applications and specialised professional workflows still need improvement.

Under the licence, model-as-a-service operators need separate permission once annual revenue exceeds US$50 million, or before use in a product with more than 100 million monthly users. Purely internal use is exempt if neither the model nor its outputs reach third parties.

**Why it matters:** The design targets routine back-office work, where cost per task often decides viability. The internal-use exemption is helpful, but firms that offer model access to clients should seek legal review.

🔗 [Read the full story](https://huggingface.co/tencent/Hy4.1-flash)

---

### 3. 🤖 **Ant Group Trains Agents to Respect Authorisation Limits**

*arXiv · December 24, 2026*

**Bottom line:** Ant Group's Agent-Venus research builds permission and risk boundaries into the model rather than relying only on external guardrails.

The paper describes two mixture-of-experts models, with 125 billion and 35 billion total parameters. Training uses paired scenarios that vary user intent, available evidence and permission, so the agent learns when to stop and when to proceed. The authors report that the larger model beat all evaluated baselines on 18 of 20 capability benchmarks, and that both models led on a 10-benchmark behavioural safety aggregate.

There is a trade-off. The [model card](https://huggingface.co/inclusionAI/Agent-Venus-125BA6B) shows the larger model scoring 39.7 on an over-refusal test, the lowest of the seven models listed. All results are the developer's own.

**Why it matters:** Knowing what an agent is authorised to do is a core control for payments, account servicing and operations. Buyers should test both unsafe actions and unnecessary refusals on their own workflows.

🔗 [Read the full story](https://arxiv.org/abs/2612.39625)

---

### 4. 📊 **WebsiteBench Finds Agents Struggle to Rebuild Working Software**

*arXiv · December 24, 2026*

**Bottom line:** Frontier agents can copy what a page shows far better than they can reproduce how an application behaves.

The benchmark gives agents 16 hours to explore a reference website and rebuild it without seeing the source code. It covers 70 sites and 46,916 hidden tests. Overall pass rates across eight models ranged from 7.3% to 26.1%. The top performer, Claude Opus 5.5, passed 71.2% of page-response tests but only 21.8% of interactive workflow tests.

The authors identify three recurring failures: too little exploration, not implementing behaviour the agent had observed, and stopping early with time remaining.

**Why it matters:** Attractive prototypes can hide missing logic. Teams using agents for legacy modernisation or front-end migration should base acceptance on workflow and data-persistence tests, not visual similarity.

🔗 [Read the full story](https://arxiv.org/abs/2612.39766)

---

### 5. 📊 **See2Work Shows a Wide Gap Between Partial and Complete Delivery**

*arXiv · December 24, 2026*

**Bottom line:** Agents met many individual requirements in professional tasks but rarely satisfied all of them.

See2Work contains 120 tasks across nine occupational domains. Each requires an agent to interpret images or video and produce a usable work product. Across nine model and harness combinations, 46.3% to 68.9% of scoring criteria were met. Only 2.5% to 11.7% of tasks met every criterion.

**Why it matters:** Average scores can overstate readiness for unattended work. In claims, onboarding or document review, one missed requirement can invalidate the output, so full-task completion is the more useful procurement metric.

🔗 [Read the full story](https://arxiv.org/abs/2612.39200)

---

### 6. 🔬 **A*STAR Team Turns Agent Memory Into Executable Rules**

*arXiv · December 24, 2026*

**Bottom line:** Singapore-based researchers propose that agents run their past experience as programs instead of rereading it as text.

The framework, Memory as Program, comes from authors at A*STAR and the National University of Singapore. It uses stored experience to calculate the value of possible actions and to determine which are admissible. The team reports 61.9% success on the WebArena benchmark with GPT-4o and 68.7% with GPT-5, and says it outperformed the memory-based baselines it tested. The code is public.

**Why it matters:** The authors say a memory's contribution can be traced to supporting records and operations. That could help firms explain agent decisions, although the published tests cover web tasks rather than regulated financial processes.

🔗 [Read the full story](https://arxiv.org/abs/2612.38570)

---

### 7. 🔬 **Ant Group Researchers Merge Specialist Models Without Retraining**

*arXiv · December 24, 2026*

**Bottom line:** CalibFlow combines several specialist models into one deployable model using a small amount of unlabelled prompt data.

The method comes from Ant Group, Renmin University of China and Shanghai Jiao Tong University. It works on specialists that share the same base model, and aims to keep general ability while absorbing skills such as document reading, chart reasoning and interface navigation. The authors tested suites of 4 to 16 specialists on Qwen3.5 and Gemma 4 models, and report consistent gains over competing merging methods.

**Why it matters:** Many enterprises maintain separate fine-tuned models for each task. Reliable merging could reduce serving costs, but a merged model should be revalidated because its behaviour may differ from each source model.

🔗 [Read the full story](https://arxiv.org/abs/2612.38977)

---

### 8. 🤖 **Alibaba-Linked Team Trains Live Audio-Video Assistants on Text Alone**

*arXiv · December 24, 2026*

**Bottom line:** Researchers taught a multimodal model when to speak and when to stay silent without using audio or video training recordings.

The Imagining method has a model treat successive text descriptions as if they were a live stream. The team, which includes researchers from Alibaba Token Hub and the Chinese University of Hong Kong, fine-tuned Qwen3-Omni on 36,000 text-only dialogues. The authors report that it beat four open-source streaming models on five of six benchmarks. The code is public.

**Why it matters:** Suitable recordings of live interactions are difficult to obtain. A text-based route could lower the barrier to building real-time service or monitoring assistants, subject to testing on real customer audio and video.

🔗 [Read the full story](https://arxiv.org/abs/2612.38500)

## Key Takeaways

- **Open weights do not mean unrestricted use.** GLM-5.4 and Hy4.1 flash both add conditions for larger model-hosting businesses, with very different revenue thresholds.
- **Completion matters more than average scores.** WebsiteBench and See2Work both show agents making partial progress but often failing the full task.
- **Agent control is moving into the model.** The Ant Group and A*STAR papers both address which actions an agent should be allowed to take.
- **Most performance figures are self-reported.** Independent testing should come before any production decision.

## What to Watch

- Independent evaluations of GLM-5.4, particularly Z.ai's comparison with much larger models.
- Whether other open-weight developers adopt revenue-based licence conditions for hosting providers.
- External replication of Agent-Venus safety results, including its rate of unnecessary refusals.
- Tests of executable agent memory in financial workflows that require audit trails.

---