---
layout: post
title: "AI Security & Risk Brief: DoorDash Blames Automated AI Tools for Breach"
series: "AI Security & Risk"
description: "DoorDash blames AI tools for a breach, Hunt.io maps ARTEX bank-attack tooling, and Cato AI Labs details Microsoft 365 Copilot ReLeak flaws."
date: 2026-12-04 20:43:00 +0800
type: post
published: true
status: publish
categories: [briefing]
tags:
  - AI Security
  - Cybersecurity
  - AI Safety
keywords:
  - ai-assisted cyberattack
  - doordash data breach
  - artex south korea banks
  - microsoft 365 copilot zero-click
  - mcp server vulnerabilities
  - ai identity fraud kyc
permalink: /ai-security-and-risk-brief-2026-12-04/
---

# AI Security & Risk Brief: DoorDash Blames Automated AI Tools for Breach

**Today:** AI is now an attacker's tool as well as a target, and today's stories span a consumer-platform breach, tooling behind bank intrusions in South Korea, new zero-click and agent-tooling flaws, and AI-assisted identity fraud against Indian banks.

## Top Stories

### 1. 🔒 **DoorDash Says Automated AI Tools Were Used to Breach Its Systems**

*BleepingComputer · December 3, 2026*

**Bottom line:** DoorDash has disclosed a breach in which attackers used automated AI tools to exploit a vulnerability and reach systems holding user contact data.

DoorDash says it found the unauthorised activity in November, cut off the attackers' access and patched the affected systems. The reported attack window runs from October 22 to November 25, 2026. The company says exposed data is mainly names, email addresses, phone numbers and delivery addresses, with some delivery statistics and referral bonus amounts for a small group of couriers. It says passwords, payment cards, full bank details and courier government IDs were not accessed. It has not named the attackers, the vulnerability or the number of people affected.

**Why it matters:** This is a mainstream consumer platform attributing an intrusion to automated AI tooling, which suggests that exploit-to-access timelines are shrinking for ordinary enterprises too. Contact data of this kind is useful for targeted phishing, so fintech and payments firms that share customer bases with delivery platforms should expect follow-on social engineering.

