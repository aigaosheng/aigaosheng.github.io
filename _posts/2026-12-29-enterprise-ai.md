---
layout: post
title: "Enterprise AI Brief: Samsung Electronics Rolls Out Its First Workplace AI Agent"
series: "Enterprise AI"
description: "Samsung deploys its first workplace AI agent, AWS details OpenAI-powered managed agents, L&T plans a gigawatt-scale AI factory, and Coforge targets insurers."
date: 2026-12-29 20:01:00 +0800
type: post
published: true
status: publish
categories: [briefing]
tags:
  - Enterprise AI
  - Agentic AI
  - AI Agents
keywords:
  - samsung spica ai agent
  - amazon bedrock managed agents
  - ltn compute ai factory
  - insurance ai agents
  - enterprise ai governance
permalink: /enterprise-ai-brief-2026-12-29/
---

# Enterprise AI Brief: Samsung Electronics Rolls Out Its First Workplace AI Agent

**Today:** Samsung Electronics is putting a task-performing agent in front of employees in its devices business, while AWS has set out how OpenAI-powered agents can run under a customer's own cloud controls. In India, L&T is planning large-scale AI capacity with Nvidia's backing, and Coforge is packaging agents for insurers. The common thread is control: who approves an agent's actions, where it runs and how its work is recorded.

## Top Stories

### 1. 🤖 **Samsung Electronics Deploys SPICA, Its First Workplace AI Agent**

*Seoul Economic Daily · December 29, 2026*

**Bottom line:** Samsung has moved from AI that answers questions to an agent that carries out work, with deployment under way across its Device eXperience (DX) division.

SPICA was announced on the division's intranet in early December, according to the report. The division covers smartphones, televisions and home appliances. The agent comes as a desktop application for file tasks on PCs and as a browser extension for web-based work.

Samsung had previously relied mainly on its in-house Gauss model, partly for security reasons, before adopting Gemini, Claude and ChatGPT in June. SK already offers its A.X Biz agent across affiliates, and LG Electronics is developing its LGenie chatbot into an agent platform. The report gives no usage, cost or productivity figures for SPICA.

**Why it matters:** Desktop and browser agents can work across existing applications without waiting for each system to be rebuilt. They also act with an employee's reach, so banks and payment firms considering similar tools should settle access limits, approval steps and activity logs before a wide release.

