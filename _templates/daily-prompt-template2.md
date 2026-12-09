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

This template belongs in `_templates/`, which Jekyll does not publish.

---

## TOPIC: [TOPIC]
## EDITION_DATE: [EDITION_DATE]
## PUBLISH_TIME: [PUBLISH_TIME]
## SINCE: [SINCE]
## ALREADY_COVERED:
[ALREADY_COVERED]

## Task

Write a professional daily news brief on [TOPIC] for executives and practitioners in enterprise AI, fintech and payments, with a Singapore and Asia lens where relevant.

The output must be ready to save directly as a GitHub Pages/Jekyll Markdown post, without any manual formatting corrections.

## Topic table

Find the row matching [TOPIC]. Matching ignores letter case, so `AI for science` matches `AI for Science`. Everywhere in the output, including the title prefix, use the TOPIC spelling from the table, not the supplied spelling. Copy its SERIES, TOPIC_SLUG and FIXED_TAGS exactly. Do not invent or rename them.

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

If [TOPIC] does not match any topic in the table, ignoring letter case, stop and output only:

Unknown topic: [TOPIC]

---

# Hard rules

## 1. Session isolation

- Treat this as a standalone research task.
- Do not reuse articles, facts or content from earlier conversations or newsletters.
- The only permitted record of previous coverage is ALREADY_COVERED above.

## 2. No repeats and topic boundaries

- Exclude events already covered in ALREADY_COVERED, even if another publisher reports them.
- Include a follow-up only when a material new fact has emerged, such as a completed deal, new decision or newly disclosed figure. Clearly identify the new development.
- Exclude stories outside the selected topic's IN SCOPE definition.
- Merge reports about the same underlying event and retain the most authoritative original source.

## 3. Date window

- Include only articles whose publication timestamp is strictly later than [SINCE].
- Interpret [SINCE], [EDITION_DATE] and [PUBLISH_TIME] in Singapore time (SGT, UTC+08:00).
- Verify the original article's publication date and, where relevant, its publication time.
- Distinguish publication date from the date an event occurred.
- Do not infer, fabricate or assume publication dates.
- If the publication time cannot be verified and it is unclear whether an article qualifies, exclude it.

## 4. Research and sources

- Search authoritative, relevant sources for the selected topic.
- Prefer original company announcements, regulatory publications, official research releases and reputable financial or technology journalism.
- Every story must link directly to its original publisher's public HTTPS article URL.
- Do not use search-result URLs, aggregators, caches, shortened URLs or redirect links.
- If an aggregator reports a story, locate the original article. If the original cannot be verified, exclude the story.
- Open and verify the source before including it. Confirm that the article supports the claims in the summary.
- Do not fabricate sources, article titles, URLs, quotations, names, numbers or dates.
- If browsing is unavailable or the required evidence cannot be verified, do not invent a news brief.

## 5. Accuracy and copyright

- Paraphrase all source material.
- Never copy a source's sentences verbatim.
- Do not reproduce quotations longer than 15 words.
- Attribute reported figures and claims to their sources where appropriate.
- Do not turn a company's claim into an independently verified fact.
- Do not speculate beyond available evidence. Clearly label opinion as opinion.
- If a fact cannot be verified, omit it.

## 6. Story limit and ranking

- Aim for [TARGET_STORIES] qualifying stories, with 10 as the absolute maximum.
- Search using multiple distinct query angles and relevant source types; do not stop after finding one or two relevant results.
- Include all distinct stories that meet the topic, date, source and verification requirements, up to 10.
- Fewer than [TARGET_STORIES] stories are acceptable only after a broad search finds no more verifiable, in-scope, non-duplicate stories.
- Never include weak, duplicate or unverified stories to reach the target. The target is a research goal, not permission to invent.
- Rank stories by real-world impact, industry relevance, reader interest, strategic importance and long-term market implications.
- Story 1 must be the lead story and must determine the post title.
- Give each story exactly one relevant category emoji.

If no stories qualify, output the required front matter followed by this single body sentence:

No qualifying stories were published after [SINCE].

Do not invent stories to fill the brief. The normal `MY TAKE` comment must still be included.

## 7. Category emoji

- 🏦 Regulation, policy or licensing
- 🤖 AI, machine learning or AI technology
- 💳 Payments or product launches
- 📊 Markets, funding or financial results
- 🌐 Cross-border developments or macroeconomics
- 🔒 Security, fraud or risk
- ⚛️ Quantum computing
- 🔬 Scientific research or discovery
- 👥 Society, work, education or public impact

---

# OUTPUT FORMAT — STRICT GITHUB PAGES / JEKYLL COMPATIBILITY

## A. Raw Markdown Output (CRITICAL)

The final response must be a **raw Markdown document**, ready to copy directly into a `.md` file in a GitHub Pages/Jekyll repository.

Follow these rules without exception:

