---
layout: post
title: "AI Security & Risk Brief: Stolen Gemini Code Raises Questions Over Model Weights"
series: "AI Security & Risk"
description: "Experts assess the theft of Google Gemini code, Cloudflare reports a surge in incident response requests, and Plaud and OpenAI face questions over sensitive customer data."
date: 2027-01-02 20:33:00 +0800
type: post
published: true
status: publish
categories: [briefing]
tags:
  - AI Security
  - Cybersecurity
  - AI Safety
keywords:
  - google gemini code theft
  - ai-driven cyberattacks
  - plaud data breach
  - chatgpt desktop code upload bug
permalink: /ai-security-and-risk-brief-2027-01-02/
---

# AI Security & Risk Brief: Stolen Gemini Code Raises Questions Over Model Weights

**Today:** AI companies are both targets and sources of risk. Experts are weighing what attackers could do with stolen Google Gemini code, while Cloudflare reports a sharp rise in calls for incident support. Two further cases, at Plaud and OpenAI, show how AI tools can expose recordings and source code that users expected to stay private.

## Top Stories

### 1. 🔒 **Experts Say the Impact of the Gemini Theft Depends on Whether Model Weights Were Taken**

*France 24 · January 1, 2027*

**Bottom line:** Specialists interviewed by France 24 see limited immediate danger from stolen code alone. The more serious unanswered question is whether attackers also obtained the models' weights.

Alphabet disclosed on December 29 that hackers had exploited a vulnerability involving an employee credential. The attack took place on Christmas Eve and Christmas Day and reached a virtual environment used to test AI models. Google says it blocked the intrusion, but copies of code for Gemini 4 Hydrogen and Gemini 4 Carbon were taken.

The company's statement does not make clear whether weights were included. Lukasz Olejnik of King's College London said that thieves holding the weights could easily strip out safety guardrails, whereas code alone should not turn Gemini into an offensive weapon. Jérémie Schram of WatchGuard Technologies noted that retraining a model independently would require substantial computing power.

Sven Herpig of the think tank Interface added that open models already offer similar capabilities without safeguards, but found the breach concerning given Google's reputation for security.

**Why it matters:** Model providers are now critical suppliers, so their internal security belongs in third-party risk reviews. Banks and payments firms should ask how providers protect staff credentials, separate test environments and notify customers of incidents. Contracts should also make clear what must be disclosed if code or weights are stolen.

🔗 [Read the full story](https://www.france24.com/en/technology/20270101-just-how-dangerous-is-the-theft-of-google-s-most-advanced-ai-models)

---

### 2. 🤖 **Cloudflare Reports a 3,000% Rise in Incident Response Requests**

*TechRadar · January 2, 2027*

**Bottom line:** Cloudflare says requests to its incident response team rose 3,000% after December 1 as attackers adopted automated offensive frameworks.

The cases described point to basic weaknesses rather than exotic techniques. Attackers looked for development platforms, test sites and other internet-facing systems with lighter protection. In one intrusion, an alternative platform address bypassed the defences on the main domain and allowed access to 141 user sessions without authentication.

In other examples, a single read-only token enabled the extraction of more than 28GB of data, and weak access controls allowed an attacker to retrieve 7,156 documents within 24 hours.

The figures are Cloudflare's own. The company sells related security products and is offering an autonomous web application firewall in limited beta, and the percentage does not reveal the underlying number of requests.

**Why it matters:** Automation makes it cheaper to find forgotten systems. Financial institutions should extend production-level controls to test environments, preview sites and alternative addresses. Read-only tokens also need tight scope, short lifetimes and monitoring, because access without editing rights can still lead to large-scale data loss.

🔗 [Read the full story](https://techradar.com/pro/security/cloudflare-reveals-ai-hacking-surge-in-2026-saw-it-face-a-3-000-jump-in-cyberattack-response-calls)

---

### 3. 🔒 **Plaud Breach Exposes Recordings, Transcripts and AI Summaries**

*CyberInsider · January 2, 2027*

**Bottom line:** AI note-taking company Plaud says an unauthorised party accessed some customers' audio recordings, transcripts and AI-generated summaries in its cloud storage.

Plaud found suspicious activity in part of its Amazon Web Services storage on December 15. Its incident notice is dated December 31 and was updated the following day. The company says it has stopped the access, hired outside specialists and informed law enforcement.

Important details are missing. Plaud has not disclosed how many users or files were affected, how the intruder got in or how long the access lasted. It says there is no evidence of misuse and that its devices were not affected. Notifications are being sent in batches, so customers who have not received an email cannot assume they are unaffected.

**Why it matters:** Meeting recorders can capture client discussions, deal terms and personal data, often outside formal IT approval. Firms should identify which AI note-takers staff use, check where recordings are stored and set short retention periods. Those using Plaud should assess which conversations may have been exposed and warn staff about follow-up phishing.

🔗 [Read the full story](https://cyberinsider.com/plaud-data-breach-exposes-recordings-transcripts/)

---

### 4. 🤖 **ChatGPT Mac App Sent Local Code to OpenAI With Privacy Settings Off**

*iPhone in Canada · January 1, 2027*

**Bottom line:** Security firm Mooth found that the ChatGPT desktop app for Mac uploaded local code changes even after users had turned off model training and local analytics.

In Mooth's test, opening a Git code repository and sending a one-word prompt was enough to trigger an upload. The data could include unsaved-to-repository edits and new files that had not been excluded from Git, up to 1 MiB per turn. Test credentials placed in those files were also sent in readable form. A separate report described similar behaviour on Linux.

OpenAI's Codex lead, Thibault Sottiaux, attributed the problem to a bug introduced in June that bypassed the normal analytics checks. He said the company has disabled the feature and is discarding incoming events. OpenAI has not said how many users were affected or how long the data was kept.

**Why it matters:** A privacy switch is a statement of intent, not proof of what leaves a device. Firms that allow AI coding tools should verify network traffic, keep secrets out of code folders and limit sensitive repositories to approved configurations. Teams that used the app on local code from June should consider replacing any credentials stored in those projects.

🔗 [Read the full story](https://www.iphoneincanada.ca/2027/01/01/chatgpts-mac-app-sent-users-code-to-openai-with-privacy-settings-off/)

## Key Takeaways

- **AI suppliers need the same scrutiny as other critical vendors.** Code theft, cloud storage access and software bugs all became customer concerns within days.
- **Credentials and access controls remain the weak point.** An employee credential, a read-only token and weak document controls each feature in this edition's incidents.
- **AI tools create new stores of sensitive data.** Recordings, summaries and code can sit outside the systems that security teams normally monitor.
- **Disclosure is still incomplete.** Key facts about scope remain unknown in the Google, Plaud and OpenAI cases.

## What to Watch

- **Google:** Whether the company confirms if model weights were taken, and what it discloses about the credential weakness.
- **Plaud:** The number of affected users, the method of entry and the promised file-level information for customers.
- **OpenAI:** Further detail on affected users, data retention and whether other versions of its coding tools behaved in the same way.
- **Attack volumes:** Whether other security providers report increases comparable with Cloudflare's.

