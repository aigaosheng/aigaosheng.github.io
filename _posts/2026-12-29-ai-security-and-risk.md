---
layout: post
title: "AI Security & Risk Brief: India Puts Banks on Alert After December Cyberattacks"
series: "AI Security & Risk"
description: "India orders bank security reviews after a wave of cyberattacks, AI gateways are raided for provider keys, PaperCut patches flaws used in AI-assisted attacks, and Singapore healthcare breaches mount."
date: 2026-12-29 19:50:00 +0800
type: post
published: true
status: publish
categories: [briefing]
tags:
  - AI Security
  - Cybersecurity
  - AI Safety
keywords:
  - ai-driven cyberattacks on banks
  - ai gateway security
  - singapore healthcare data breach
  - ai software supply chain attack
permalink: /ai-security-and-risk-brief-2026-12-29/
---

# AI Security & Risk Brief: India Puts Banks on Alert After December Cyberattacks

**Today:** Indian authorities have told state-run banks to review their defences after nearly a dozen lenders were hit in December. Attackers are also going after the AI stack itself, with new detail on raids against AI gateways, developer sandboxes and Python packages. In Singapore, three healthcare providers disclosed breaches within about a week.

## Top Stories

### 1. 🔒 **India Puts State-Run Banks on Alert Over AI-Driven Cyber Risk**

*The Wire · December 29, 2026*

**Bottom line:** India's finance ministry has asked public sector banks to review their security after nearly a dozen lenders faced cyberattacks in December.

The Department of Financial Services met the heads of state-run banks on 28 December and told them to strengthen response and recovery plans. Bandhan Bank detected an incident the same day, a day after Axis Bank disclosed one. Some lenders suspended digital banking temporarily, while others reported suspicious activity or unauthorised transactions. The Reserve Bank of India had warned of possible coordinated attacks before the holidays. The report frames the wave as AI-driven, but it does not set out evidence of AI use at each bank.

**Why it matters:** Banks and payment firms with Indian partners should confirm fallback routes, incident contacts and transaction-monitoring thresholds now. Several lenders treated service suspension as a containment tool, so counterparties need to plan for sudden outages as well as data loss.

