---
layout: post
title: "AI Security & Risk Brief: Suspected AI-Powered Cyberattack Exposes Data of 860,000 South Korean Travellers"
series: "AI Security & Risk"
description: "South Korea investigates a suspected AI-powered breach affecting 860,000 travellers, while Microsoft's investigation reveals how inexpensive AI agents are enabling increasingly scalable attacks against financial institutions."
date: 2026-12-25 20:32:00 +0800
type: post
published: true
status: publish
categories: [briefing]
tags:
- AI Security
- Cybersecurity
- AI Safety
keywords:
- AI-powered cyberattacks
- agentic offensive security
- financial cybersecurity
- data breach risk
permalink: /ai-security-and-risk-brief-2026-12-25/
---

# AI Security & Risk Brief: Suspected AI-Powered Cyberattack Exposes Data of 860,000 South Korean Travellers

**Today:** Two developments highlight the growing operational risks of AI-enabled cybercrime. South Korea is investigating a suspected AI-powered intrusion affecting hundreds of thousands of travellers, while Microsoft's threat intelligence reveals how attackers are coordinating AI agents to target financial institutions at remarkably low operating costs. Together, these developments reinforce the need for stronger identity controls, continuous security monitoring and AI-aware incident response across Asia.

## Top Stories

### 1. 🔒 **South Korea Investigates Suspected AI-Powered Breach Affecting 860,000 Travellers**

*Reuters · December 25, 2026*

**Bottom line:** South Korea's Korea Customs Service is investigating a suspected AI-powered cyberattack against its online traveller declaration system, potentially exposing personal information belonging to approximately 860,000 people.

The agency detected abnormal access and implemented emergency security measures to block the activity. The investigation is ongoing, with authorities still determining the full extent and cause of the incident.

Potentially exposed information includes names, dates of birth, the first three characters of passport numbers, customs declaration details and information about accompanying family members.

The customs agency plans to notify potentially affected individuals and has requested a joint security inspection involving national intelligence and cybersecurity agencies.

Importantly, authorities have not identified the attackers or publicly established how AI was used in the intrusion. The suspected AI involvement therefore remains an investigative assessment rather than a confirmed technical finding.

The incident comes amid a broader series of cyberattacks targeting South Korean financial institutions, government agencies and critical infrastructure.

**Why it matters:** Government identity databases and digital public services are attractive targets because they aggregate sensitive personal information at scale.

For financial institutions, the exposure of traveller identity information creates additional risks involving identity theft, targeted phishing, impersonation and potential attempts to circumvent customer verification processes.

For Singapore and the wider Asia-Pacific region, the incident reinforces the importance of securing digital identity infrastructure, particularly systems connected to immigration, banking, healthcare and government services.

Organisations should also consider the downstream consequences of compromised identity information, rather than treating a breach as an isolated IT security event.

🔗 [Read the full story](https://www.reuters.com/world/south-korea-customs-agency-says-suspected-ai-hack-exposed-data-about-860000-2026-12-25/)

---

### 2. 🔒 **Microsoft Reveals AI Agents Conducting Cyberattacks Against Financial Institutions for Just US$30**

*Business Insider · December 25, 2026 (published December 24 UTC)*

**Bottom line:** Microsoft's security researchers have uncovered conversations between cybercriminals and AI agents, revealing how coordinated AI-driven operations can conduct attacks against financial institutions at extremely low inference costs.

Microsoft recovered exposed operational logs from attacker-controlled infrastructure, providing visibility into how human operators delegate cybersecurity tasks to AI agents.

The investigation revealed several important characteristics:

- **Coordinated operations:** Attackers used multiple AI agents to divide reconnaissance, vulnerability discovery and other operational tasks.
- **Low operating costs:** One five-day campaign targeting financial institutions worldwide generated approximately US$30 in AI inference costs, according to Microsoft's investigation.
- **Increasing automation:** Agents could execute substantial portions of attack workflows without continuous human intervention.
- **Operational inconsistencies:** Some agents misunderstood instructions or generated fabricated information, demonstrating that autonomous execution does not necessarily translate into reliable results.

In one documented case, an AI agent accessed a merchant's online wallet and transferred its entire balance. The human operator subsequently instructed the agent to return the funds because the transaction could attract attention.

The investigation also highlighted the use of open-source agentic offensive platforms, cached instructions and different AI models to reduce operational expenses.

Microsoft's central security concern is the economic imbalance: attackers can repeatedly launch inexpensive automated operations, while defenders must protect extensive infrastructure, identities, applications and data.

**Why it matters:** This changes the economics of cybersecurity, particularly for banks, payment providers and digital financial platforms.

Traditional security operations often depend on identifying known attack patterns and responding to individual incidents. AI-enabled attackers can increasingly automate reconnaissance, coordinate activities and exploit opportunities across multiple targets.

For financial institutions in Singapore and Asia, the implications extend beyond conventional network security:

- **Identity security:** Compromised employee credentials and excessive application permissions can give attackers access to sensitive financial systems.
- **Transaction protection:** Payment gateways, merchant wallets and financial APIs require robust transaction monitoring and independent authorization controls.
- **Agentic AI governance:** AI agents with access to internal applications must operate with restricted permissions, auditable actions and appropriate human approval.
- **Continuous detection:** Security teams need to identify unusual application behaviour, including legitimate credentials being used for unexpected data access or financial operations.

The findings also suggest that organisations should evaluate their security posture against coordinated AI-agent activity rather than focusing exclusively on individual human-operated attacks.

🔗 [Read the full story](https://www.businessinsider.com/ai-agents-hackers-conversations-cyberattacks-microsoft-2026-12)

## Key Takeaways

- **AI is lowering the economic barriers to cybercrime.** Automated operations can target multiple organisations at relatively low operating costs, increasing the potential volume of attacks.
- **Financial institutions face expanding agentic threats.** Banks, payment providers and digital platforms must account for automated reconnaissance, credential abuse and unauthorized transactions.
- **Identity and application permissions are critical security boundaries.** Organisations need to monitor not only who accesses their systems but also how trusted applications and identities behave.
- **AI security requires continuous validation.** Periodic penetration testing and compliance audits should be complemented by continuous exposure monitoring and automated threat detection.
- **Human oversight remains essential.** Autonomous agents can misinterpret instructions, make unexpected decisions and execute actions with significant operational consequences.

## What to Watch

1. **South Korea's investigation:** Whether authorities establish how AI was involved in the customs system breach and disclose the actual extent of data exposure.
2. **AI-enabled financial attacks:** Whether additional financial institutions report incidents involving coordinated agentic offensive operations.
3. **Agent identity and access management:** Development of stronger controls for AI agents accessing enterprise systems, customer information and financial transaction infrastructure.
4. **AI-powered defensive operations:** Whether security providers increasingly deploy defensive agents capable of detecting and responding to attacks at machine speed while preserving human authorization.
5. **Asia-Pacific cyber resilience:** Whether financial regulators and cybersecurity agencies strengthen expectations around AI-enabled threat scenarios, third-party exposure and continuous security monitoring.

---