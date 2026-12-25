---
layout: post
title: "How to Become a Marketing Engineer"
series: "Marketing Engineer"
description: "Greg Isenberg's free textbook on building one system that finds customers and keeps them: research, content, search, ads, outbound, email and onboarding."
date: 2026-12-25 20:53:59 +0800
type: post
published: true
status: publish
categories: [Marketing]
tags:
- marketing-engineer
- ai-agents
- growth
- indie-dev
keywords: [marketing engineer, AI agents, growth marketing, GTM engineer, AI search visibility, ad creative testing, onboarding emails, indie developer marketing]
permalink: /how-to-become-a-marketing-engineer/
---

*Written by Greg Isenberg ([@gregisenberg](https://x.com/gregisenberg)), from his free textbook, 2027 edition. This post covers chapters 1 to 11 of 13. All credit for the text and figures goes to the author.*

**Figure 0.1** *The whole job. Each channel sends what it learns back to the middle, and the next campaign starts from there.*

| | Channels |
|---|---|
| *Finding customers* | Content, Search, Website, Ads, Outbound |
| **One system** | what customers say, what happened, and agents that act on both |
| *Keeping them* | Partners, Email, Onboarding, Retention, Referrals |

A few years ago, launching one idea took a writer, a designer, a developer, a media buyer and an analyst. It took six weeks, and most ideas died waiting.

One person can now do all of it in a few days, if they know marketing and they know how to build. Companies have started calling that person a marketing engineer.

This is the textbook I would give someone starting today. It covers the whole job, from the first customer interview to the reason people stay. One made-up company runs through every chapter, so you can see how the pieces connect.

## Contents

1. [What a marketing engineer does](#what-a-marketing-engineer-does)
2. [The system has five layers](#the-system-has-five-layers)
3. [The brain and the data](#the-brain-and-the-data)
4. [Research and positioning](#research-and-positioning)
5. [One idea, every channel](#one-idea-every-channel)
6. [Content and social](#content-and-social)
7. [Search and AI answers](#search-and-ai-answers)
8. [Treat the website like a product](#treat-the-website-like-a-product)
9. [Ads and the creative engine](#ads-and-the-creative-engine)
10. [Outbound and partners](#outbound-and-partners)
11. [Email, onboarding and staying](#email-onboarding-and-staying)

---

## 1. What a marketing engineer does {#what-a-marketing-engineer-does}

A marketer decides what to say, who to say it to, and where. An engineer builds things that keep working after they leave the room. A marketing engineer does both. <mark>They build the system that finds customers and keeps them, and then they run it.</mark>

> **Agent.** An AI model that can use tools and work through several steps to finish a job.

> **The title is new.** In the year to August 2026, 173 people started a job called marketing engineer, up 77%. (Live Data Technologies, via the WSJ)

Say a company wants more customers from search. A marketer writes a brief. A marketing engineer builds the agent that finds the questions buyers ask, drafts the pages, publishes them after a person approves, and reports which ones brought in revenue.

**Table 1.1** *Five jobs that get mixed up*

| Job | The question they answer | What is left when they go home |
|---|---|---|
| **Marketer** | What should we say, and to whom? | A campaign |
| **Growth hacker** | Which test moves the number? | A list of test results |
| **GTM engineer** | How do we feed the sales team? | Lead lists and outreach that run themselves |
| **Forward deployed engineer** | How do we get AI working inside this customer? | A working tool in one company |
| <mark>**Marketing engineer**</mark> | How do we find customers and keep them, in every channel? | A system that runs research, content, ads, email and reporting |

### 1.1 The two halves

Job ads ask for both. The marketing half takes years: talking to customers, positioning, writing, knowing how each channel works. The building half is quicker to pick up now, because a coding agent writes most of the code. You still have to read it, run it, and notice when a number is wrong.

> **Pay.** The median was $160K across 177 US ads that listed a salary. Most were tech companies. (CXL, 2026)

**Figure 1.1** *What 709 job ads for marketing engineers and similar roles ask for. (CXL, 2026)*

| Skill | Share of ads |
|---|---:|
| AI agents and workflows | 85% |
| Marketing skills | 78% |
| Measurement | 65% |
| Some code | 62% |
| Data: SQL, CRM | 51% |
| Search and AI visibility | 20% |

> **Read the last bar again.** Only 20% of ads mention search and AI answers. If you get good at chapter 7, you will have something most applicants don't.

**Exercise:** Open five job ads for a marketing engineer, a GTM engineer and a growth engineer. Circle every task that appears more than once, and mark the ones you can already do.

---

## 2. The system has five layers {#the-system-has-five-layers}

Most people collect AI tools. They have one for images, one for email and one for posts, and none of them know what the others did. <mark>A system is different because every part reads from the same place.</mark> The email agent knows which ad a person clicked, and the content agent knows what people asked support last week.

> **Build from the bottom.** When an agent gives bad answers, the problem is usually one layer below it.

**Figure 2.1** *The five layers, with tools you could use for each. Chapter 3 builds the bottom two.*

| Layer | What it holds | Tools |
|---|---|---|
| **Measure** | What worked, what is next | PostHog, Stripe, a memo |
| **Channels** | Where customers meet you | Site, search, email and more |
| **Agents** | The work, done on a schedule | Claude Code, Codex, Cursor |
| <mark>**Brain**</mark> | What the company knows | A folder of short text files |
| **Data** | What actually happened | BigQuery, Supabase |

> **Warehouse.** One database that holds copies of your data from every tool, so you can ask questions across all of them.

> **MCP.** A standard plug that lets an agent use another tool, like your CRM or your ad account.

### 2.1 Read from one place, act in many

Copy your data into the warehouse once an hour, and have agents read it there. They should only talk to an ad platform or an email tool when they have something to send. If an agent asks five tools live, it hits rate limits and has to match up customers in its head, and that is where made-up numbers come from.

> **Cody Schneider** teaches this rule, and it is worth watching him do it live.

### 2.2 Three kinds of agent

**Table 2.1** *How far to trust each one*

| Kind | What it does | How much you trust it |
|---|---|---|
| **Readers** | Go through calls, reviews, tickets and rankings | Let them run alone |
| **Makers** | Draft pages, posts, ads, emails and tools | Read everything before it goes out |
| **Movers** | Send, publish, pause and spend | Narrow permission, limits in code |

> **Limits in code.** Telling an agent "always ask me first" is a request. A key that can't spend money is a limit.

> **Start with four things:** a coding agent, one database, your analytics, and one channel you already use.

**Exercise:** Draw your own five layers. Write the tools you use today in each one. Most people find the bottom two are empty.

---

## 3. The brain and the data {#the-brain-and-the-data}

Before you build an agent, write down what a good new hire would need to know. Six short files are enough. <mark>Agents learn more from examples than from adjectives</mark>, so paste in five emails you love and five you rejected, with one line on why.

> **Fastest way to fill it.** Record yourself explaining the company for 20 minutes. Have an agent sort the transcript into the six files and list what is missing.

> **One rule.** Agents can suggest changes. Only a person can save them. Otherwise one bad guess becomes company policy.

```text
marketing-brain/
  start-here.md        who we are, what matters now
  customers.md         who stays, who leaves, why
  offers.md            prices, promises we can make
  voice.md             5 things we love, 5 we rejected
  opinions.md          what the founder believes
  failed.md            what we tried that didn't work
```

**Figure 3.1** *The folder every agent reads before it starts.*

### 3.1 Give every idea one ID

Give each campaign idea a number and use it everywhere it goes. Without one, you can't tell which idea brought in a customer, because the ad, the email and the page all have different names.

> **The example.** This book follows one made-up company. It answers the phone for plumbers when they can't. PL014 is its campaign about calls during dinner.

**Table 3.1** *Where PL014 shows up*

| Place | How it looks |
|---|---|
| **Link** | `utm_campaign=PL014` |
| **Ad name** | `PL014_dinner_video_v2` |
| **Landing page** | `/plumbers/dinner?c=PL014` |
| **CRM deal** | A field called "first idea" |

> **No ID?** Mark the deal "unknown." Don't let an agent guess.

### 3.2 The table to build first

```sql
select idea, sum(spend) as spend, sum(customers) as customers,
       sum(margin_60d) / nullif(sum(spend), 0) as payback
from   ideas_by_month
where  month = '2026-10'
group  by idea
order  by payback desc
```

One row for each idea, from every channel, next to the money it brought in. If you only finish one thing this month, finish this.

> **Payback.** Profit from new customers in their first 60 days, divided by what you spent to get them. Above 1.0, you have your money back.

**Exercise:** Make the six files today, even if each one is three lines. Then ask your agent to write an email to a customer, once with the folder and once without it. Compare them.

---

## 4. Research and positioning {#research-and-positioning}

Everything you make later depends on this chapter. <mark>Your customers have already written your best headline.</mark> It is in a sales call, a support ticket or an angry review, and an agent can read all of them every week.

> **Angle.** One reason to buy, for one kind of person.

**Table 4.1** *What to feed the research agent*

| Source | What to pull out |
|---|---|
| **Sales calls** | The sentence they use for the problem |
| **Support tickets** | Where people get stuck, and what they expected |
| **Lost deals** | The real reason, and what would bring them back |
| **Competitor reviews** | What people were promised and didn't get |
| **Reddit and forums** | How they explain it when no company is listening |
| **Refunds** | Which promises to stop making |

> **Prompt.** "Copy the exact sentences where a person describes the problem. Add the file name. Leave out any quote you can't find word for word."

> **Expect mistakes.** The first pass listens too much to one chatty customer. Correct it three or four times and save the corrections.

**Figure 4.1** *A quote is only useful once it has proof and an offer behind it.*

| Quote → | <mark>Angle</mark> → | Proof → | Offer |
|---|---|---|---|
| "I take calls during dinner" | Get your evenings back | A real call, answered | One number, free for a week |

> **No proof?** Then it is a claim. Get the proof before you make the campaign.

### 4.1 Choose what to work on

You will soon have 40 angles. Score each one from 1 to 5 on three questions, then multiply. How often do we hear it? Can we prove it? Is it new for us? An angle you can't prove stays low, even if everyone mentions it.

> **Example.** Calls during dinner: 5 × 4 × 5 = 100. Cheaper than a receptionist: 4 × 5 × 1 = 20.

### 4.2 Positioning in four lines

| Finish the sentence | For the plumber company |
|---|---|
| **It is for** | Owners with a few vans who still answer the phone |
| **Today they** | Miss the call, or leave the table |
| **With us** | A trained agent picks up, books the job and texts them |
| **They believe it because** | They can listen to any call |

> **Test it.** Show the four lines to five customers. If they correct a word, use their word.

**Exercise:** Load your last 20 calls, or 200 competitor reviews. Find one sentence you would never have written yourself, and build the four lines around it.

---

## 5. One idea, every channel {#one-idea-every-channel}

Most companies have a different idea in every channel. The ad says one thing, the site says another, and the sales deck is from last year. <mark>A marketing engineer takes one idea and builds it for each place a customer might see it.</mark>

> **Same idea, new job.** Don't paste one message everywhere. Search answers a question. Social starts a conversation. Email arrives at the right moment.

**Table 5.1** *PL014, calls during dinner, in ten places*

| Channel | What gets made | What it has to do there |
|---|---|---|
| **Founder post** | "I counted my calls at dinner for a week. It was 11." | Start an argument in the comments |
| **Short video** | A plate going cold while the phone rings | Make a plumber's partner send it to them |
| **Search page** | "How do plumbers answer calls after hours?" | Give the answer in the first two lines |
| **Free tool** | A missed call calculator | Give them a number they repeat to someone |
| **Ad** | The phone log on screen, with no actor | Stop the right person and bore the rest |
| **Landing page** | The same sentence, a real call, one button | Finish what the ad started |
| **Outbound email** | To companies hiring a dispatcher this week | Get a reply |
| **Partner kit** | One page for bookkeepers who work with plumbers | Make them look helpful to their client |
| **Onboarding** | "Forward your calls at 6pm tonight" | Get the first call answered on day one |
| **Sales call** | The recording, played in the first minute | Let them hear it before the pitch |

**Figure 5.1** *Two weeks for one idea. The parts that cost money, in yellow, wait for the parts that are free.*

| Activity | Days (read from the chart) |
|---|---|
| Founder post, 10 hooks | 1–3 |
| Landing page and calculator | 2–4 |
| Short videos | 4–7 |
| <mark>Ads, from the best hooks</mark> | 7–14 |
| Outbound to companies hiring | 6–14 |
| Email to old leads | 8–9 |
| Partner kit | 9–14 |
| Decide: keep, change, stop | 14 |

> **Free first.** Ten posts will tell you which hook people care about. Then you pay to show that one to more people.

> **One brief.** Every agent works from the same page: the quote, the person, the proof, the offer, and the ID.

**Exercise:** Take your best customer quote and fill in all ten rows for your company. The rows you find hard are the channels to learn next.

---

## 6. Content and social {#content-and-social}

AI made it easy to publish, so there is a lot more to scroll past. <mark>What still works is something only you could have said</mark>: a number from your business, a mistake you made, an opinion that costs you something. Use agents for everything around that.

> **Raw material.** An hour of the founder talking is worth more than a hundred prompts.

**Figure 6.1** *A week of content from one recording. An agent does the cutting and drafting, and a person approves it.*

<mark>**One hour** recorded</mark> becomes:

- **20 clips,** each with a different first line
- **10 posts** in the founder's own words
- **2 carousels** built from customer quotes
- **1 newsletter** with the full story
- **3 search pages** for questions that came up

> **Order matters.** Have the agent list the ideas first and pick the good ones yourself. Then ask for drafts. If you ask for posts right away, you get ten versions of the same one.

### 6.1 Use free posts as a lab

Write ten first lines for the same idea and post them over a week or two. Save the results by hook, not by post. When one does three times better than your normal post, turn it into a video, an email subject line and an ad.

> **Hook.** The first line or the first two seconds. Test this before you test anything else.

### 6.2 Listen every day

Have an agent check Reddit, X, YouTube comments and competitor reviews each morning for people describing your problem. It drafts a helpful reply and gives you the link. You post it yourself, or you don't. Automatic replies get accounts banned, and people can tell.

> **Bonus.** The same feed fills your research database in chapter 4.

**Table 6.1** *What to hand over, and what to keep*

| Give it to agents | Keep it yourself |
|---|---|
| Finding the best 30 seconds in an hour | Choosing which opinion to stand behind |
| Captions, sizes, titles and scheduling | The first line |
| Turning a call into five post ideas | Replying to people |
| Checking what worked last month | Deciding to stop a format you like |

> **AI people and scenes** should be labeled where the platform asks. Never invent a customer.

**Exercise:** Record 30 minutes answering the ten questions customers ask most. Ask an agent for 20 ideas, choose five, and publish one a day.

---

## 7. Search and AI answers {#search-and-ai-answers}

People still search on Google. They also ask ChatGPT which product to buy, and they get a short list back. <mark>Your job is to be the best answer to a real question, and to be mentioned in the places AI already reads.</mark>

> **AI visibility.** How often an AI assistant names you when a buyer asks a question you should be the answer to.

**Table 7.1** *Match the page to the question*

| They ask | Build |
|---|---|
| **How do I stop missing calls?** | A short answer, then steps, then a video |
| **What does a missed call cost?** | A calculator |
| **Best answering service for plumbers?** | An honest comparison, with who each one is for |
| **You or your competitor?** | A table, including where they are better |
| **Does it work with my software?** | One page for each integration |
| **What does it cost?** | The price, on the page |

> **Start on page two.** In Search Console, find searches where you rank 11 to 20 with at least 100 views in 90 days. Those pages are close. Fix them before you write new ones.

**Figure 7.1** *Two sites make up about 41% of citations among the 50 sources Google's AI Overviews cite most. (Ahrefs, September 2026)*

| Site | Share of citations |
|---|---:|
| YouTube | 22.9% |
| Reddit | 18.5% |

> **So make the video.** A plain screen recording that answers one question can get cited when your blog post doesn't.

### 7.1 Track what the AI says

Write down 50 questions a buyer would ask. Every Monday, have an agent ask ChatGPT, Claude, Gemini and Perplexity all 50 and save the answers. Record three things: whether you were named, who was named instead, and which sites were cited. The list of cited sites is your to-do list for partnerships and press.

> **Ask it twice.** Answers change from one run to the next. Look at the trend over a month and ignore a single bad day.

### 7.2 Keep pages fresh

In one study, 75% of the pages AI tools cited had been updated in the past year. Have an agent check your top 20 pages every month for old prices, dead links and claims that are no longer true, and send you the changes to approve.

> **Source.** Seer Interactive, in the Q4 2026 State of AI Search Citations. Changing only the date doesn't help a reader.

**Exercise:** Ask three AI tools for the best product in your category. Write down every site they cite. Pick the two where you could be mentioned this month.

---

## 8. Treat the website like a product {#treat-the-website-like-a-product}

For twenty years, a new page meant a ticket, a designer and three weeks. Now you can go from an idea to a live page in an afternoon. <mark>So stop sending everyone to the homepage.</mark> Each strong idea gets its own page, and each common question gets its own small tool.

> **Setup.** Keep the site in code, on GitHub. The agent proposes a change, you look at a preview link, and you approve it.

**Table 8.1** *The parts of a page that finishes what the ad started*

| Part | Where it comes from |
|---|---|
| **Headline** | The customer's sentence, word for word |
| **First thing they see** | The proof: a recording, a screen, a before and after |
| **Three questions** | The top objections from sales calls |
| **One button** | The same promise as the ad, post or email |
| **Hidden field** | The idea's ID, passed into the CRM |

> **Speed counts.** Check every new page on a phone with a slow connection before you send people to it.

**What are missed calls costing you?**

| Missed calls a week | Would have booked | Average job | Result |
|---:|---:|---:|---|
| 12 | 40% | $350 | <mark>About **$87,000** a year</mark> |

**Figure 8.1** *A free tool for the plumber company. 12 calls × 40% × $350 × 52 weeks is $87,360.*

> **Why tools work.** People don't forward a blog post to their business partner. They do forward a number about their own company.

> **Show the math.** If they can't see how you got there, they won't believe it.

### 8.1 How to choose a tool to build

Look for something your buyers already work out in a spreadsheet or ask you on calls. Good ones are calculators, graders, checkers and templates. It should give an answer in under a minute, before it asks for an email. Offer to send the full version, and you will still get the lead.

> **First version.** One page, three inputs, one result. You can build it in a day.

### 8.2 Test big things

Most companies don't have enough visitors to learn anything from a button color. Test a different promise, a different proof or a different price. Write down what you expect before you start, and how many signups you need before you will believe the result.

> **Low traffic?** Show the page to five customers and ask what they think it sells. That is also a test.

**Exercise:** Build one calculator this week. Use a number your customers complain about, and send it to ten of them before you put it on the site.

---

## 9. Ads and the creative engine {#ads-and-the-creative-engine}

Ad platforms now decide who sees an ad mostly by looking at the ad. That makes the creative your targeting. <mark>You need many ideas that are different from each other, because most of them will lose.</mark> Meta groups ads that look alike, so 50 versions of one headline give you about one real chance.

> **Creative.** The ad itself: the image, the video and the words.

> **New idea** means a new person, a new reason to buy, or a new format. A new button color doesn't count.

**Figure 9.1** *Your chance of finding one winner.*

| Ideas tested | Chance of one winner |
|---:|---:|
| 5 | 23% |
| 10 | 40% |
| <mark>20</mark> | <mark>64%</mark> |
| 40 | 87% |

Motion studied 578,750 Meta ads, and about 5% became winners. If you test five ideas, you will probably find nothing. If you test twenty, you have a good chance. So the skill is making twenty real ideas without lowering the bar.

> **The math** assumes each idea has a separate 5% chance. Motion's "winner" spent 10 times the account's median, and at least $500.

**Table 9.1** *Pick a model for each shot (December 2026)*

| The shot | Try first | Why |
|---|---|---|
| **Your product, new scene** | Nano Banana 3 | Keeps the product the same |
| **A realistic still** | GPT Image 2.5 | Near the top of blind tests |
| **One long take** | Kling 4.0 | Up to 30 seconds |
| **A person talking** | Veo 3.1 | Sound and picture together |
| **A presenter with a script** | HeyGen, Arcads | Test scripts before you film |
| **Your real product** | A screen recording | Never let a model invent it |

> **The cheap step** is stills. Make ten, choose two, and only animate those.

> **The line.** An AI presenter can explain your product. An AI "customer" with a made-up story is a fake testimonial, and the FTC bans those.

### 9.1 Write the rules before you spend

| If an ad has | Then |
|---|---|
| **Spent less than 3 times your target cost** | Wait. It hasn't had a fair chance. |
| **Spent 3 times the target, with no signups** | A script pauses it |
| **A cost above twice the target** | A script pauses it |
| **Ten signups, below the target** | It asks you for more budget |

> **Launch paused.** Agents upload ads switched off. A person turns them on and sets the budget.

> **Then check chapter 12.** A cheap signup that never pays isn't a win.

**Exercise:** Take your last 30 ads and have an agent group them by idea. Count the groups. If you have fewer than eight, write five new ideas before you make another version.

---

## 10. Outbound and partners {#outbound-and-partners}

Outbound has a bad name because most of it is a list and a template. <mark>It works when something just happened at a company, and you can help with it.</mark> An agent can watch thousands of companies for that moment. You can't.

> **Signal.** A public event that suggests a company needs you soon.

**Table 10.1** *Signals, and what they tell you*

| What happened | What it probably means |
|---|---|
| **Posted a job for a dispatcher** | They can't keep up with calls |
| **Opened a second location** | Twice the phones, same office |
| **New reviews about "no one picks up"** | Customers are already leaving |
| **Hired a new office manager** | Someone is about to review the tools |
| **A past customer changed jobs** | You have a friend at a new company |

> **The one sentence test.** What happened, the problem it points to, and what you would do about it. If the agent can't fill in all three, it waits.

**Figure 10.1** *The outbound line. If an email can't be verified, nobody gets written to.*

1. Spot the signal
2. Remove customers and opt-outs
3. Find and verify the email
4. Write one short email
5. <mark>You approve it</mark>

> **Don't forget** deals you lost. Save the reason and a date. "Contract ends in March" is a task for February.

### 10.1 Find the people who get asked

Before plumbers buy software, they ask a bookkeeper, a supplier, or someone they watch on YouTube. Those people can send you customers for years. Have an agent list who your customers already listen to. Look at the podcasts, newsletters, Facebook groups and creators that come up in your sales calls.

> **Ask customers.** "Who did you ask before you bought this?" is the best partner research there is.

**Table 10.2** *Three kinds of partner*

| Partner | What they want | What you build for them |
|---|---|---|
| **Advisers** | To look smart to their client | A one page guide with their name on it |
| **Creators** | A good story and fair pay | A brief, real access, and their own tracked link |
| **Other software** | Fewer customers leaving | An integration, and a page about it |

> **Creators.** Small ones your buyers trust usually beat big ones they don't. When a post does well, ask to run it as an ad from their account.

**Exercise:** Ask your last ten customers who they talked to before they bought. If one name or job comes up twice, build something for that person this month.

---

## 11. Email, onboarding and staying {#email-onboarding-and-staying}

Most marketing teams stop working when someone signs up. That is a mistake, because a customer who leaves in 60 days cost you money. <mark>Fixing the first week is often the cheapest growth you have.</mark>

> **Activation.** The first moment a new customer gets what they came for. For the plumber company, it is the first call answered.

**Figure 11.1** *The path a customer walks, where they get stuck, and what the agent sends when they do.*

| Step | Where they get stuck | What the agent sends |
|---|---|---|
| 1. Signs up | | |
| 2. Forwards the phone | Phone settings | A 2 minute video |
| 3. <mark>First call answered</mark> | | |
| 4. Checks it every week | Forgets about it | A Friday summary |
| 5. Tells a friend | | |

> **Find the gap.** Have an agent read every ticket from people in their first 14 days. The same two or three problems will come up.

**Table 11.1** *Send emails when something happens*

| When they | Send | Stop when |
|---|---|---|
| **Sign up but don't set it up in a day** | One step, with a video | They set it up |
| **Get their first result** | What happened, and what to do next | They have seen it |
| **Stop using it for ten days** | A real question from a person | They reply or come back |
| **Have a great week** | Ask for a review or a referral | You have asked once |
| **Cancel** | Ask what they were hoping for | They answer |

> **One study.** A subscription service sent one email to people who hadn't made a second request. Trial to paid went from 6% to about 22%. (Customer.io case study, reported by the vendor)

### 11.1 Show them it is working

People cancel things they forget about. Every Friday, the plumber gets a text: "We answered 14 calls this week. Nine booked. You ate dinner." An agent writes it from the real numbers. It keeps customers, and they show it to other plumbers.

> **Referrals** come from good weeks. Ask right after one.

### 11.2 Send what you learn upstream

If customers from one idea keep leaving, the promise was wrong. Put the cancel reasons next to the ID from chapter 3, and the research agent will stop suggesting that angle.

> **This is the loop.** What happens after the sale changes what you say before it.

**Exercise:** Read the last 20 tickets from customers in their first two weeks. Write down where each one got stuck, and fix the most common one before you make another ad.