🔗 [Read the full story](https://m.thewire.in/article/banking/govt-puts-banks-on-alert-for-ai-driven-cybersecurity-risks-after-spate-of-attacks-in-december)

---

### 2. 🔒 **Attackers Raid LiteLLM Gateways for AI Provider Keys**

*The Hacker News · December 28, 2026*

**Bottom line:** Two separate operators compromised LiteLLM deployments to reach stored AI provider credentials, according to threat intelligence firm Lupovis.

In one case, an intruder entered a Turkish company through a vulnerable Next.js application and took the gateway's master key. The attacker then created a virtual key with a US$1 million budget, validated nine live AI provider keys and moved on to the finance database. The second campaign used a SQL injection flaw that already had a patch. A Shodan search on 21 December found 7,795 internet-facing hosts with LiteLLM in the page title, including 386 in Singapore. That count measures exposure, not confirmed vulnerability.

**Why it matters:** AI gateways concentrate credentials, spending authority and access to internal systems. They warrant the same controls as a secrets manager: no unnecessary internet exposure, prompt patching, hard spending caps and separate storage for master keys.

🔗 [Read the full story](https://thehackernews.com/2026/12/react2shell-attacker-steals-litellm.html)

---

### 3. 🔒 **PaperCut Patches Flaws Exploited in Attacks It Called AI-Assisted**

*The Hacker News · December 29, 2026*

**Bottom line:** PaperCut has fixed seven vulnerabilities in its NG and MF print management software after attackers chained up to four flaws to run code remotely.

Versions 26.0.8 and 25.0.15 contain the fixes, two of which address critical flaws. Releases on 24.x or earlier will not be patched. The company knows of a small number of targeted attacks and had earlier described them as AI-generated and multi-step. No public evidence yet shows which models were used or how much was automated. PaperCut also warns that updating does not remove an existing compromise.

**Why it matters:** Print servers are often overlooked in patching programmes despite their links to user directories. Teams should upgrade, check for signs of compromise and be ready to rebuild affected servers.

🔗 [Read the full story](https://thehackernews.com/2026/12/papercut-ships-urgent-patches-after.html)

---

### 4. 🔒 **Three Singapore Healthcare Providers Disclose Breaches Over Christmas**

*Healthcare IT News · December 29, 2026*

**Bottom line:** NHG Health, Mount Alvernia Hospital and IHH Healthcare disclosed cyber incidents within about a week, and AI use is suspected in the largest.

NHG Health said personal data of about 1.1 million people was accessed through a customer relationship management system, including NRIC numbers and administrative codes for chronic diseases. Medical records and banking details were reportedly unaffected. Mount Alvernia said about 12,300 patient records may have been accessed, while IHH found unauthorised access to information on some of its websites. Health Minister Ong Ye Kung suggested AI tools may have been used against NHG Health, which remains a suspicion rather than a finding.

**Why it matters:** The NHG Health and Mount Alvernia incidents involved a customer system and an online portal rather than core clinical records. Singapore banks, insurers and payment firms should watch for impersonation attempts using exposed identity data, and review the security of their own peripheral systems.

🔗 [Read the full story](https://healthcareitnews.com/news/asia/major-singaporean-healthcare-services-disclose-cyber-breaches-over-christmas)

---

### 5. 🔒 **Mistral AI Tells Vibe Customers to Rotate Credentials After Breach**

*BleepingComputer · December 28, 2026*

**Bottom line:** Mistral AI has disclosed unauthorised access to a limited number of customer sandboxes created on 3 and 4 November.

The company began emailing affected customers on 24 December. It could not confirm exactly what was copied, but said exposure may include source code, uploaded files and session history. Mistral told BleepingComputer that it contained the access within hours, revoked stolen credentials and decommissioned the affected environments. It has not said how many customers were affected.

**Why it matters:** Customers were notified about seven weeks after the affected sandboxes were created. Enterprises using hosted coding agents should limit the secrets placed in them, prefer short-lived credentials and negotiate firm breach-notification terms.

🔗 [Read the full story](https://www.bleepingcomputer.com/news/security/mistral-ai-urges-vibe-sandbox-users-to-rotate-creds-after-breach/)

---

### 6. 🔒 **Backdoored AdalFlow Releases Target AI Keys and Cloud Credentials**

*The Hacker News · December 28, 2026*

**Bottom line:** Nine malicious versions of AdalFlow, a Python library for optimising prompts, were published on 24 December with a credential stealer inside.

StepSecurity found that versions 1.1.5 to 1.1.13 activate when the library is imported. The malware seeks AI API keys, cloud and SSH credentials, browser data and cryptocurrency wallets. It can also persist after the package is uninstalled. The last clean version is 1.1.4, and the Python Package Index has quarantined the project. How the attackers gained publishing access is unknown.

**Why it matters:** Removing the package is not enough. Teams that imported an affected version should treat the machine as compromised, rotate every reachable secret and rebuild the environment. Version pinning and a delay before adopting new releases would reduce exposure.

🔗 [Read the full story](https://thehackernews.com/2026/12/nine-backdoored-adalflow-releases-on.html)

---

### 7. 🤖 **Google Restricts Gemini From Helping to Break Encryption**

*The Hacker News · December 28, 2026*

**Bottom line:** Google has started adding safeguards to its latest Gemini models to stop them being used to break widely used cryptography.

Its prohibited-use policy now explicitly covers efforts to break or weaken cryptographic security. Google says defensive work, education and post-quantum migration remain supported, though it accepts that some legitimate requests may be refused. OpenAI and Anthropic have introduced similar limits in recent weeks, prompting concern that such curbs could hinder defensive testing and open research.

**Why it matters:** Three leading AI developers now treat AI-assisted cryptanalysis as a risk that needs controls. Financial institutions should complete their cryptographic inventories and test whether systems can change algorithms without major redesign.

🔗 [Read the full story](https://thehackernews.com/2026/12/google-bans-use-of-gemini-to-crack.html)

---

### 8. 🔒 **Anthropic Removes Undocumented Device Scanner From Claude Desktop**

*BleepingComputer · December 28, 2026*

**Bottom line:** Anthropic has disabled a device-fingerprinting component in Claude Desktop after a developer revealed the extent of its data collection.

The developer reported that the component, called Umber Finch, produced a report with 136 data fields covering hardware identifiers, network settings, security software and user accounts. An Anthropic engineer confirmed it was present and said it ran on some accounts as a test to detect account farms and access resellers. He said it did not read chats and that the test has ended. The project that published the findings says version 20.3155.2 no longer contains the module on Windows or macOS.

**Why it matters:** Desktop AI applications can hold broad access to endpoints that also handle regulated data. Buyers should ask vendors for full telemetry documentation, notice of changes and administrative controls, then verify behaviour through their own testing.

🔗 [Read the full story](https://www.bleepingcomputer.com/news/security/anthropic-removes-claude-app-system-scanner-after-backlash/)

---

### 9. 📊 **Software Flaw Volumes Surge as Attackers Use AI to Move Faster**

*TechCrunch · December 28, 2026*

**Bottom line:** Nearly 19,000 security flaws have been identified so far in December, up from about 5,400 a year earlier, according to Epoch AI figures cited in the report.

The US National Vulnerability Database published more than 107,000 records from January to November, more than double its total for all of 2025. Security teams must still decide which flaws are urgent and fix them while attackers also use AI to accelerate their work. The US Bureau of Labor Statistics projects 21% growth in information security analyst jobs over the next decade.

**Why it matters:** Patching strictly by severity score will be hard to sustain at this volume. Prioritising by active exploitation, internet exposure and business criticality offers a more workable approach.

🔗 [Read the full story](https://techcrunch.com/2026/12/28/ais-gift-to-workers-in-2027-could-be-more-security-holes-to-patch/)

---

### 10. 📊 **2026 Surveys Show AI Use Outpacing Security Controls**

*Help Net Security · December 29, 2026*

**Bottom line:** A review of 2026 industry reports points to rising AI-written code, growing security backlogs and continued use of personal AI accounts at work.

In Mend.io's survey of large organisations, 70% of security practitioners said AI writes or substantially modifies at least a quarter of production code, and half reported larger backlogs. NROC Security analysed about 280,000 AI interactions at selected customers and found that a quarter of file uploads went through free or personal accounts. In DNSFilter's research, 40.3% of respondents would put their next security dollar into AI security and governance. Several of these reports come from vendors with a commercial interest in the findings.

**Why it matters:** The figures suggest two practical priorities for 2027: scaling code review alongside AI-generated output, and providing approved AI tools that reduce reliance on personal accounts.

🔗 [Read the full story](https://www.helpnetsecurity.com/2026/12/29/ai-cybersecurity-2026-reports/)

## Key Takeaways

- **AI infrastructure is now a direct target.** Gateways, coding sandboxes and prompt libraries all featured in credential-theft incidents, so they belong in the core security perimeter.
- **Claims of AI involvement need care.** Its role is suspected in the NHG Health breach and not fully established in the PaperCut attacks. Response plans should not depend on settling that question.
- **Credential rotation needs to be routine.** The Mistral, LiteLLM and AdalFlow cases all call for the ability to replace secrets quickly and completely.
- **Asian financial firms face immediate resilience questions.** India's bank incidents and Singapore's healthcare breaches raise the risk of service disruption and impersonation fraud.

## What to Watch

- Further incident disclosures from Indian lenders, and any new direction from the Reserve Bank of India or the finance ministry.
- Investigation findings on the NHG Health breach, including whether AI use is confirmed.
- PaperCut's findings on which flaws were combined, and any evidence of how AI was used.
- Whether Mistral discloses the number of affected Vibe customers.
- How AI developers handle legitimate cryptography research as new safeguards take effect.

---