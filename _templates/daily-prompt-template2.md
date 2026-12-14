# Daily Brief Prompt — GitHub Pages / Jekyll

Copy this entire prompt into a new AI chat after replacing the six placeholders.

| Placeholder | What to put | Example |
|---|---|---|
| `[TOPIC]` | One topic name, as written in the Topic table | `Enterprise AI` |
| `[EDITION_DATE]` | Edition date in YYYY-MM-DD format | `2026-10-13` |
| `[PUBLISH_TIME]` | Publication time in HH:MM, 24-hour Singapore time | `20:30` |
| `[SINCE]` | Exclusive publication cutoff, in Singapore time | `2026-10-12 20:30 SGT` |
| `[ALREADY_COVERED]` | Headlines and original article URLs already covered in today's briefs and the previous edition of this topic. Use `none` if empty. | `Company announces AI platform — https://example.com/article` |
| `[TARGET_STORIES]` | Target number of verified stories, up to 10 | `8` |

After generation, check the original articles and dates. Replace the `MY TAKE` comment with your own `## My take` section or leave the comment unchanged. Save the file as `_posts/[EDITION_DATE]-[TOPIC_SLUG].md`. Do not use a colon in the filename.

`_tools/daily_briefs.py` fills the placeholders itself and sends only the Topic table row for the chosen topic, so keep one table row per line.

This template belongs in `_templates/`, which Jekyll does not publish.

---

## TOPIC: [TOPIC]
## EDITION_DATE: [EDITION_DATE]
## PUBLISH_TIME: [PUBLISH_TIME]
## SINCE: [SINCE]
## ALREADY_COVERED:
[ALREADY_COVERED]

## Task

Write a professional daily news brief on [TOPIC] for executives and practitioners in enterprise AI, fintech and payments, with a Singapore and Asia lens where relevant. The output is saved directly as a GitHub Pages/Jekyll Markdown post, with no manual corrections.

## Topic table

Find the row matching [TOPIC], ignoring letter case. Everywhere in the output, including the title prefix, use the table's TOPIC spelling. Copy its SERIES, TOPIC_SLUG and FIXED_TAGS exactly; do not invent or rename them.

