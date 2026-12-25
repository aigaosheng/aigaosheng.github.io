---
layout: post
title: "How to Reverse Engineer Anything with AI Agents"
series: "AI Agents"
description: "Greg Isenberg's free textbook on studying features, content and funnels with AI agents, and on building what a competitor can't copy."
date: 2026-12-25 21:00:00 +0800
type: post
published: true
status: publish
categories: [AI]
tags:
- ai-agents
- reverse-engineering
- competitor-research
- indie-hacking
- prompts
keywords: [reverse engineer anything, REA, AI agents, competitor teardown, clean room, funnel analysis, Claude Code, MCP]
permalink: /reverse-engineer-anything-with-ai-agents/
---

> **Credit.** This post is a transcription of *How to Reverse Engineer Anything with AI Agents* (a free textbook, 2027 edition) by **Greg Isenberg**, [@gregisenberg](https://x.com/gregisenberg). All rights belong to the author. Diagrams have been converted to tables.
{: .credit}

* TOC
{:toc}

## 1. The whole book in one picture

**Reverse engineer anything:** if you can see it, an agent can help you work out how it was made.

| What anyone can take apart | What they can't see from outside |
|:--|:--|
| Apps | Audience |
| Pricing | Trust |
| Signup | Data |
| Ads | Rights |
| Content | Community |

**Figure 1.1** *The whole book in one picture. The top row is visible, so it gets copied. The bottom row is where the value moves.* (In this version, the top row is the left column and the bottom row is the right column.)

For most of the history of software, seeing how a product worked took a specialist and weeks of patience. A company could ship something, keep the insides closed, and count on almost nobody looking.

In October 2026 a free tool called REA went viral. It lets an AI agent open up an app and explain how one feature works. That month a developer gave away free versions of some well-known design apps, built with AI agents.

This book shows you how to do it well. It covers the agent setup, how to take apart a feature, a piece of content and a funnel, and what to build so that being copied doesn't sink you. One made-up company runs through every chapter.

## 2. Why this works now

Reverse engineering means working out how a finished thing was made by studying the thing itself. It used to take rare skills, and now an AI agent does most of the reading. **If people can see it, they can find out how it works and build their own version.** So everything that can be reverse engineered will be, and this book shows you how to do it well.

> **Teardown.** Taking a product apart to see how it works. Car makers have done it to each other's cars for decades.
>
> **REA.** Short for Reverse Engineer Anything. A free tool, first published in April 2026, that connects a coding agent to the programs experts use to inspect software.

**Table 2.1** *October 2026: the story, and what happened*

| The story people told | What happened | Why it still matters |
|:--|:--|:--|
| **REA can copy any app** | Its own README says it doesn't recover source code or copy an app by itself. | It can explain one feature at a time, and that is enough to rebuild that feature. |
| **People copied popular apps with it** | Those demos were made from a screenshot and a prompt, without REA. | The cheapest teardown needs no special tool. |
| **One developer rebuilt famous design apps with it** | He says he refused to use it, and worked from public file formats and how the apps behave. | It showed how far a small team with agents can get from the outside. |

### 2.1 Why a rough copy matters

That same month, one developer released free, open-source apps modeled on Adobe's creative tools. By his own account they were early and far from finished. They still got a huge amount of attention, because they showed that a small team with agents could rebuild the visible part of well-known software. Once people believe that, they start asking what else a company offers.

> **Sources.** Codeatic and BriefFlash, October 2026. The developer described the apps as early versions.

| Date (2026) | Stars on REA's GitHub page |
|:--|--:|
| Start of October | 10K |
| 13 October | 144K |
| 20 October | 343K |
| **1 November** | **417K** |

**Figure 2.1** *Stars on REA's GitHub page in 2026, in thousands. The first bar means under 10,000. A star is a bookmark, so read this as interest. (PiyushAI, BriefFlash, Codeatic, Awesome REA)*

> **The example.** This book follows Pawbook, a made-up booking app for dog groomers. It has two founders and 400 salons paying $49 a month.

**Exercise.** Write down three things a stranger can learn about your business in ten minutes without logging in. Those are the first things that will be copied.

## 3. Two depths: look, then use

People talk about reverse engineering as one thing. There are two depths this book teaches, and both stay outside the product. **Most of what you want to know is at the first depth, in plain view.** Start there every time, and only move to the second when the surface can't answer your question.

> **Depth.** How far inside a product you go to learn how it works.

**Table 3.1** *The two depths*

| Depth | What you study | What you learn |
|:--|:--|:--|
| **1. Look** | What anyone can see: screens, pricing, ads, emails, posts and reviews | What they sell, to whom, and in what order |
| **2. Use** | How a product behaves while you use it as a paying customer | How one feature works, step by step |

### 3.1 Why the cost fell

Studying a competitor used to be slow, so few people did it well. Someone had to read every ad, save every email and sit through every review. An agent can now read 300 ads, a year of pricing pages and 2,000 reviews in an afternoon, and tell you what repeats.

There is a third depth, which is opening an app's own files with a tool like REA. This book doesn't teach it. You rarely need it, as the test below suggests.

> **Why stop at two?** Everything in this book uses things you can see in public or as a customer.

### 3.2 A test worth knowing

Nick Saraev had Claude rebuild a simple Mac app twice, once with REA and once without. The version without REA finished first and worked, though it felt a little slow. The REA version took three or four more minutes, looked almost the same as the real app, and drew faster.

That was a single run. It suggests that looking gets you most of the way.

> **Source.** Lucija Tomsic's write-up of the video, October 2026.
>
> **Pawbook.** The founders learn more from a rival's public help docs than from anything else.

### 3.3 When to move to the second depth

Move on when your question starts with how. Using the product tells you how the booking flow works, what the reminder says and when it arrives. Pawbook's founders paid for a month of a rival's app and booked ten test appointments under their own names.

> **Take notes as you go.** Screenshot every screen and save it to the folder from chapter 4.

**Exercise.** Pick one competitor. Spend 30 minutes looking, with no login, and write down ten things you learned. Circle the one that surprised you.

## 4. Set up your teardown agent

You don't need a special tool to start. You need an agent that can browse and read files, a folder to keep evidence in, and three rules. **Give the agent a folder and one job, and make it show where every finding came from.**

> **Agent.** An AI model that can use tools and work through several steps to finish a job.

```text
teardown/
  target.md      who we are studying, and why
  evidence/      screenshots, emails, pages, transcripts
  findings.md    each one seen, inferred or unknown
  spec.md        what it does, in our own words
  ours.md        what we will build differently
```

**Figure 4.1** *The folder. Every session starts by reading target.md and findings.md.*

**Table 4.1** *What to use at each depth*

| Depth | Agent and tools | A good first job |
|:--|:--|:--|
| **1. Look** | Any agent with a browser, like Claude, ChatGPT, Gemini or Grok | Read their site, pricing and 200 reviews, and list what repeats |
| **2. Use** | A coding agent with a folder, like Claude Code, Codex or Cursor | Sort 30 days of saved emails and screenshots into a timeline |

### 4.1 Three rules to give the agent

| Rule | Why |
|:--|:--|
| **Every finding names its source** | You can go back and check it |
| **A guess is labeled as a guess** | Agents fill gaps with confident answers |
| **Nothing is carried across: no code, text, icons or design** | It keeps what you build your own |

> **Put the rules in target.md** so every session reads them first.

### 4.2 What it costs

Both depths work on a paid chat plan with a free browser tool from chapter 5. The real cost is the products you sign up for, so pick two or three competitors and pay for a month.

> **The model sees it too.** Whatever your agent reads is sent to the AI model you use, so keep private files out of the folder.

**Exercise.** Make the folder today. Put one competitor in target.md, with one sentence on what you want to learn from them.

## 5. The toolkit

Three kinds of tools show up in this book: MCPs, skills and public libraries. **Most of the work needs only a browser tool and the free public libraries, so set those up first.** Check each one before you install it, because this list goes stale fast.

> **MCP.** A standard plug that lets an agent use another tool, like a browser.
>
> **Skill.** A saved set of instructions an agent loads for one kind of job.

**Table 5.1** *The toolkit, by depth, as of December 2026*

| Tool | Kind | What it does for you | Depth |
|:--|:--|:--|:--|
| **Playwright MCP** | MCP, free | Lets the agent open pages, click through a signup and take screenshots | 1, 2 |
| **Chrome DevTools MCP** | MCP, free | Lets the agent read what your own Chrome sends and receives while you use a product | 2 |
| **Firecrawl** | MCP | Turns web pages into clean text an agent can read | 1 |
| **Meta Ad Library, Google Ads Transparency Center, TikTok Creative Center** | Public libraries | Show the ads a company is running | 1 |
| **Wayback Machine** | Public archive | Shows old versions of a page | 1 |
| **Whisper** | Open-source model | Turns the audio of a video into text | 1 |
| **Your own skill file** | Skill | Makes the agent follow your rules every time | 1, 2 |

### 5.1 Write your own skill

The three rules from chapter 4 make a good first skill. Save them in one file and have your agent load it for every teardown.

```text
teardown-skill.md
Use this when I ask you to study a competitor.
1. Read target.md and findings.md first.
2. Every finding names its source.
3. Label every guess INFERRED.
4. Never copy code, text, icons or design.
5. Use only what a customer can see.
```

**Figure 5.1** *A starter skill. Add to it every time the agent gets something wrong.*

> **Sources.** ESEOspace, Glasp and Creatify, late 2026. I have not tested every tool here.
>
> **Leave alone:** anything that hides who you are, makes fake accounts, scrapes a social platform, or gets around a paywall or a license check.

**Exercise.** Connect one browser MCP to your agent today. Ask it to open a competitor's pricing page and save a screenshot to evidence/.

## 6. Taking apart one feature

The people who get the most from a teardown don't ask for a copy of an app. They ask how one thing works. **Pick one feature you admire, and ask for evidence instead of a copy.** A request for a whole app gets you a confident guess. A request about one feature gets you something you can check.

> **Stay outside.** Everything in this chapter uses what you can see as a paying customer.

1. Pick one feature
2. Collect what you can see
3. Label every finding
4. **Write a spec in your words**
5. Build from the spec

**Figure 6.1** *The five steps. The spec is the only thing that crosses from studying to building.*

> **Spec.** A plain description of what something does, with no code in it.

### 6.1 Seen, inferred, unknown

Sort every finding into one of three piles. Pawbook's founders want to know how a bigger rival, GroomDesk, fills cancelled slots from its waitlist.

| Finding | Label | What to do |
|:--|:--|:--|
| **A text goes out when a slot opens** | Seen | Build on it |
| **It seems to text whoever waited longest** | Inferred | Test it with two accounts |
| **What happens when two people reply at once** | Unknown | Decide it yourself |

> **The labels** come from a write-up of REA. They work with any agent. (Tomsic, 2026)
>
> **GroomDesk** is made up too.

### 6.2 Two rooms

One session studies the product and writes the spec. A second session builds from the spec and never sees the original. Careful teams have worked this way for decades, to keep copied code out.

```text
Study how [feature] works in [a product I pay for].
Use only what a customer can see. Don't open its files.
List each finding as SEEN, INFERRED or UNKNOWN,
and say where you saw it.
Don't copy code, text, icons or design.
Then write a plain spec of the behavior
in your own words.
```

**Figure 6.2** *A prompt for the first room.*

> **Clean room.** The name for this method. The builders never look at the thing being studied.
>
> **Unknown is useful.** Each one is a decision you get to make your own way.

**Exercise.** Pick one feature in a product you pay for. Write a one-page spec of how it behaves, using only what you can see as a customer. Mark each line seen, inferred or unknown.

## 7. Taking apart content

Content is the easiest thing to take apart, because all of it is public. A format that works gets copied within days. **Study the structure of what works, and leave the words, the footage and the face alone.** The structure tells you what an audience wants. The rest belongs to the person who made it.

> **Outlier.** A post that did far better than that account's usual. It tells you the idea worked, and the follower count didn't do the work.

**Table 7.1** *What to pull from the 20 best posts in your niche*

| Part | What to write down | Why it matters |
|:--|:--|:--|
| **First 3 seconds** | The exact first line, and what is on screen | It decides whether anyone stays |
| **Promise** | What the viewer is told they will get | It shows what the audience wants |
| **Shape** | The order of the parts, and how long each one runs | This is the part you can reuse |
| **Turn** | The moment something changes or surprises | It is why people finish |
| **Comments** | Questions that were asked more than once | Each one is a post you could make |

### 7.1 How to run it

Collect 20 posts that did at least five times that account's usual views. Using a multiple keeps big accounts from drowning out good ideas. Have an agent transcribe each one and fill in the table. Then look for what more than half of them share.

> **Where to find them.** Sort an account's videos by most viewed.
>
> **Collect them by hand.** Don't point a scraper at X, LinkedIn or Instagram.

| Part of the video | Steps (each step is 5 seconds) | Length |
|:--|:--|--:|
| **A matted dog, no words** | 1 | 5 s |
| "Give me 40 minutes" | 2 | 5 s |
| The groom, sped up | 3 to 7 | 25 s |
| The reveal and the owner | 8 to 9 | 10 s |

**Figure 7.1** *Pawbook's made-up result: the shape that 14 of 20 grooming videos share.*

> **Pawbook** films its own customers' before and afters in that shape, with a no-show number at the end.

### 7.2 Make the answer, leave the original

Use the shape with your own story and your own proof. Then make the post the comments keep asking for. A borrowed format has a short life, since everyone else found it the same week. What lasts is the part that only works with you in it.

> **Borrow the shape.** Never the script, the clip, the thumbnail or the face.

**Exercise.** Find 20 posts in your niche that did five times the account's usual. Fill in the table for each one, and circle what more than half of them share.

## 8. Taking apart a funnel

A funnel is the path from a stranger hearing about a company to paying it. Every step of a competitor's funnel leaves something public behind. **You can rebuild most of a competitor's plan from seven public places.** None of them need special access.

> **Be a real customer.** Sign up under your own name, and pay if you use the product. Don't make fake accounts or pretend to be someone else.

**Table 8.1** *Seven public places*

| Where to look | What it tells you | What to do with it |
|:--|:--|:--|
| **Ad libraries from Meta, Google and TikTok** | Which ads they run, and when each one started | Study the ads that have run for months. They are probably working. |
| **Their pricing page, today and a year ago** | What they charge, and what they changed | The Wayback Machine keeps old versions. |
| **Signing up** | Every screen and every email for 30 days | Screenshot each step. Note when they ask for money. |
| **Reviews, one star and five star** | What customers hate and what they love | Build for the complaints that repeat. |
| **Job posts** | What they plan to build next | A hire for a new market shows where they are going. |
| **Help docs and changelog** | What they shipped, and how it works | Help docs often explain a feature in full. |
| **What AI says about them** | How a chatbot describes them to a buyer | Ask the same question about your company. |

### 8.1 Put it on a schedule

Pick five competitors. Have an agent check these seven places every Monday and send you only what changed. When nothing moved, it should stay quiet. You are looking for changes, like a new price, an ad that has run for 90 days or a new job post.

> **Wayback Machine.** A free archive of old versions of web pages, at [web.archive.org](https://web.archive.org).
>
> **Changelog.** A public list of what a product shipped, by date.

### 8.2 What Pawbook found

The founders signed up for GroomDesk and saved every email. Day 3 offered a setup call, day 7 offered a discount, and nothing came after day 14. So Pawbook added a day 21 email with each salon's no-show report, which only Pawbook has the data to send.

> **Notice the last part.** A rival can copy the email. They can't copy the data inside it.

**Exercise.** Sign up for your closest competitor today, with your real name. Save every email for 30 days in one folder, and write the day number on each.

## 9. Five prompts to copy

Each prompt does one job and writes to the folder from chapter 4. **A good teardown prompt asks for sources and labels, and tells the agent what not to copy.** Change the words in brackets.

> **One job each.** An agent given three jobs in one prompt does all of them badly.

### 9.1 The depth one sweep

```text
Read [competitor]'s site, pricing page and 200 recent reviews.
List what repeats, with a link for each finding.
Label each one SEEN or INFERRED.
Save it to findings.md. Don't copy their wording.
```

> **Chapters 3 and 8.** Run it on one competitor at a time.

### 9.2 The funnel timeline

```text
Read every email and screenshot in evidence/.
Build a day-by-day timeline of what they sent and asked for.
Mark the day they first ask for money.
List three gaps we could fill.
```

> **Chapter 8.** Works after you have saved 30 days of emails.

### 9.3 The content table

```text
Here are 20 transcripts of posts that were outliers.
For each: first line, promise, shape, turn, repeat questions.
Tell me what more than half of them share.
Don't write a script. Give me the shape only.
```

> **Chapter 7.** The last line keeps the agent from copying a script.

### 9.4 The second room

```text
Read spec.md and nothing else.
Build [feature] from it, in our codebase and our design.
Where the spec is unclear, stop and ask. Don't guess.
Never search for or open the original product.
```

> **Chapter 6.** Start a fresh session for this one, so it has never seen the original.

### 9.5 The teardown of your own company

```text
Act as a competitor studying [my company] from outside.
Use only public pages. List what you could copy in a month.
Then list what you couldn't copy, and why.
Rate us none, some or strong on the six rows in chapter 10.
```

> **Chapter 10.** This one is the fastest, and it only needs your website.

**Exercise.** Run prompt 9.5 on your own company tonight. Then compare the answer with your own list from chapter 10.

## 10. What can be seen, and what can't

Draw a line through your business. Above it is everything a stranger can see or work out from outside. Below it is everything they can't. **When anyone can take a product apart, the value of a business moves below the line.** What sits above still matters, but it won't stay yours for long.

> **From my own work.** I've said for years that products can be copied and communities can't. This chapter is the longer version.

**Table 10.1** *Above the line: what a stranger can copy*

| Thing | Where they see it |
|:--|:--|
| **Features** | In the app, one at a time |
| **Pricing** | On your pricing page |
| **Signup and emails** | By signing up |
| **Positioning and words** | On your homepage |
| **Ads** | In public ad libraries |
| **Content formats** | In your feed |

> **Server side.** Anything that ships to a customer's device can be read. Work that runs on your own servers is much harder to inspect. (Codeatic, 2026)
>
> **So:** if one calculation is what makes you better, keep it on your side.

| Below the line | What it is | Examples |
|:--|:--|:--|
| **Audience** | People who chose to hear from you | An email list, a show, a following |
| **Trust** | A record of doing what you said | Reviews, referrals, years of service |
| **Data** | Things only you have measured | Your customers' history |
| **Rights** | Permission that others lack | Licenses, contracts, approvals |
| **Know-how** | Why each thing is the way it is | The 50 ideas you tried that failed |
| **Community** | Customers who know each other | A group, a meetup, a forum |

**Figure 10.1** *Below the line: six things a teardown can't carry away. Most businesses are strong in one or two.*

> **Pawbook above:** a calendar, text reminders and a $49 price.
>
> **Pawbook below:** four years of no-show history from 400 salons, and a Facebook group of 6,000 groomers the founders run.

### 10.1 A quick test

Imagine a competitor ships a perfect copy of everything above your line tomorrow, at half your price. Write down why a customer would stay. If the page is empty, the visible part was the whole business.

> **One rule.** Use this book only on things you can see in public or as a paying customer.

**Exercise.** Draw your line. List five things above it and five below. If you can't reach five below, choose one to start building this quarter.

---

*Original text and figures by Greg Isenberg, [@gregisenberg](https://x.com/gregisenberg).*