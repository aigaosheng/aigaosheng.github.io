---
layout: post
title: "AI Security & Risk Brief: Italian Banks Go Offline Amid AI Attack Fears"
series: "AI Security & Risk"
description: "Italian banks suspend online access after a suspected AI-linked attack, Virginia declares a cyber emergency, and AI vendors address data-handling failures."
date: 2027-01-01 20:13:00 +0800
type: post
published: true
status: publish
categories: [briefing]
tags:
  - AI Security
  - Cybersecurity
  - AI Safety
keywords:
  - ai cyberattacks on banks
  - italian online banking outage
  - chatgpt desktop code privacy
  - ai vendor data risk
permalink: /ai-security-and-risk-brief-2027-01-01/
---

# AI Security & Risk Brief: Italian Banks Go Offline Amid AI Attack Fears

**Today:** More than 200 Italian banks have entered the new year with online services suspended after an attack on a shared technology provider. Virginia has become the fifth US state to declare a cyber emergency in a month. Separately, OpenAI, Anthropic and Plaud are dealing with data incidents that raise questions about the controls behind widely used AI tools.

## Top Stories

### 1. 🔒 **Italian Banks Suspend Online Services After Attack on Shared Provider**

*Inside AI · January 1, 2027*

**Bottom line:** One technology consortium's decision to go offline has cut digital access at more than 200 Italian banks for roughly 85 hours.

CSE, based near Bologna, suspended online and mobile banking from 6 pm on December 31 until 7 am on January 4, Italian time. About five million users are affected, although card payments continue to work. It is the second shutdown in a week, following an attack on Christmas Eve.

CSE's chief executive, Vittorio Lombardi, said automated AI agents attacked from sites in Singapore and elsewhere in the Far East. No technical evidence has been published to support that account, and the location of an attacking server does not establish who was responsible. CSE says no money or data was stolen.

The report says at least 18 banks in six European countries restricted online services over two weeks, some after confirmed breaches and others as a precaution.

**Why it matters:** A shared provider can turn one security event into a sector-wide outage. Banks and payment firms in Singapore and across Asia should test how they would operate if a core supplier disconnected for several days, including customer communications, payment alternatives and manual processing. The AI attribution should be treated as a claim until evidence emerges.