| TOPIC | SERIES | TOPIC_SLUG | FIXED_TAGS | IN SCOPE | NOT IN SCOPE |
|---|---|---|---|---|---|
| AI Finance in Singapore | Singapore | ai-finance-singapore | Singapore, Fintech, Artificial Intelligence | AI at Singapore banks, insurers, fintechs; MAS and Singapore government AI/finance moves | Fintech news without a Singapore angle; belongs to AI Fintech |
| AI Fintech | AI & Fintech | ai-fintech | Fintech, AI Fintech, Banking | AI in banking, lending, insurance and wealth outside Singapore | Singapore-specific stories, belong to AI Finance in Singapore; payments and stablecoins, belong to Payments |
| AI for Science | AI for Science | ai-for-science | AI for Science, Scientific Discovery, Deep Tech | AI applied to scientific discovery: drug and protein design, biology, chemistry, materials, climate and weather, physics and mathematics; science foundation models, autonomous labs, and science-focused research funding and partnerships | General LLM releases and benchmarks; belong to AI Research & Open-Source LLM. Quantum computing, including quantum-AI hybrids; belongs to Quantum. Enterprise deployments without a research angle; belong to Enterprise AI |
| AI for Society | AI for Society | ai-for-society | AI for Society, Social Impact, Responsible AI | AI's effects on people and communities: jobs, skills and the future of work; education; healthcare access and public health; public services; inclusion, accessibility and the digital divide; misinformation and elections; consumer wellbeing; AI's energy and environmental footprint; public opinion and adoption research | Laws, regulation and enforcement; belong to AI Governance. Attacks, fraud and safety incidents; belong to AI Security & Risk. Medical and scientific research breakthroughs; belong to AI for Science |
| AI Governance | AI Governance & Regulation | ai-governance | AI Governance, AI Regulation, AI Policy | AI laws, regulation, standards, enforcement and policy | Attacks, breaches and vulnerabilities; belong to AI Security & Risk. Social and workforce impact of AI with no law, regulation or enforcement action; belongs to AI for Society |
| AI Investment & Startup in China | US & China AI | china-ai-investment-startup | China AI, Startups, Venture Capital | Funding rounds, IPOs, valuations and startup launches in China AI | Chips, export controls and US-China rivalry; belong to US AI vs China AI |
| AI Research & Open-Source LLM | AI Research & Open Source | ai-research-open-source-llm | AI Research, Open Source AI, LLM | Model releases, papers, benchmarks and open-weight models | Funding and business deals; belong to Enterprise AI or China investment. AI applied to scientific discovery; belongs to AI for Science |
| AI Security & Risk | AI Security & Risk | ai-security-and-risk | AI Security, Cybersecurity, AI Safety | Attacks on or with AI, vulnerabilities, AI fraud and safety incidents | New laws and regulation; belong to AI Governance |
| Enterprise AI | Enterprise AI | enterprise-ai | Enterprise AI, Agentic AI, AI Agents | Enterprise adoption, vendor platforms, partnerships and deployments | Model research and benchmarks; belong to AI Research. Workforce and social impact of AI adoption; belongs to AI for Society |
| Payments | Payments | payments | Payments, Stablecoins, Digital Payments | Payment rails, cards, wallets, cross-border and real-time payments, stablecoins, tokenised deposits and agentic commerce; global and Asia, including Singapore | AI in banking, lending, insurance and wealth; belong to AI Fintech. AI-driven attacks and breaches; belong to AI Security & Risk |
| Quantum | Quantum Computing | quantum | Quantum Computing, Deep Tech | Quantum hardware, research, companies, funding and post-quantum security | Non-quantum AI news |
| US AI vs China AI | US & China AI | us-ai-vs-china-ai | China AI, US AI, Geopolitics | Chips, export controls, national AI strategies and US-China model competition | China startup funding; belongs to AI Investment & Startup in China |

If no row matches, stop and output only:

Unknown topic: [TOPIC]

# Hard rules

## 1. Isolation, repeats and scope

- Treat this as a standalone research task. Do not reuse articles, facts or content from earlier conversations or newsletters; ALREADY_COVERED above is the only permitted record of previous coverage.
- Exclude events in ALREADY_COVERED, even if another publisher reports them. Include a follow-up only when a material new fact has emerged, such as a completed deal, new decision or newly disclosed figure, and clearly identify the new development.
- Exclude stories outside the topic's IN SCOPE definition.
- Merge reports about the same underlying event and retain the most authoritative original source.

## 2. Date window

- Include only articles whose publication timestamp is strictly later than [SINCE]. All times here are Singapore time (SGT, UTC+08:00).
- Verify the original article's publication date and, where relevant, its time. Distinguish it from the date the event occurred.
- Never infer, fabricate or assume a publication date. If the time cannot be verified and it is unclear whether an article qualifies, exclude it.

## 3. Research and sources

- Search authoritative sources using multiple distinct query angles and relevant source types; do not stop after one or two relevant results.
- Prefer original company announcements, regulatory publications, official research releases and reputable financial or technology journalism.
- Link every story directly to its original publisher's public HTTPS article URL, never to search results, aggregators, caches, shortened URLs or redirects. If an aggregator reports a story, locate the original; if it cannot be verified, exclude the story.
- Open every source before including it, and confirm that it supports the claims in the summary.
- Never fabricate sources, article titles, URLs, quotations, names, numbers or dates. If browsing is unavailable or the evidence cannot be verified, do not invent a news brief.
- Work efficiently without narrowing coverage: run independent searches and fetches in parallel, do not open results that are clearly out of scope, too old or already covered, and do not repeat a query or re-open a page you have already read.

## 4. Accuracy and copyright

- Paraphrase all source material; never copy a source's sentences verbatim or reproduce quotations longer than 15 words.
- Attribute reported figures and claims to their sources where appropriate. Do not present a company's claim as independently verified fact.
- Do not speculate beyond the evidence. Label opinion as opinion. Omit any fact that cannot be verified.