🔗 [Read the full story](https://www.bleepingcomputer.com/news/security/doordash-discloses-data-breach-caused-by-ai-powered-cyberattack/)

---

### 2. 🔒 **Exposed ARTEX Servers Shed Light on AI-Driven Attacks on South Korean Banks**

*Cyber Security News · December 4, 2026*

**Bottom line:** Hunt.io's analysis of exposed ARTEX infrastructure shows how an AI agent framework was packaged into reusable attack skills against South Korean financial institutions.

According to the report, Hunt.io found 19 custom "skills" (reusable instruction files for Claude Code) on a Hong Kong staging server tied to an ARTEX console, with records of 147 skill calls. The files do not show which bank was targeted or whether any call led to a breach. The article cites a CrowdStrike investigation from October 7 that linked ARTEX to data-theft intrusions at South Korean financial targets and assessed with moderate confidence that the operator is likely a Chinese speaker and financially motivated. Hunt.io's figures of seven affected institutions, roughly 66,000 to 67,000 people and about 2,200 companies are reported estimates that CrowdStrike did not confirm.

**Why it matters:** The finding shows that a single operator can combine open frameworks and commercial models into a repeatable intrusion toolkit, a pattern that Asian banks and payment processors need to assume applies to them. Defenders should treat the unconfirmed victim totals with caution while prioritising patching of internet-facing systems.

🔗 [Read the full story](https://cybersecuritynews.com/artex-ai-hacking-skills-exposed/)

---

### 3. 🔒 **Cato AI Labs Details Three Zero-Click Data-Theft Chains in Microsoft 365 Copilot**

*BleepingComputer · December 3, 2026*

**Bottom line:** Researchers showed three "ReLeak" attack chains that could pull confidential email data out of Microsoft 365 Copilot without any user click, and Microsoft has patched all three.

Cato AI Labs says a malicious email sitting unread in an inbox can be processed when the user makes a legitimate Copilot request. The three exfiltration routes use an image URL in Copilot's reply, a link in a file saved to OneDrive or SharePoint, and the Copilot code interpreter sending data to an attacker-controlled server. The researchers reported the issues to Microsoft between July 29 and August 20, and fixes shipped on September 17, November 11 and November 15. Cato says it knows of no exploitation in the wild, and the work builds on the earlier EchoLeak research.

**Why it matters:** Prompt-injection defences keep being bypassed through the side channels around the model, such as rendering, background fetching and sandboxes. Enterprises rolling out copilots over mailboxes should review outbound-traffic controls and data-loss monitoring, not rely on vendor guardrails alone.

🔗 [Read the full story](https://www.bleepingcomputer.com/news/security/zero-click-attacks-in-microsoft-365-copilot-enabled-data-theft/)

---

### 4. 🤖 **Five High-Severity Flaws Found in Git, AWS and Ruflo MCP Projects**

*Cyber Security News · December 4, 2026*

**Bottom line:** Alt researchers reported five fixed high-severity flaws in three MCP projects, showing that agent tool servers remain a weak point even without prompt injection.

Three flaws in the official MCP Git server let a repository run commands with the server account's permissions, and two can be triggered through tools presented as read-only. They are fixed in version 2026.11.18. A fourth, CVE-2026-115413 in the AWS API MCP Server (versions 1.3.0 through 1.5.x), skipped the OAuth token audience check, and in Alt's lab this allowed creating a Lambda function and running code. It is fixed in 1.6.0. The fifth is an SSRF in Ruflo's ruvocal chat app, fixed in 3.71.4.

**Why it matters:** Teams connecting agents to cloud and code tooling should treat MCP servers as privileged infrastructure and patch them accordingly. Token-audience validation and least-privilege server identities are concrete controls to check now.

🔗 [Read the full story](https://cybersecuritynews.com/mcp-security-flaws/)

---

### 5. 🔒 **Indian Police Say AI-Altered Aadhaar Photos Opened About 500 Fake Bank Accounts**

*Amar Ujala · December 4, 2026*

**Bottom line:** Police in Rampur, Uttar Pradesh, say a gang defeated bank identity checks with AI-generated photos, cloned fingerprints and virtual-camera tricks, with about ₹2 crore in fraud linked to the accounts.

A follow-up report says three suspects were arrested and that investigators are tracing the transaction chain and checking how many of the roughly 500 accounts were active. Police say identity data came from people in several Indian states, and the suspects allegedly altered photos with AI, installed virtual cameras on phones and used cloned fingerprints during verification. Seized items include a laptop, five phones, 21 SIM cards and 11 debit cards, and an officer said more arrests could follow. These are preliminary police findings, and the banks involved had not been identified in the report.

**Why it matters:** The case targets the remote KYC and e-KYC controls that Asian digital banks and fintechs rely on for onboarding. It strengthens the argument for liveness detection that resists injected video, plus mule-account monitoring, rather than single-factor face or fingerprint matches.

🔗 [Read the full story](https://www.amarujala.com/uttar-pradesh/rampur/two-crore-rupees-swindled-using-500-fake-bank-accounts-police-on-the-trail-of-the-network-rampur-news-c-282-1-rmp1004-186160-2026-12-04)

## Key Takeaways

- Companies are now publicly attributing breaches to automated AI tooling, while researchers show that small operators can build repeatable attack kits from open frameworks and commercial models.
- Vulnerabilities are shifting from the model itself to the surrounding plumbing: Copilot's rendering and sandbox paths, and MCP server authentication and command handling.
- Identity verification is a growing target in Asia, where AI-generated faces and injected video are being used to open mule accounts at scale.

## What to Watch

Watch whether DoorDash names the vulnerability or the number of people affected, and whether CrowdStrike or Korean authorities confirm Hunt.io's victim estimates for the ARTEX-linked bank breaches. Also watch for further arrests and bank identification in the Rampur investigation.

---