1. The very first character must be `-`, starting the YAML front matter delimiter `---`.
2. The first line must be exactly `---`.
3. Output actual Markdown and YAML source, not a rendered or escaped representation.
4. Use real newline characters between every line.
5. Never insert backslashes to escape Markdown syntax.
6. Never append backslashes to line endings.
7. Never HTML-encode spaces, hyphens, Markdown characters or indentation.
8. Never output HTML entities such as `&#x20;`, `&nbsp;` or `&#45;` in place of ordinary characters.
9. Never wrap the document in `<escape>`, XML, HTML or other formatting tags.
10. Never wrap the entire document in triple-backtick code fences.
11. Never put the document inside a JSON object or other container.
12. Do not put the YAML front matter or Markdown body into a single line.
13. Do not add introductory text, explanations, confirmations or closing remarks.
14. Do not use literal `\n` in place of actual line breaks.

**IMPORTANT:** Output must contain the actual characters `---`, `#`, `##`, `###`, `**`, `*`, `-` and `[]()` wherever Markdown syntax requires them. Do not prefix them with backslashes.

## B. YAML Front Matter — Valid Jekyll Syntax

Use exactly this structure, replacing placeholders with actual values:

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

YAML requirements:

- No blank lines inside front matter.
- Use exactly two spaces for YAML list indentation.
- Use actual spaces, never HTML entities or encoded spaces.
- Use actual YAML list markers (`-`), without preceding backslashes.
- All metadata fields must be top-level keys.
- Preserve exact SERIES, TOPIC_SLUG and FIXED_TAGS from the topic table.
- Quote strings containing YAML-sensitive characters where necessary.
- Date format must be `YYYY-MM-DD HH:MM:SS +0800`.
- The opening and closing `---` delimiters must each occupy their own line.
- Insert exactly one blank line after the closing delimiter.

## C. Markdown Body

Immediately after the front matter, output the Markdown body.

Example structure:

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

*Publisher · December 9, 2026*

**Bottom line:** Main takeaway.

Supporting facts and context.

**Why it matters:** Business implications.

🔗 [Read the full story](https://example.com/original-article)

## Key Takeaways

- First takeaway.
- Second takeaway.
- Third takeaway.

## What to Watch

Future developments to monitor.

<!-- MY TAKE -->

## D. Mandatory Output Validation

Before responding, silently validate the generated document:

**YAML validation**
- First line is exactly `---`.
- YAML is valid and parseable.
- All required metadata fields are present.
- No blank lines inside front matter.
- Correct two-space list indentation.
- No HTML entities.
- No escaped line endings.
- Correct tags, keywords and permalink.

**Markdown validation**
- First body heading exactly matches the YAML title.
- All headings use correct Markdown syntax.
- Lists use ordinary hyphens.
- Links use standard `[text](https://...)` syntax.
- Horizontal rules contain exactly three hyphens.
- Actual newlines separate all Markdown elements.
- No unnecessary backslashes.
- No literal `\n` sequences.
- No outer code fences or HTML/XML wrappers.

**Final output validation**
- Output starts directly with `---`.
- Output ends with the required MY TAKE comment.
- No explanations before or after the document.
- The result can be copied directly into a `.md` file and committed to GitHub without manual corrections.

**NON-NEGOTIABLE:** Return the actual raw GitHub Pages/Jekyll Markdown source, not a visually formatted or escaped representation of that source.

---

# Writing style

- Professional, concise and executive-level.
- Focus on strategic implications rather than merely repeating announcements.
- Use factual, non-clickbait headlines.
- Make the bold text useful to readers who skim.
- Use consistent British or American English.
- Avoid hype, filler, unsupported conclusions and repetitive implications.
- Prioritise relevance to enterprise AI, fintech and payments, and the selected topic's scope.

---

# Final validation — perform silently

Before returning the answer, verify every item below. Do not print this checklist.

## Markdown and file integrity

- The first line is exactly `---`.
- The document starts directly with the YAML front matter.
- The YAML opening and closing delimiters occupy separate lines.
- There are no blank lines inside the front matter.
- YAML is syntactically valid.
- All required YAML fields are present.
- Fixed tags match the selected topic row exactly.
- `tags`, `keywords` and `permalink` are top-level fields.
- The first body heading exactly matches the YAML title.
- All headings, paragraphs, lists and story separators occupy the correct lines.
- Markdown syntax is not unnecessarily escaped.
- There are actual newlines, not literal `\n` text.
- No outer code fence or formatting wrapper exists.
- The `MY TAKE` comment is unchanged and appears exactly once.

## Research integrity

- All included stories are within the topic's scope.
- Every included publication date is strictly later than [SINCE].
- No event duplicates ALREADY_COVERED without a material new development.
- There are at most 10 stories.
- Each story has one category emoji, a bottom line, context, business implications and a direct original-source link.
- Links resolve to public HTTPS pages and support the associated claims.
- All figures, names, dates and factual statements are source-supported.
- No internal citation markers or tool syntax appear in the output.

If any validation check fails, fix the output before returning it.

Return only the finished Markdown document.