🔗 [Read the full story](https://insideai.news/news/cybersecurity-ai/ai-cyberattacks-european-banks/18025/)

---

### 2. 🔒 **Virginia Becomes Fifth US State to Declare a Cyber Emergency in December**

*Axios · December 31, 2026*

**Bottom line:** Virginia has authorised up to $12 million in emergency funding and activated its National Guard after attacks on state services.

The Christmas Eve and Christmas Day incidents affected the Department of Social Services, including its benefits portal, and an outside vendor hosting another state website. Governor Abigail Spanberger's order lasts 45 days and cites a more than 30-fold rise in incident-response calls worldwide since December 1.

Maryland, Missouri, Kansas and Wyoming made similar declarations earlier in the month. Investigators in Kansas confirmed that an AI agent stole personal data. Officials have not tied all the breaches to a single tool, but Axios reports that government officials and researchers believe autonomous hacking tools have accelerated the wave.

**Why it matters:** Automated attacks can strain incident-response capacity as well as technical defences. Companies that rely on external responders should confirm that their retainers guarantee availability when many clients need help at once. Financial firms should also prepare for disruption at government services used for benefits, payroll or identity checks.

🔗 [Read the full story](https://www.axios.com/2026/12/31/ai-hacking-cyber-emergency-states-virginia)

---

### 3. 🔒 **OpenAI Confirms ChatGPT Desktop Sent Code Changes Despite Analytics Opt-Out**

*OfficeChai · January 1, 2027*

**Bottom line:** A flaw in ChatGPT's desktop app sent local code changes to OpenAI's analytics servers even when users had switched analytics off.

Security firm Mooth found that the app could transmit up to 1 MiB of code changes per turn. Its test data included a local configuration file containing dummy credentials. OpenAI's Tibo Sottiaux confirmed the error and said the feature bypassed the checks that enforce the analytics setting. The behaviour had been live since June.

OpenAI says the data was not used and that the separate training opt-out remained effective. It has disabled the feature, begun deleting stored data and committed to a wider audit. Mooth found that enterprise accounts with Zero Data Retention did not send the data. OpenAI cannot tell individual users which files it received.

**Why it matters:** A privacy setting is not proof of a working control. Organisations using AI coding tools should monitor outbound traffic, keep live credentials out of project folders and check which account types developers use. Teams that may have been exposed should review untracked files and rotate any active secrets.

🔗 [Read the full story](https://officechai.com/ai/openai-admits-chatgpt-desktop-sent-users-code-changes-to-its-servers-even-with-analytics-turned-off/)

---

### 4. 🔒 **Anthropic Apologises for Two Claude Privacy Incidents and Plans Vendor Audits**

*Stock Analysis · December 31, 2026*

**Bottom line:** Anthropic will audit its vendors and data collection after sending unnecessary user data to a fraud-detection supplier and running an undisclosed desktop test.

The company said it unintentionally shared chat, project and artifact titles with Sift between June 2024 and December 2026. Page addresses that could contain prompts were also sent, as was phone location data in limited cases. Full conversations were not shared. Sift is working to delete the information, and Anthropic is still investigating.

The second incident involved a fraud-prevention test in Claude Desktop that reached fewer than 10% of personal accounts using the app. It collected device details, including hardware serial numbers and security settings, and has been switched off. Two subscribers have filed a proposed class action over the test.

**Why it matters:** Titles and web addresses can reveal confidential work even when full chats remain private. Procurement and privacy teams should ask AI suppliers which metadata reaches subcontractors, why it is needed and how long it is kept. Fraud controls need the same disclosure and data-minimisation reviews as other processing.

🔗 [Read the full story](https://stockanalysis.com/news/anthropic-admits-sending-chat-titles-outside-firm/)

---

### 5. 🔒 **Plaud Says Intruder Accessed Customer Recordings and AI Summaries**

*Startup Fortune · January 1, 2027*

**Bottom line:** Plaud, which makes AI voice recorders and note-taking software, has confirmed unauthorised access to recordings, transcripts and summaries belonging to some customers.

The company detected suspicious activity in part of its Amazon Web Services storage on December 15 and determined on December 31 that customer files were affected. It says access has been shut off, law enforcement informed and the fix confirmed by outside experts. Plaud reports no evidence of misuse so far.

It has not disclosed the number of customers or files involved, how long the intruder had access or whether material was copied. Affected customers are being contacted by email.

**Why it matters:** Meeting assistants can gather client discussions, deal terms and personal information in one place. Companies should identify where staff use them, set retention limits and restrict recording of sensitive meetings. Business customers may also need to assess their own duties to the people who were recorded.

🔗 [Read the full story](https://startupfortune.com/plaud-says-an-intruder-accessed-customer-recordings-and-ai-transcripts/)

---

### 6. 🤖 **Microsoft Releases Lower-Cost AI Model for Finding Vulnerabilities**

*Microsoft Security Blog · December 31, 2026*

**Bottom line:** Microsoft says MAI Cyber 2 Flash approaches the performance of a larger security model at a fraction of the inference cost.

In an internal vulnerability-discovery evaluation, the model recorded 85.14% task success, compared with 90.70% for GPT-6 Cyber. Microsoft put its inference cost at about 11% of the larger model's. These are company results, and the cost figures do not represent the full price of a scan.

The model is available to preview customers of Microsoft's MDASH vulnerability-discovery service in Japan East, France Central and West US. More regions are planned for January. Microsoft is also targeting a web application testing integration for the first quarter of 2027.

**Why it matters:** Lower costs could allow security teams to scan more code more often. The performance gap still matters, so buyers should test the model on their own systems and consider using several models for critical applications. Faster discovery also creates value only if remediation teams can keep pace.

🔗 [Read the full story](https://www.microsoft.com/en-us/security/blog/2026/12/31/changing-the-economics-of-agentic-cybersecurity-with-mai-cyber-2-flash/)

## Key Takeaways

- **Shared suppliers concentrate risk.** The CSE shutdown shows how one provider can interrupt digital access across hundreds of institutions.
- **AI attribution needs evidence.** Officials and executives increasingly cite autonomous tools, but the strength of proof varies between incidents.
- **Vendor settings require independent checks.** The OpenAI and Anthropic incidents both involved data flows that users would not have expected.
- **AI work products need protection.** Transcripts, summaries, titles and code changes can be as sensitive as the original source material.

## What to Watch

- **January 4:** Whether CSE restores online banking as scheduled and publishes technical evidence about the attack.
- **Vendor audits:** Findings from OpenAI and Anthropic, including any further unexpected data sharing and confirmation that deletion is complete.
- **Plaud's investigation:** The number of customers affected, the period of access and whether any recordings were copied.
- **US state response:** Further emergency declarations and clearer evidence of how AI agents were used in the December attacks.

