---
layout: post
title: "AI Security & Risk Brief: Banks Face AI-Fuelled Cyberattacks as Financial Sector Threats Escalate"
series: "AI Security & Risk"
description: "AI-enabled cyberattacks are raising concerns across global banking, while Mercor confirms another security breach and OpenAI demonstrates adaptive AI-assisted vulnerability exploitation."
date: 2026-12-18 21:22:00 +0800
type: post
published: true
status: publish
categories: [briefing]
tags:
- AI Security
- Cybersecurity
- AI Safety
keywords:
- ai-powered cyberattacks
- financial sector cybersecurity
- agentic cyber threats
- ai vulnerability exploitation
- enterprise security risk
permalink: /ai-security-and-risk-brief-2026-12-18/
---

# AI Security & Risk Brief: Banks Face AI-Fuelled Cyberattacks as Financial Sector Threats Escalate

**Today:** AI-enabled cyber threats are becoming a more pressing concern for financial institutions. New reporting highlights suspected state-backed attacks against major US banks, another security incident at AI data provider Mercor, and research demonstrating how AI can adapt software exploits to changing system conditions. Together, these developments reinforce the need for stronger identity controls, continuous vulnerability assessment and security monitoring across AI supply chains.

## Top Stories

### 1. 🔒 Major US banks face increasingly sophisticated AI-powered cyberattacks

*The Wall Street Journal · December 18, 2026*

**Bottom line:** Major US banks are confronting increasingly sophisticated cyberattacks that executives believe are being accelerated by artificial intelligence, with several institutions suspecting involvement by China and other state-backed actors.

According to people familiar with the matter, several major banks have internally assessed that foreign state actors are likely responsible for a significant proportion of recent attacks. The suspected primary objective appears to be intelligence gathering about the US financial system, although the potential for disruption during geopolitical conflicts is also a concern.

The reporting highlights a changing threat environment in which attackers can potentially use AI to accelerate reconnaissance, identify vulnerabilities and coordinate more sophisticated operations. Russia and North Korea have also been associated with some suspected activities.

Financial institutions are responding by strengthening defensive capabilities and increasing cybersecurity investment. However, more frequent vulnerability discovery and remediation can also introduce operational challenges for complex banking infrastructure.

**Why it matters:** Banks, payment processors and financial infrastructure providers face risks extending beyond conventional data breaches. Intelligence gathering, operational disruption and potential manipulation of financial infrastructure could have systemic implications.

For Singapore and Asian financial institutions, the developments reinforce the importance of strengthening threat intelligence sharing, protecting critical infrastructure and incorporating AI-enabled attack scenarios into operational resilience exercises.

