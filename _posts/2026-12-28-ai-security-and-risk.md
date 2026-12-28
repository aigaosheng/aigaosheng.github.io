---
layout: post
title: "AI Security & Risk Brief: AI-Assisted Hackers Reportedly Hit 50-Plus Chinese Payment Firms"
series: "AI Security & Risk"
description: "Reported AI-assisted attacks on Chinese payment firms, Singapore's warning on ARTEX, PaperCut zero-days, a Korean customs breach and Indian bank incidents."
date: 2026-12-28 20:35:00 +0800
type: post
published: true
status: publish
categories: [briefing]
tags:
  - AI Security
  - Cybersecurity
  - AI Safety
keywords:
  - ai-assisted cyberattacks
  - agentic offensive frameworks
  - payment firm security
  - singapore data breaches
permalink: /ai-security-and-risk-brief-2026-12-28/
---

# AI Security & Risk Brief: AI-Assisted Hackers Reportedly Hit 50-Plus Chinese Payment Firms

**Today:** AI-assisted intrusion is now an operational problem for Asian finance and government. Chinese payment firms were reportedly attacked through their corporate links to banks, while Singapore authorities tied recent data breaches to agentic hacking frameworks. PaperCut users face a patch deadline early on 29 December, Singapore time.

## Top Stories

### 1. 🔒 **AI-Assisted Attacks Reportedly Hit More Than 50 Chinese Payment Firms**

*TechCrunch · December 27, 2026*

**Bottom line:** Attackers reportedly abused the links between corporate systems and banks to initiate unauthorised transactions, and at least one business lost the equivalent of hundreds of thousands of US dollars.

The account originates with Chinese financial outlet Caixin. Many of the affected firms reportedly used enterprise resource planning (ERP) software from Kingdee and Yonyou, along with services connecting internal systems directly to banks. It remains unclear which AI tools were used or whether software vulnerabilities played a part. These are described as the first reported cases in China since AI-linked attacks on financial systems began rising worldwide in late September.

**Why it matters:** A bank's own defences offer limited protection when a payment instruction arrives from a compromised but trusted client system. Payment firms and corporate treasuries should review direct bank connections, with attention to independent approval, transfer limits and anomaly checks outside the ERP environment.

🔗 [Read the full story](https://techcrunch.com/2026/12/27/asia-pacific-ends-2026-on-high-cyber-alert/)

---

### 2. 🔒 **Singapore Links Recent Data Breaches to Agentic Hacking Tools**

*Cyber Security Agency of Singapore · December 27, 2026*

**Bottom line:** Singapore's police and Cyber Security Agency (CSA) say recent breaches involved AI-enabled tools, including the agentic offensive framework ARTEX.

The Straits Times, in a [report republished by Stomp](https://www.stomp.sg/trending-now/recent-data-breaches-involved-use-ai-tools-such-artex-suspects-overseas-police-csa), says the suspects are believed to be overseas and that police have identified individuals who may be linked to some of the attacks. The weaknesses exploited were familiar ones: exposed credentials, misconfigured systems, and poorly secured internet-facing applications and APIs. Recommended steps include multi-factor authentication, rate limiting, rapid patching and replacing exposed keys.

Separately, Maybank Singapore disclosed a web banking breach affecting 1,160 customers, with [S$227,000 in unauthorised transfers from 138 accounts](https://www.scmp.com/news/asia/southeast-asia/article/3379480/maybank-singapore-breach-drains-us175000-138-accounts). The coverage reviewed does not establish that AI was used in that incident.

**Why it matters:** The official findings suggest that AI is being used to exploit basic security gaps, not only novel flaws. For Singapore institutions, exposed secrets and unmanaged APIs are immediate priorities, including those held by vendors.

🔗 [Read the full story](https://www.csa.gov.sg/alerts-and-advisories/advisories/ad-2026-021/)

---

### 3. 🤖 **PaperCut Zero-Days Exploited in AI-Assisted Attacks Before Patch Release**

*SecurityWeek · December 28, 2026*

**Bottom line:** PaperCut is advising customers to disconnect internet-facing NG/MF print management servers until fixes are available.

The company says it is aware of targeted exploitation using complex, multi-step attack chains, which SecurityWeek reports were identified by Anthropic. Fixes are due in versions 26.0.8 and 25.0.15 at 23:00 UTC on 28 December, or 07:00 on 29 December in Singapore. They will not be backported to version 24 or earlier.

**Why it matters:** Exploitation is under way before a fix exists, during a holiday period when many teams are short-staffed. Firms should locate exposed servers, including those run by service providers, and check for compromise before reconnecting them. Organisations on version 24 or earlier need an upgrade plan as well as a patch window.

🔗 [Read the full story](https://www.securityweek.com/papercut-ng-mf-zero-days-exploited-in-ai-assisted-attacks/)

---

### 4. 🔒 **Suspected AI-Assisted Attack Exposes Korean Customs Data**

*MLex · December 28, 2026*

**Bottom line:** South Korea's customs agency says an attack on its online declaration system may have exposed personal information belonging to about 860,000 travellers.

The Korea Customs Service detected suspicious access on 22 December and disclosed the incident on 25 December. Potentially exposed data includes names, dates of birth, the first three digits of passport numbers, some declaration details and information about accompanying family members. AI involvement is suspected, not confirmed, and the investigation continues.

**Why it matters:** Travel and identity details can make impersonation attempts more convincing. Banks, insurers and travel businesses serving Korean routes should avoid treating knowledge of personal details as proof of identity.

🔗 [Read the full story](https://www.mlex.com/mlex/data-privacy-security/articles/2571257)

---

### 5. 🏦 **India Elevates Cybersecurity After Incidents at Eight Lenders**

*Deccan Herald · December 28, 2026*

**Bottom line:** India's IT secretary says cybersecurity has the government's highest priority after at least eight lenders reported incidents in the fortnight since 14 December.

Axis Bank disclosed an incident on 27 December and said its preliminary assessment showed no operational impact. Saraswat Co-operative Bank suspended digital services after a separate incident. Cases across the sector range from automated attacks on internet banking platforms to unauthorised transfers from institutional accounts. The report says AI has increased the speed of intrusions, but it does not attribute the Axis or Saraswat incidents to AI.

**Why it matters:** A cluster of incidents raises questions about shared suppliers, partner connections and sector-wide response. Firms with Indian banking partners should confirm incident notification terms and fallback payment routes.

🔗 [Read the full story](https://www.deccanherald.com/india/union-government-accords-highest-priority-to-cybersecurity-amid-spate-of-bank-breaches-4269842)

## Key Takeaways

- **Trusted connections are a key exposure.** The reported attacks in China turned legitimate corporate-to-bank channels into a route for unauthorised payments.
- **Basic controls still matter most.** Singapore's findings point to exposed credentials, misconfiguration and weak APIs as the openings used by AI-enabled attackers.
- **Attribution needs care.** AI use is officially stated in Singapore, reported by the media in China, suspected in South Korea and not established for the Axis or Saraswat incidents.

## What to Watch

- **PaperCut:** Release of the fixed versions at 07:00 Singapore time on 29 December, followed by technical details and any evidence of wider compromise.
- **China:** Confirmation of losses, the point of entry and any further action by financial authorities or ERP vendors.
- **Singapore:** Progress in identifying overseas suspects, and findings from the Maybank investigation.
- **South Korea and India:** Confirmation of whether AI was used, and whether incidents share tools, suppliers or attackers.

---