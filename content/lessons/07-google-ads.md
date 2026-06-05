---
num: 7
slug: 07-google-ads
title: Google Ads from real complaints
summary: How to turn the research into responsive search ads where every line speaks to a real audience pain — within Google's 30/90 character limits. Plus extensions, callouts, sitelinks, and the cardinal sin that wrecks otherwise-good ads.
minutes: 6
---

## The constraint that makes most Google ads bad

Google's RSA format gives you 30-character headlines and 90-character descriptions. That's it.

In 30 characters you have to be:
- relevant to the query (Quality Score),
- distinctive from the other ads (CTR),
- *and* meaningful to a real human (conversion).

Most agencies optimize for the first two and ignore the third. You'll see ads like:

```
Austin Dog Trainer - Top Rated
Best Dog Trainer Austin Texas
Call Today - Free Consultation
```

These rank fine and get clicks from the same people who'd click any ad. They don't convert better than the cheapest option because there's no reason for the *right* buyer to pick them over anyone else.

A research-driven RSA looks more like:

```
For Anxious & Reactive Dogs
In-Home, Not Group Classes
No Shock Collars - Ever
```

Three headlines, three differentiators, every one of them drawn from a Reddit complaint about competitors. Wildly different CTR among the actual buyers you want.

## The structure

Every variation should follow the same internal pattern, even though the words differ:

- **Headline 1** — the *qualifier* that filters the right buyer ("For Anxious Dogs", "Insurance Claims Only", "First-Time Buyers")
- **Headline 2** — the *differentiator* that resolves the most common complaint ("In-Home Sessions", "Honest Quotes Over Phone", "No Long-Term Contract")
- **Headline 3** — the *proof or specificity* ("12+ Yrs Specialized Training", "$X Flat Rate", "Owner-Trainer, No Franchise")
- **Description 1** — name the pain in audience voice, in 90 chars or less
- **Description 2** — the action they should take, low-friction

3–5 variations of this structure, each addressing a *different* pain from the research, gets you a strong RSA asset group inside Google Ads.

## Counting characters

30 characters is shorter than people think.

```
"For Anxious & Reactive Dogs"  → 27 ✓
"Specialized Behavior Modification"  → 33 ✗
"In-Home Dog Training In Austin"  → 30 ✓ (right on the edge)
```

The agent counts for you and rewrites overruns. If you're using the prompts manually, count by hand or use any character counter — Google will silently truncate over-limits, which kills the message.

## Description rules

Two descriptions per variation, 90 chars each.

- **Description 1** is the pain point. "Most trainers handle obedience. We only do dogs with anxiety, fear, or reactivity." — 79 chars.
- **Description 2** is the next step, low-friction. "Send a 30-second video. We'll tell you if we can help — free." — 60 chars.

The classic mistake is making both descriptions vague benefit claims ("Top quality service. Fast results. Call today.") Two descriptions doing the same job is wasted ad real estate.

## Sitelinks, callouts, structured snippets

These are extensions Google appends below your ad when there's room. They massively expand the surface area of the ad without using your headline/description budget.

**Sitelinks** — 4 links to specific pages on your site. Each one is a chance to filter by buyer segment.

```
For Anxious Dogs   →  /anxious-dog-training
For Reactive Dogs  →  /reactive-dog-training
In-Home Sessions   →  /in-home
Pricing & Process  →  /how-it-works
```

The audience self-selects which link to click — and you learn which sub-niche is hottest in your city.

**Callouts** — 25-char snippets. "No Shock Collars," "12+ Years Experience," "In-Home Only," "Owner Operated."

**Structured snippets** — a category header ("Service catalog", "Types") plus 4 values. "Reactive Training. Anxiety Training. Puppy Foundations. Adult Rescues."

The agent generates all of these. Per ad group.

## What gets wasted in real ad accounts

After auditing dozens of local Google Ads accounts, the same three problems appear in 80% of them:

1. **One asset group for all keywords.** A single RSA tries to cover "dog training Austin" and "anxious dog trainer Austin" and "puppy classes Austin." Quality Score is mediocre across all three. Solution: split. One asset group per keyword theme, with research-driven copy for each. The agent makes this cheap.

2. **No negative keywords.** Money burned on "free dog training tips", "DIY dog training videos", "dog training school cost" if you sell premium private sessions. The Reddit research literally tells you the cost-conscious phrases your audience uses — those are your negative keywords. Build a negatives list as you read the research.

3. **No conversion tracking.** Running ads without conversion tracking is gambling. Hook up phone-call tracking, form-fill tracking, and Google Ads conversion goals before you spend a second dollar.

The first one is what this lesson fixes. The other two are operational — they're your job, not the agent's.

## The CTA cardinal sin

Don't put "Call Today!" as your description. Don't put "Limited Time Offer!" Don't put "Best in Austin!"

Google penalizes ads with overpromotional language at the Quality Score level, and audiences ignore them at the CTR level. Two losses for one bad line.

Replace with: a specific action with a specific time bound. "Reply by text — same-day response." "Send a video — we'll review it tonight." "First consult is on the phone, not in person." These get clicks *and* keep your CPC down.

## When to test more variations vs more keywords

Once a variation is converting, don't burn budget testing five more variations of the same theme. Add more *asset groups* — same RSA structure, different audience segment.

The agent generates 3–5 variations per keyword. That's enough to A/B inside Google Ads' built-in rotation. The leverage from a sixth variation on the same theme is small; the leverage from a fresh research pull on a sibling keyword is large.

## The downloadable prompt

[`prompts/module5_google_ads.txt`](https://redditsniper.mikee.ai/dl/reddit-sniper-ai.zip) in the agent zip, or page 4 of the Prompt Pack PDF for copy-paste use in Claude / ChatGPT directly.
