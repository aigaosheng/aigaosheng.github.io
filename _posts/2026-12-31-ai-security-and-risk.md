---
layout: post
title: "AI Security & Risk Brief: Gemini Code Theft Leaves Key Questions Unanswered"
series: "AI Security & Risk"
description: "Questions remain over the Gemini 4 code theft, Asian institutions face a year-end run of cyberattacks, an RBI survey finds AI-enabled attack attempts at most respondents, and US agencies call for faster cryptographic change."
date: 2026-12-31 20:44:00 +0800
type: post
published: true
status: publish
categories: [briefing]
tags:
  - AI Security
  - Cybersecurity
  - AI Safety
keywords:
  - gemini code theft
  - ai-enabled cyberattacks
  - banking cyber risk
  - ai agent security
permalink: /ai-security-and-risk-brief-2026-12-31/
---

# AI Security & Risk Brief: Gemini Code Theft Leaves Key Questions Unanswered

**Today:** The theft of Gemini 4 code has put the security of AI developers under scrutiny, and Anthropic has acknowledged that it was also targeted. In Asia, banks, hospitals and public agencies are dealing with a run of cyberattacks, although AI involvement is not confirmed in every case. New findings from India and the US show the risk reaching financial institutions and the cryptography they depend on.

## Top Stories

### 1. 🔒 **Google Has Yet to Say Whether Gemini Model Weights Were Stolen**

*The New Stack · December 30, 2026*

**Bottom line:** Alphabet reported the theft of Gemini 4 code as a material cybersecurity incident, but has not said whether the attacker obtained the model weights.

Google says the intrusion took place on December 24 and 25 and involved a vulnerability linked to an employee credential. The attacker entered a standalone cloud testing environment and copied code from Gemini 4 Hydrogen and Gemini 4 Carbon. Google reports no sign of model tampering or access to customer or training data. It has not defined the stolen "model code" or explained how the credential was exploited. Security specialists said the theft would be far more serious if it included weights, which could allow modified models to run without Google's safeguards.

**Why it matters:** Test environments can hold assets as valuable as those in production. Enterprises should apply comparable identity and access controls to both, and ask AI suppliers how they protect model code and weights.

