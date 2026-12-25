---
layout: post
title: "Marketing Engineers: How One Person Runs More Experiments With AI Agents"
series: "AI Marketing"
description: "What a marketing engineer does, and how to build your first AI marketing agent from 20 sales calls, with a prompt, folder layout and guardrails."
date: 2026-12-25 20:50:00 +0800
type: post
published: true
status: publish
categories: [Marketing, AI]
tags:
- ai-agents
- marketing-engineer
- growth
- indie-developer
- startup
keywords: [marketing engineer, AI marketing agents, customer language, sales call analysis, growth experiments, solo founder marketing]
permalink: /marketing-engineer-ai-agents/
---

Suppose you sell scheduling software to plumbers. You could advertise "automated scheduling." Or you could use a line that a customer might say on a call: "I'm tired of taking calls during dinner."

The second one describes an evening the buyer has actually had. The first describes a feature.

That example comes from [Greg Isenberg](https://x.com/gregisenberg)'s article *Marketing Engineers: 100x More Experiments with AI agents*. This post is a summary of its main ideas in my own words, arranged as a plan you can start on this weekend.

<!--more-->

## What is a marketing engineer?

A marketing engineer finds the customer insight and also ships the thing that uses it. That could be a landing page, an ad, a calculator or an email, with AI agents doing most of the production.

The role matters because ideas were rarely the constraint. Shipping them was. A small idea used to need a designer, a developer, an analyst and a few meetings, so it lost out to bigger projects. When one person can build and launch it alone, small, specific ideas become worth testing.

Isenberg's argument is that teams running more good experiments learn faster, and that learning speed wins. The word "good" matters: a hundred tests of a vague message teach you very little.

## Start with one agent, not ten

The tempting mistake is to launch a whole team of agents on day one. You then have several unreliable workflows to debug at once.

Build the **customer language agent** first, because its output feeds everything else. Export 20 or more sales calls, support threads or user interviews as text files, then give your coding agent a prompt like this:

```text
Read every file in evidence/calls/.

1. List each problem customers describe, in their exact words.
2. Group similar problems. Name each group the way a customer would.
3. For each group, include up to three verbatim quotes with the source file.
4. Rank the groups by how many different customers raised them.
5. Mark anything that only one customer said.

Do not paraphrase quotes. If a file cannot be read, tell me which one.
Save the report to evidence/customer-language/.
```

Check the first report against the calls themselves. Expect errors, such as one talkative customer dominating the ranking. Correct the prompt each time, and schedule it weekly only once you trust it.

**No sales calls yet?** For an app, reviews, support emails and community threads are reasonable substitutes. Remove personal details before you give any customer data to an AI tool, and check that you're allowed to use it that way.

## Give the agent something to know

Generic output usually means thin context. Keep what you know about the business in a plain folder that every agent reads first:

```text
growth/
├── START-HERE.md         # what you do, for whom, current priorities
├── company/
│   ├── customer-fit.md   # who buys, who stays, who to avoid
│   └── offers.md         # prices, approved claims, limits
├── brand/
│   ├── voice.md          # copy you liked or rejected, and why
│   └── opinions.md       # what you believe that competitors don't
├── evidence/             # calls, tickets, reviews, reports
└── decisions/            # failed tests and corrections
```

Two habits keep it useful:

- **Be specific.** "Small businesses" tells an agent almost nothing. A named type of company, a size and a frustration give it something to work with.
- **Control what counts as fact.** Agents can add findings to `evidence/`, but only a person should edit `company/`. Otherwise a guess can turn into policy.

## Track customers, not clicks

Give every campaign an ID and use it everywhere: links, ad names, email sequences and customer records. Then keep one table with a row per campaign.

| Campaign | Spend | Leads | Customers | Revenue | Churned |
|---|---|---|---|---|---|
| `C001_dinner-angle` | | | | | |
| `C002_price-angle` | | | | | |

A spreadsheet is enough to begin with. The aim is to see which campaign brought in people who paid and stayed, because a campaign with cheap sign-ups can still lose money.

Decide what counts as a win before you launch: the budget, the number of days and the result you need. It's hard to be objective about that afterwards.

## Put guardrails in the tools

"Ask me before sending" in a prompt is a request, and a model can miss it. Permissions are more dependable:

- Start with **read-only** access to your data.
- Let agents **draft** emails, not send them.
- Create ads **paused**, so a person switches them on.
- Enforce spending caps and do-not-contact lists in **code**.

Widen access one workflow at a time, as each one proves reliable.

## What to add next

Once the first agent works, add others one by one:

| Agent | Its job |
|---|---|
| Buying trigger | Spots events that create a need, such as a new location or funding |
| Search | Finds pre-purchase questions and builds genuinely useful pages for them |
| Creative | Produces ads built on different reasons to buy |
| Closed-lost | Records why deals failed and flags when that reason goes away |
| Performance | Reports weekly on what to keep, stop, change or test |

For the creative agent, aim for different ideas instead of reworded headlines. Isenberg says that Meta's newer ad system treats lookalike ads as roughly one ad, so fifty small variations add little. Organic posts are a cheap way to test hooks before you pay to promote one.

## A plan for this weekend

1. Collect 20 customer conversations, reviews or support threads.
2. Write `START-HERE.md` and `customer-fit.md`. One page each is plenty.
3. Run the prompt above and check the report against the sources.
4. Pick the problem that the most customers raised.
5. Build one simple landing page with a customer's phrase as the headline.
6. Give it a campaign ID, decide what a win looks like, and publish it.

If you're a developer, building the page will be the easy part. Spend the extra time on the conversations, because that's where the headline is.

---

**Source:** Greg Isenberg ([@gregisenberg](https://x.com/gregisenberg)), *Marketing Engineers: 100x More Experiments with AI agents*, published on X. He also covers the topic in [this podcast episode](https://youtube.com/watch?v=8ZC1G1ezN5o). The prompt, table layouts and weekend plan here are adapted, not copied, from his article.