🔗 [Read the full story at The Wall Street Journal](https://www.wsj.com/finance/banking/banks-facing-ai-fueled-cyberattacks-suspected-from-china-state-actors-043d9930)

---

### 2. 🔒 AI data provider Mercor confirms second cyberattack, raising concerns over AI supply-chain security

*Reuters · December 18, 2026*

**Bottom line:** AI training-data provider Mercor has confirmed another cyberattack, marking its second reported security incident this year and highlighting the exposure of organisations operating within the AI development supply chain.

CEO Brendan Foody said the latest incident was discovered in late November and affected limited parts of the company's infrastructure. The company reported containing the unauthorised activity within 24 hours.

Mercor temporarily paused a small number of customer projects while conducting security reviews and expected most affected projects to resume shortly.

The incident follows earlier reporting that Anthropic had suspended work with Mercor. Forbes also reported that Google had paused its engagement with the company and that other prominent AI customers could have been affected. The precise scope of customer exposure has not been publicly established.

Mercor provides subject-matter expertise used by technology companies to train, test and improve AI models and agents. Its role makes third-party security particularly important because sensitive training materials, operational data and customer workflows can pass through external suppliers.

**Why it matters:** AI supply-chain security is becoming a strategic enterprise risk. Organisations must assess not only the security of their own models and infrastructure but also the contractors, data providers and evaluation platforms involved in AI development.

Financial institutions and enterprises should strengthen third-party risk assessments, establish clear incident notification requirements and understand whether external AI suppliers can access confidential datasets, model artefacts or customer information.

🔗 [Read the full story at Reuters](https://www.reuters.com/legal/litigation/ai-startup-mercor-confirms-second-cyberattack-this-year-after-anthropic-pause-2026-12-17/)

---

### 3. 🤖 OpenAI demonstrates AI-assisted exploitation that adapts to changing software conditions

*The Times of India · December 18, 2026*

**Bottom line:** OpenAI's cybersecurity research demonstrates how an AI model can adapt an exploit to changing system conditions, highlighting why conventional vulnerability assessments may underestimate certain software risks.

In research published on December 15, OpenAI described an experiment involving GPT-6 Cyber and an NGINX HTTP/2 vulnerability, CVE-2026-123007.

The model achieved code execution in every observed test run against a heavily loaded Rocky Linux server, while a conventional pre-written exploit failed under the same conditions.

The technique involved examining information returned by the running system and adapting the exploitation approach to changing memory conditions. OpenAI described this as dynamic weird machine programming.

The research also discusses the importance of AI-assisted security testing. F5 confirmed that the affected NGINX configurations could experience a heap buffer overflow, with remote code execution possible under certain conditions.

F5 released fixes in NGINX Open Source versions 1.30.7 and 1.31.9. Organisations running affected installations should prioritise security updates, particularly for internet-facing infrastructure.

Importantly, the demonstration was conducted in a specific test environment. It does not establish that the technique works against arbitrary software or that the demonstrated approach has been used in real-world attacks.

**Why it matters:** AI-assisted exploitation introduces additional uncertainty into traditional vulnerability prioritisation. A vulnerability that appears difficult to exploit using a fixed proof of concept may become more accessible when an adaptive AI system can respond to changing runtime conditions.

Security teams should combine conventional vulnerability scanning with AI-assisted penetration testing, continuous patch management and runtime monitoring. Vulnerability prioritisation should also consider demonstrated exploitability rather than relying exclusively on static severity scores.

🔗 [Read the full story at The Times of India](https://timesofindia.indiatimes.com/technology/aiq/openai-demonstrates-how-ai-can-adapt-cyberattacks-to-exploit-software-flaws-in-real-time/articleshow/136824127.cms)

---

## Key Takeaways

- **Financial institutions face a changing threat landscape:** AI-assisted reconnaissance and exploitation could increase the speed and scale of attacks against banks and financial infrastructure.
- **AI supply-chain security deserves greater attention:** The Mercor incident highlights the risks associated with third-party providers handling sensitive AI development workflows and datasets.
- **Traditional vulnerability assessments may be insufficient:** Adaptive AI exploitation demonstrates why security teams should evaluate vulnerabilities under realistic runtime conditions.
- **Identity and access management remain fundamental:** API credentials, service accounts, third-party access and privileged identities require continuous monitoring and tighter restrictions.
- **Defensive AI needs appropriate governance:** AI-assisted security tools can improve detection and response, but their deployment also requires access controls, human oversight and auditable execution.

## What to Watch

1. **Banking-sector threat intelligence:** Whether financial institutions and regulators disclose further evidence of AI-assisted attacks, particularly those involving critical financial infrastructure.
2. **AI supplier security:** Whether Mercor provides additional details about the incident, affected customers and remediation measures.
3. **Adaptive exploitation capabilities:** Whether AI-assisted vulnerability research leads to changes in vulnerability scoring, patch prioritisation and security testing practices.
4. **Digital asset infrastructure:** Whether AI-driven attacks increasingly target API credentials, automated transaction systems and institutional crypto wallets.
5. **Singapore and Asia:** How MAS-regulated financial institutions incorporate AI-enabled cyber threats into technology risk management, third-party assessments and operational resilience programmes.

## MY TAKE

The important development is not simply that attackers are using AI. It is that AI is changing the economics and operational speed of cybersecurity.

Three areas deserve particular attention.

First, financial institutions should treat identity and API security as critical financial controls, not merely IT configuration issues. A compromised service account or API credential can provide direct access to sensitive systems and financial operations.

Second, enterprise AI supply chains need security controls comparable to those applied to core infrastructure. Training-data providers, model evaluation platforms, external agents and development environments can all become potential entry points.

Third, defensive capabilities must evolve from periodic vulnerability assessments towards continuous, intelligence-driven security testing. AI can help defenders identify weaknesses, but organisations need controlled execution environments, clear authorisation boundaries and human approval for consequential actions.

For financial institutions in Singapore and across Asia, the strategic priority should be to integrate cybersecurity, fraud detection, identity governance and operational resilience into a unified defence framework.

The emerging challenge is not just defending against more sophisticated attacks. It is maintaining control when both attackers and defenders can operate at machine speed.