🔗 [Read the full story](https://en.sedaily.com/business/2026/12/29/samsung-electronics-rolls-out-first-workplace-ai-agent)

---

### 2. 🤖 **AWS Details How OpenAI-Powered Agents Run Under Customer Controls**

*AWS Machine Learning Blog · December 28, 2026*

**Bottom line:** AWS has published a detailed guide to Amazon Bedrock Managed Agents for OpenAI, a preview service that runs OpenAI's Codex agent loop while customers choose where commands are executed.

The preview first opened in September, so the new element is the technical and governance detail. Model inference and session state stay on Amazon Bedrock. Local tools can run on self-hosted infrastructure or on AWS's AgentCore runtime.

Access depends on AWS role-based credentials, and CloudTrail records API calls. Detailed session events are not logged by default: customers must enable them, and charges apply. Session data remains in the chosen region until it is deleted. There is no separate service fee during the preview, although model and infrastructure charges still apply.

**Why it matters:** Regulated firms can assess OpenAI-based agents using identity, encryption and audit tools they may already operate. Two points need early attention: the optional logging of session events, and retention that continues until someone deletes the session. Asia-based teams should also confirm regional availability, as the post refers only to selected regions.

🔗 [Read the full story](https://aws.amazon.com/blogs/machine-learning/introducing-amazon-bedrock-managed-agents-for-openai-preview/)

---

### 3. 🌐 **L&T Plans a Gigawatt-Scale AI Factory in India With Nvidia as an Investor**

*Inc42 · December 29, 2026*

**Bottom line:** Larsen & Toubro is entering the AI compute market through LTN Compute, which plans to sell capacity, cloud, software and managed services to Indian and international customers.

Nvidia agreed to invest ₹218.6 crore for a 14.04% stake. L&T's digital infrastructure arm, Vyoma.AI, agreed to invest ₹1,238.5 crore and would hold the remaining 85.96%.

LTN Compute already has an order from Together AI for a deployment at Vyoma.AI's Chennai data centre, which has capacity for 10,000 Nvidia B300 GPUs. L&T has not disclosed a location or commissioning date for the proposed gigawatt-scale facility.

**Why it matters:** More capacity in India could widen hosting options for companies with regional operations or data-location requirements. With no timeline available, buyers should treat the larger facility as a longer-term prospect and base near-term plans on capacity that is contracted and operating.

🔗 [Read the full story](https://inc42.com/buzz/lt-sets-sights-on-gigawatt-scale-ai-facility-with-nvidia-backing/)

---

### 4. 📊 **Cisco, Fujitsu and Palo Alto Networks Show Different Routes to Internal AI Adoption**

*SDxCentral · December 29, 2026*

**Bottom line:** Large technology companies are expanding internal AI use, but their approaches to suppliers, access and controls differ markedly.

Fujitsu is taking a multi-vendor approach. It is first introducing OpenAI and Anthropic tools to about 100,000 group employees, testing its safe-use frameworks before offering related services externally.

Cisco has built OpenAI's Codex into production engineering. A Splunk executive said the tool had saved more than 1,500 engineering hours and cut build times by 20%. Palo Alto Networks says about 6,000 developers use AI, with staff required to use approved enterprise models rather than public chatbot versions. These are company statements, not independently verified results.

**Why it matters:** Fujitsu's sequence offers a useful template: test controls on the internal workforce, then take the service to clients. Cisco's figures relate to engineering, so financial institutions should not assume similar gains in operations, compliance or customer service without their own baseline measurements.

🔗 [Read the full story](https://www.sdxcentral.com/analysis/behind-the-tokens-how-infra-leaders-are-using-frontier-ai-models/)

---

### 5. 💳 **Coforge Packages AI Agents for Insurance Product Launches**

*Analytics India Magazine · December 29, 2026*

**Bottom line:** Coforge has introduced an agent-based offering to help property, casualty and specialty insurers launch products in new states and markets.

The offering combines NEXA, the company's insurance agent platform, with Nuuron, its enterprise AI suite. NEXA supplies insurance knowledge drawn from regulatory and industry sources, while Nuuron provides the governance layer.

Outputs can be traced to their sources and need approval from the insurer's experts. Coforge says the system works with existing core platforms and reduces launch time and cost. The article does not quantify those savings or name a customer.

**Why it matters:** Product launches involve repeated regulatory and configuration work, which makes them a plausible use for supervised agents. Insurers operating across Asia's varied regulatory regimes should ask for evidence of local rule coverage, reference customers and measured reductions in launch time.

🔗 [Read the full story](https://analyticsindiamag.com/ai-news/coforge-launches-agentic-ai-solution-to-speed-up-insurance-product-rollouts)

## Key Takeaways

- **Agents are reaching everyday work.** Samsung's rollout covers routine PC and browser tasks, extending agent use beyond software development.
- **Control is part of the product.** AWS emphasises identity and logging, while Coforge emphasises source tracing and expert approval.
- **Evidence still trails deployment.** Samsung's reported rollout and Coforge's launch come without measured outcomes, and Cisco's gains are self-reported.
- **Location matters.** Execution environment, data region and local compute capacity are becoming practical selection criteria for enterprise AI buyers.

## What to Watch

- **Samsung:** Adoption or productivity data from SPICA, and any extension beyond the DX division.
- **AWS:** General availability, pricing after the preview and wider regional access for Bedrock Managed Agents.
- **L&T:** A site, financing plan and commissioning date for the gigawatt-scale facility.
- **Huawei Cloud:** Its AgentArts enterprise agent platform is [scheduled for commercial release outside China on December 30](https://fintechnews.sg/143804/ai/huawei-cloud-agentarts-ai-agents-apac-singapore/), following its Asia-Pacific launch in Singapore.

---