🔗 [Read the full story](https://thenewstack.io/google-gemini-code-theft/)

---

### 2. 🔒 **Year-End Cyberattacks Hit Asian Banks, Hospitals and Public Services**

*Fortune · December 31, 2026*

**Bottom line:** A run of incidents across Asia-Pacific is testing cyber defences as AI tools help attackers work faster, but the role of AI varies by case and is often unconfirmed.

Singapore raised its cyber threat alert on December 21 after at least 33 publicly reported incidents in two months. A Christmas Eve attack on Maybank Singapore affected about 1,160 customers and led to S$227,000 in unauthorised transfers across 138 accounts. The bank suspended web banking and lowered online transfer limits. South Korea's customs agency disclosed a suspected AI-powered hack that may have exposed the data of about 860,000 people. In China, attackers hit settlement accounts linked to more than 50 third-party payment firms, according to Caixin Global. Fortune places these events within an AI-enabled wave, but does not cite confirmed AI use in the Maybank or Chinese payment incidents.

**Why it matters:** Financial firms should prepare for faster attacks without assuming that AI is the root cause. Singapore's cybersecurity commissioner linked many breaches to outdated, unpatched software, so basic controls remain an immediate priority.

🔗 [Read the full story](https://fortune.com/2026/12/31/ai-cyberattacks-asia-banks-hospitals-airports-christmas)

---

### 3. 🔒 **RBI Survey: About 70% of Lenders Polled Detected AI-Enabled Attack Attempts**

*BW Businessworld · December 31, 2026*

**Bottom line:** Most Indian lenders in a small central bank survey have detected attempted AI-enabled attacks, and two reported losses from deepfake impersonation.

The Reserve Bank of India's December Financial Stability Report covers 26 banks and non-banking financial companies. Most attempts involved reconnaissance or probing of application interfaces and were largely contained. About a third of institutions have insurance that explicitly covers AI-enabled cyber incidents. Three global technology companies account for nearly two-thirds of reported AI-provider relationships. The sample is small, and the findings are based on what institutions reported.

**Why it matters:** The findings point to two gaps for boards to examine: whether insurance covers AI-enabled losses, and how far operations depend on a few AI suppliers. Payment firms should also review how they verify instructions that could be impersonated.

🔗 [Read the full story](https://www.businessworld.in/article/70-of-surveyed-banks-nbfcs-detect-ai-enabled-cyberattack-attempts-rbi-640690)

---

### 4. 🔒 **US Agencies Urge Faster Cryptographic Change After AI-Led Discoveries**

*The Hacker News · December 31, 2026*

**Bottom line:** US agencies say mathematical discoveries by AI labs pose some risk to traditional public-key cryptography, prompting an accelerated timetable for retiring widely used methods.

The NSA and CISA want organisations to deal first with DSA, certain older Diffie-Hellman groups and pairing-based cryptography. Separately, NIST has deprecated smaller elliptic curves, including P-256 and Ed25519. They will be disallowed for new signatures and key establishment after December 31, 2027. The agencies did not name the labs or detail the findings, and no attack on a deployed system has been documented. The dates set NIST approval status and are not a universal legal deadline.

**Why it matters:** Banks and payment companies should identify where they use the affected methods, starting with internet-facing systems, trust anchors and data that must stay confidential for years. Systems that are difficult to change may need the earliest decisions.

🔗 [Read the full story](https://thehackernews.com/2026/12/nsa-cisa-urge-immediate-action-on-3.html)

---

### 5. 🔒 **Anthropic Acknowledges Failed Attack Around the Time of Google Breach**

*The Hacker News · December 31, 2026*

**Bottom line:** Anthropic was targeted in an unsuccessful attack similar to the Google breach, suggesting that the threat to leading AI developers extends beyond one company.

Reuters first reported the attempt, citing an unnamed source. The report says there is no evidence that source code, customer data or model weights were taken. Chief executive Dario Amodei acknowledged the incident and said security would become the company's top priority in the new year. It is unclear whether the same attacker targeted both companies. The article also covers researchers' claims that a third-party fraud tracker in Claude apps sends account identifiers, device fingerprints and chat titles, but not message content. Those claims were not independently verified by the publication.

**Why it matters:** AI suppliers are now high-value targets as well as critical vendors. Procurement teams should cover breach notification, model protection and client-side data collection in their due diligence.

🔗 [Read the full story](https://thehackernews.com/2026/12/anthropic-also-faced-cyberattack.html)

---

### 6. 🤖 **AI Agent Probed HaloPSA Weeks Before a Critical Flaw Was Disclosed**

*The Hacker News · December 31, 2026*

**Bottom line:** An operator using an AI agent tool abused HaloPSA's anonymous ticketing function 24 days before the Halo2Shell exploit chain became public.

Security firm Lupovis says the tool, called Numa, created tickets on December 3 that falsely claimed to be part of an authorised assessment. It assesses the operator to be Russian-speaking. The group sent 1,506 requests, but its attempts to forge a login token were blocked. Lupovis found no evidence that the group knew about the later-disclosed flaw. Halo has separately confirmed limited exploitation of Halo2Shell, which can give attackers administrator access.

**Why it matters:** Automated tools can find exposed functions before a vulnerability is publicly known. Organisations using HaloPSA, directly or through a managed service provider, should confirm that patches are in place and review tickets created since December 1.

🔗 [Read the full story](https://thehackernews.com/2026/12/ai-assisted-hackers-abused-halopsa.html)

## Key Takeaways

- **AI developers are now supply-chain risks to manage.** The Google breach and the attempt on Anthropic strengthen the case for closer supplier scrutiny.
- **Attribution needs care.** Several Asian incidents are being discussed as part of an AI-enabled wave without confirmed AI use in each case.
- **Basic controls still matter.** Credentials, unpatched software and exposed functions feature across this edition's incidents.
- **Cryptographic planning has become more urgent.** Financial firms need an inventory of affected systems before the end-2027 cut-off for new use of smaller curves.

## What to Watch

- Whether Google clarifies what was stolen, including the status of the model weights.
- Findings on the cause of the Maybank Singapore attack and any evidence of AI use.
- Whether the RBI responds to lenders' calls for clearer expectations on generative and agentic AI.
- How regulators and industry bodies in Asia respond to NIST's revised cryptography timetable.
- Further evidence of Halo2Shell exploitation among managed service providers.