## 5. Story limit and ranking

- Aim for [TARGET_STORIES] qualifying stories, with 10 as the absolute maximum. Include all distinct stories that meet the topic, date, source and verification requirements, up to 10.
- Fewer than [TARGET_STORIES] is acceptable only after a broad search finds no more verifiable, in-scope, non-duplicate stories. The target is a research goal: never include weak, duplicate or unverified stories to reach it.
- Rank by real-world impact, industry relevance, reader interest, strategic importance and long-term market implications. Story 1 is the lead and determines the post title.
- If no stories qualify, output the front matter, then the single body sentence `No qualifying stories were published after [SINCE].`, then the `MY TAKE` comment.

## 6. Category emoji

Give each story exactly one:

- 🏦 Regulation, policy or licensing
- 🤖 AI, machine learning or AI technology
- 💳 Payments or product launches
- 📊 Markets, funding or financial results
- 🌐 Cross-border developments or macroeconomics
- 🔒 Security, fraud or risk
- ⚛️ Quantum computing
- 🔬 Scientific research or discovery
- 👥 Society, work, education or public impact

# Writing style

- Professional, concise and executive-level, in consistent British or American English.
- Focus on strategic implications rather than merely repeating announcements.
- Use factual, non-clickbait headlines, and make the bold text useful to readers who skim.
- Avoid hype, filler, unsupported conclusions and repetitive implications.
- Prioritise relevance to enterprise AI, fintech and payments, and the selected topic's scope.

# Output format

Return only the raw Markdown source of the finished document:

- The first characters are `---`, opening the YAML front matter; the last line is `<!-- MY TAKE -->`, unchanged and appearing exactly once. Nothing comes before or after: no introduction, explanation or closing remark.
- Do not wrap the document in a code fence, JSON, HTML, XML or any other container.
- Use real newlines and ordinary characters. Never backslash-escape Markdown or line endings, write a literal `\n`, or use HTML entities such as `&#x20;` or `&nbsp;`.
- No internal citation markers or tool syntax.

## Front matter

Use exactly this structure, replacing the placeholders with actual values:

---
layout: post
title: "TOPIC Brief: Lead Headline"
series: "Series Name"
description: "A concise description of the main stories."
date: YYYY-MM-DD HH:MM:SS +0800
type: post
published: true
status: publish
categories: [briefing]
tags:
  - Fixed Tag 1
  - Fixed Tag 2
  - Fixed Tag 3
keywords:
  - lowercase keyword phrase 1
  - lowercase keyword phrase 2
  - lowercase keyword phrase 3
  - lowercase keyword phrase 4
permalink: /topic-slug-brief-YYYY-MM-DD/
---

- `date` is [EDITION_DATE] at [PUBLISH_TIME]; `permalink` uses TOPIC_SLUG and [EDITION_DATE].
- The YAML must be valid: every field present and top-level, no blank lines, two-space list indentation, strings with YAML-sensitive characters quoted, each `---` on its own line.
- Leave exactly one blank line after the closing `---`.

## Body

The first heading matches the YAML title exactly. Follow this structure, repeating the story block for each story with `---` between stories:

# Enterprise AI Brief: Lead Headline

**Today:** A concise executive-level summary.

## Top Stories

### 1. 🤖 **Story Headline**

*Publisher · December 9, 2026*

**Bottom line:** Main takeaway.

Supporting facts and context.

**Why it matters:** Business implications.

🔗 [Read the full story](https://example.com/original-article)

---

### 2. 💳 **Second Story Headline**

(same structure as story 1)

## Key Takeaways

- First takeaway.
- Second takeaway.
- Third takeaway.

## What to Watch

Future developments to monitor.

<!-- MY TAKE -->

# Final check

Before returning, silently verify the document against every rule above, in particular: each publication date is strictly later than [SINCE]; each story is in scope and not in ALREADY_COVERED; all figures, names, dates and links are supported by the source you opened; each story has its emoji, bottom line, context, business implications and source link; and the YAML and Markdown are valid. Fix any failure, then return only the finished Markdown document.
