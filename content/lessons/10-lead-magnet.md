---
num: 10
slug: 10-lead-magnet
title: The lead magnet PDF
summary: A long-form free downloadable that captures email addresses by being genuinely useful. The structure, the title formulas, the rendering pipeline, and why most lead magnets are useless and yours won't be.
minutes: 6
---

## What a lead magnet is supposed to do

Capture an email address from someone who isn't ready to buy yet, by giving them something genuinely useful in exchange.

That last clause is where 95% of lead magnets fail. Most are:
- A "Top 10 Tips" PDF that any reader could've written themselves.
- A "Buyer's Guide" that's a thinly-disguised sales pitch.
- A "Free Checklist" that's three trivial bullet points and a CTA on every page.

Those exchange rates are terrible because the value is fake. The recipient knows it within ten seconds, never opens it again, and ignores every follow-up email.

A *real* lead magnet trades a real piece of information for an email. The recipient walks away smarter than when they arrived. That's the whole bar.

## The structure

The agent's lead-magnet prompt produces roughly this layout:

```
# Cover title (specific, audience-voice)

## What this guide is for
One paragraph. Who it's for, what they'll get, the surprising thing they'll learn.

## The N things people get wrong
4–6 deeply specific pain points from the research, each with:
### Heading in audience voice
- what users actually said or did
- what to avoid because of it
- what to ask instead

## What good looks like
5–8 traits a buyer should look for in any provider in the category.
Position the business as aligned without bragging.

## Quick FAQ
3–4 short Q&As pulled directly from the research.

## Before you book — the checklist
5–8 things to verify before paying anyone.

## Ready when you are
A short, low-friction CTA paragraph with the business name and a single
specific next step.
```

Roughly 1,000–1,400 words total. Reads in 5–7 minutes. Long enough to feel substantial, short enough that someone actually finishes it.

## Title formulas that work

The cover title is the single highest-leverage line in the whole document. It determines whether someone opts in and whether someone opens.

Patterns that consistently work:

- **"What Nobody Tells You Before Booking a [Service] in [City]"** — frames the document as insider knowledge.
- **"N Mistakes Buyers Make With [Service] in [City] (And How To Skip Them)"** — number-driven, specific, avoidance-framed.
- **"The Honest Buyer's Guide to [Service] in [City]"** — positions as objective even though it's published by a business.
- **"Before You Pay Anyone for [Service]: A [City] Buyer's Checklist"** — utility-framed, action-oriented.

The bad pattern, very common, that you should never use: "[Business Name]'s Complete Guide to [Topic]." Nobody opts in for a brochure with your name on it.

## Why these convert in the local-service category specifically

A buyer in a local service category is usually:
- About to spend $500–$5,000.
- Has heard horror stories from friends.
- Doesn't fully understand the category.
- Specifically afraid of being upsold or scammed.

A document that *helps them not get scammed* — even by you — solves the exact emotional problem they have in the moment. They opt in. They read. They trust you. They book.

This is also why this category of lead magnet outperforms the "10 tips for X" genre by an order of magnitude. The buyer doesn't want tips; they want decision support.

## The PDF rendering pipeline

The agent renders the lead magnet to PDF using a simple reportlab-based Markdown-to-PDF pass. See [`outputs.py`](https://redditsniper.mikee.ai/dl/reddit-sniper-ai.zip) in the zip.

The PDF the agent generates is functional, not designed. Letter size, 0.75" margins, headings + bullets + body, navy accent color, no images. Fine for a landing-page download.

If you want a designed PDF (your brand colors, photos, a real cover), take the markdown output, paste it into Google Docs or Canva, and design the cover and section breaks manually. That second pass is maybe an hour of work and noticeably bumps perceived value.

## The opt-in page

A PDF in a folder doesn't capture emails. You need a landing page with a form.

Minimum viable opt-in page:
- A clear hero with the PDF title and a description of what's inside.
- A single form field (email — that's all).
- A button labeled with the *thing they get*, not the action. "Send me the guide" beats "Subscribe."
- A small line below: "I'll email you the PDF immediately. You can unsubscribe at any time."
- An image of the cover. A "stack of pages" mockup is fine.

Run Facebook ads from lesson 8 to this page for warm-funnel traffic. Run organic Reddit / TikTok / YT Shorts traffic to this page. Link to it from the AI-Overview-friendly content in lesson 6. It's the same lead-magnet PDF; many entry points.

## Follow-up sequence

The PDF arrives via email immediately. Then:

- **Day 1:** PDF + a single follow-up sentence ("Read it tonight, would love to hear if anything surprised you.")
- **Day 3:** A short email with a piece of the research that *didn't* make it into the PDF — a surprising stat, a one-paragraph case study, a recurring quote from the threads. Demonstrates more depth than the lead magnet alone.
- **Day 5:** A soft CTA. "If you're getting close to deciding, here's the one thing I'd recommend." Links to the money page.
- **Day 7 onward:** Weekly nurture content, one email per week, each one drawn from the research but not pitchy.

This sequence converts 5–15% of lead-magnet opt-ins into booked leads over 30 days, in most local-service categories. Substantially higher if the original lead magnet was good. The research from the rest of this workflow gives you 10+ weeks of email content for free.

## The relationship to all the other assets

Notice how this is the same research powering:
- the money page (lesson 5),
- the AI-aligned content (lesson 6),
- the Google Ads copy (lesson 7),
- the Facebook ad hooks (lesson 8),
- the Shorts scripts (lesson 9),
- this lead magnet (lesson 10),
- and the follow-up email sequence (above).

Seven asset types, one research pull. That's the compound. One day of work in the right keyword yields a quarter of content production.

The prompt is in [`prompts/module8_lead_magnet.txt`](https://redditsniper.mikee.ai/dl/reddit-sniper-ai.zip). The rendered PDF lands at `08_lead_magnet.pdf` in your output folder.
