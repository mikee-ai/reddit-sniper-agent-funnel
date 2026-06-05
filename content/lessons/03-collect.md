---
num: 3
slug: 03-collect
title: Collecting Reddit threads — the manual way and the agent way
summary: How to read Reddit threads for gold, what "gold" actually looks like, and how the agent automates this step without looking like a bot.
minutes: 7
---

## The manual version (do this once)

Before you ever run the agent, sit down with one of your keywords and do this by hand for 20 minutes. The mental model you build is the difference between a workflow you understand and a magic box you don't trust.

1. Go to `reddit.com/search`. Paste your keyword exactly as you'd want a friend to ask the question.
2. Switch the sort to "Relevance" and the time range to "Past year" (sometimes "All time" for evergreen topics).
3. Open the first 8–12 threads in new tabs.
4. For each one, ask three questions while reading:
   - **What is the original poster actually trying to figure out?** Strip the ramble — what's the underlying decision?
   - **What words and phrases do they use repeatedly?** Note them down. Verbatim.
   - **In the top comments, what objection, fear, or relief shows up most?**

5. Anonymize anything that looks like a business name as Brand A / Brand B / Brand C.
6. Look for *price quotes*, *time quotes* ("it took 3 months"), and *outcome quotes* ("it didn't work because…"). These are gold.
7. Note any thread that ends with the OP saying "thank you, I'm going to try ___" — that's a buying-intent signal you can model.

After 20 minutes you'll have a notes page with 30–60 fragments of audience voice. That notes page is exactly what the agent produces as `02_research.json` — except the agent does it in 30 seconds.

## What "gold" looks like

These are the kinds of lines you're hunting:

> "I called five places and none of them would give me a price over the phone. Hard pass."

> "We did 8 weeks of group classes and our dog is worse, not better."

> "He didn't even examine my back, he just sold me a 36-visit package."

> "I almost gave up until I found someone who actually does in-home sessions."

> "Is it normal for them to charge $X just for an evaluation?"

Each one of these is doing several jobs at once. It's:
- a specific, name-able pain point you can put in the H2 of a service page,
- a question another buyer is already typing into search,
- a frame your competitors are failing on,
- the literal copy of a Facebook ad hook.

The whole rest of the workflow is wringing this kind of line for everything it's worth.

## What the agent does automatically

Open the agent's source if you want to follow along: [`reddit_browser.py`](https://redditsniper.mikee.ai/dl/reddit-sniper-ai.zip).

```python
async with RedditSniper(limit=12) as s:
    threads = await s.collect("best dog trainer for anxious dogs in Austin Texas")
```

What happens under the hood:

1. **Launches a persistent Chromium profile.** Not headless by default. State is stored in `.playwright_state/`, so if you sign into Reddit once, you stay signed in for future runs.
2. **Goes to Reddit search** sorted by relevance + past year.
3. **Scrolls in irregular bursts** — see [`humanize.py`](https://redditsniper.mikee.ai/dl/reddit-sniper-ai.zip). Random scroll distance, occasional small back-scrolls (humans skim, then look back), random pauses every few scrolls (humans read).
4. **Collects the first N thread URLs** (default 12).
5. **For each thread**, opens it in a new tab, moves the mouse in a curve to a plausible reading position, scrolls down through the comments, clicks "View more replies" buttons two or three times to expand collapsed chains.
6. **Grabs** the post title, body, score, subreddit, and the top ~40 comments. Truncates pathological comments at 1,200 chars.
7. **Writes the raw bundle** to `01_reddit_threads.json` and closes.

The behavior model isn't perfect bot-evasion. It's just enough irregularity to look like a researcher rather than a script. Run it like one — a dozen threads per keyword, then stop. Don't loop it across 50 keywords back-to-back.

## When you need to log in

For some subreddits and some thread depths, Reddit will show you a "log in to view more" gate. The agent doesn't try to bypass this. The intended workflow:

1. First time you run the agent, set `SNIPER_HEADLESS=false` in `.env`. The Chromium window will pop up.
2. Manually sign into Reddit *once*. Close the window when done — the session is saved to `.playwright_state/`.
3. From then on, run with `SNIPER_HEADLESS=true` if you want it silent. The same session persists.

Same trick for handling cookie banners or age gates: do it once by hand, then forget it.

## How many threads do you actually need?

Rule of thumb:

| What you're building              | Threads to pull |
| --------------------------------- | --------------- |
| Pain-point report                 | 8–10            |
| Full SEO content suite            | 10–15           |
| Facebook ad copy                  | 12–18           |
| Lead-magnet PDF                   | 15–20           |

More is not strictly better. Past ~20 threads you start picking up noise — older threads, off-topic discussions, repetitive points. The agent defaults to 12 because it's the sweet spot for the SEO + ads use case.

If you want a deeper pull for a lead magnet, run `sniper collect -k "..." --limit 18 -o lm-threads.json`, then feed that file back into the main run with `--threads-json lm-threads.json`. You separate the slow scrape from the fast LLM phase.

## What to verify before you run the prompt chain

Open `01_reddit_threads.json` after a collection and skim it:

- Are most of the threads about your topic, or did the agent grab tangents?
- Are the top comments substantive (real people typing paragraphs), or one-line jokes?
- Did anything pull through that looks like advertising or self-promotion? (If half the threads are spammy, your keyword is wrong — back to lesson 2.)

If the bundle looks clean, run the rest of the pipeline. If it looks weak, kill it and reframe the keyword. Garbage in / garbage out, but garbage in is free to throw away — wasted Claude tokens are not.
