---
num: 4
slug: 04-pain-points
title: Mining pain points from real user language
summary: Four buckets — pains, sentiment, language, competitors. The pain-point report is the smallest unit of value in this workflow and the input every downstream prompt secretly depends on.
minutes: 6
---

## The four-bucket frame

Every useful piece of audience research can be expressed in four buckets:

1. **Pain points** — the friction users hit and complain about.
2. **Sentiment** — the dominant emotional tone they bring to the topic.
3. **Language & intent** — the verbal shape of how they talk about it.
4. **Competitor signals** — what they say about specific businesses (anonymized).

This frame isn't novel. Researchers, copywriters, and category designers have used variants of it for decades. What's new is that you can now generate it from real-time, real-audience data in 30 seconds, for any local keyword, for free.

## Bucket 1 — pain points

The thing to extract is *the specific, name-able friction*. Not "people don't like high prices" — that's a noun phrase, not a pain point. The pain point is "I got quoted $2,400 with no explanation of what's included, and the next place quoted $700, so I have no idea what's reasonable."

Good pain points have three properties:

- They include a *concrete fact*. A number, a duration, a behavior, a refusal.
- They're written in *audience voice*. "Refuses to give a price over the phone." Not "lacks pricing transparency."
- They appear *more than once* across threads. One person ranting is a person. Three is a market.

Order them by frequency (high / medium / low) so downstream prompts know which ones to lead with.

## Bucket 2 — sentiment

The dominant emotion. Most local-service categories cluster into one of:

- **Skeptical** ("yeah, every guy says that, then they double the quote")
- **Burned** ("we did this once, lost a thousand bucks, never again")
- **Hopeful but cautious** ("looking for a recommendation, will pay more for someone who actually listens")
- **Confused** ("I don't even know what I'm supposed to be asking for")
- **Aggressively shopping** ("I have $X, who can do this for that, GO")

The sentiment dictates *tone*, not content. Same pain points, very different ad copy depending on whether you're writing to people who are burned (reassurance) versus confused (clarity) versus aggressively shopping (numbers).

## Bucket 3 — language & intent

What shape do the posts take?

- **Asking** — "anyone use X? worth it?"
- **Ranting** — "I cannot believe what just happened to me"
- **Story-telling** — "long story but here's what happened with my [thing]…"
- **Advising** — "do this. don't do this. trust me."
- **Comparing** — "considering A or B, anyone tried both?"

A subreddit where 80% of threads are *asking* tells you the buying decision is still upstream — people are gathering options. A subreddit where 80% are *ranting* tells you people have already tried things, gotten burned, and are now in defensive mode. Different funnels, different copy.

Also note vocabulary patterns. Are people saying "evaluation," "consult," or "estimate"? Is it "trainer" or "behaviorist"? "Cleaning" or "prophylaxis"? Those word-choices are your H2 vocabulary on the money page. Use exactly the words your audience uses.

## Bucket 4 — competitor signals

Always anonymize. Brand A, Brand B, Brand C. There are two reasons:

1. **Legal hygiene.** Publishing pages or ads that mention competitors by name is a fast way to get a polite letter from someone's lawyer.
2. **Reusability.** The same prompt template runs in every city — anonymized brand variables port; named ones don't.

For each anonymized brand, extract three things:
- The headline sentiment (one phrase).
- 2–3 verbatim quotes.
- The specific dimension of the complaint (price? bedside manner? results? communication?).

That third dimension is what you use to *position against them*. If Brand A is universally trashed for upselling, your page leads with "no upsells." If Brand B has good results but rude staff, your page leads with the same results plus a warm tone.

## The prompt itself

The agent runs this prompt with the research blob from the collection step:

```text
Using the research above, write a tight pain-point report for {SERVICE} in {LOCATION}. Pull straight from what people actually said in the threads — do not invent. Produce four sections, each with up to five bullets…
```

The full prompt is in [`prompts/module3_pain_points.txt`](https://redditsniper.mikee.ai/dl/reddit-sniper-ai.zip) of the agent zip. You can also run it by hand — copy the threads into ChatGPT or Claude, paste the prompt, fill in the variables. The Prompt Pack PDF has it ready to copy.

## What you do with the output

The pain-point report has two lives:

1. **Internal artifact.** Every downstream prompt — ads, SEO content, lead magnet — uses the research JSON as context. The pain-point report is the human-readable version of that.

2. **Deliverable in its own right.** If you're an agency, this is the document you hand to a client at the start of an engagement. It's the most credible thing you can produce in the first hour of a project. Past clients I've worked with have said this single artifact justified the whole retainer — because it told them things about their own customers they didn't know.

## Quality check

A good pain-point report:
- has 4–5 bullets in each section, not 2 (means the keyword pulled enough volume)
- uses quoted fragments inside the bullets ("called five places and none of them would give a price")
- never mentions a real brand name
- could be handed to a smart 8th-grader who has never seen the threads, and they'd understand the market

A bad pain-point report uses corporate language ("clients often desire greater transparency"), avoids specifics, and could be about any local service. If you get that, your keyword was too generic. Reframe and re-run.
