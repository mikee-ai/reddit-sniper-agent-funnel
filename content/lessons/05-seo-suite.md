---
num: 5
slug: 05-seo-suite
title: Building the SEO content suite
summary: Five on-page blocks that turn a stale service page into one that converts and ranks — FAQ, CTA, anonymized comparison, before-you-book checklist, supporting cluster. Each block has a specific job, and they reinforce each other.
minutes: 8
---

## The page you're rebuilding

Most local service pages have the same structure: a hero, a paragraph about the business, a bulleted services list, a generic CTA. They're written for the business, not the buyer. They have no FAQ, no comparison, no checklist, no objection-handling — because those things take work, and most agencies bill for hero images instead.

The five blocks below replace that structure block for block.

## Block 1 — the FAQ

Four or five questions. Each one is a real concern a buyer in your audience has, expressed in their voice. Answers are under 60 words, confident, no hedging.

The mistake most service-page FAQs make is the questions are written from inside the business. "What services do you offer?" "What are your hours?" Those are useless — your hours are on the contact page.

Useful FAQ questions sound like:

- "How is this different from [the cheaper option my competitor offers]?"
- "Do you offer [specific thing my audience kept asking about in threads]?"
- "What if [common bad outcome my audience kept describing]?"
- "How much does it actually cost?" — answered honestly, even if "it depends."

The answer to each question should *resolve* the underlying fear, not just respond to the literal words. If the question is "do you offer refunds?" the underlying fear is "what if I waste my money?" — your answer should address that, not just say yes/no.

## Block 2 — the CTA

The CTA paragraph is where most pages collapse. They write "Contact us today!" — which is a request to do the work, not a value proposition.

A good CTA has three properties:

1. **It names the objection** that's keeping the reader from acting. "If you've been burned by trainers who couldn't handle a reactive dog…"
2. **It restates the differentiator** in audience language. "…we do single-dog in-home sessions, not group classes…"
3. **It offers a low-friction first step.** Not "book a 6-week package." Try "send a 30-second video of your dog. We'll tell you whether we can help before you pay anything."

Friction reduction in the CTA dramatically outperforms enthusiasm in the CTA. People don't click because you're excited — they click because the next step is small.

## Block 3 — the anonymized comparison table

A simple two-column-plus-N markdown table. Columns are the dimensions the *audience cared about* in the research (transparency on price, in-home vs in-clinic, refund policy, owner involvement, whatever). Rows are: your business, Brand A, Brand B, Brand C.

Two reasons this works disproportionately well:

1. **AI Overview loves comparison content.** Tables compress decision-relevant information into a structure models can lift cleanly. Search "best [service] in [city] comparison" — increasingly, an AI summary will be at the top with a small table.

2. **Buyers don't trust solo pitches.** A page that says "we're great" is a sales pitch. A page that says "here's how the four real options in your city stack up, here's where we win, here's where you might pick someone else" is a buying guide. People share buying guides. People link to buying guides.

Always anonymize. Always.

## Block 4 — the "before you book" checklist

A scannable list of 5–8 things any buyer should verify before paying anyone in this category. Trust-focused, written like a friend warning them.

This block does a few things at once:

- It demonstrates expertise (you know what to look for).
- It positions your business as the kind that *welcomes* that scrutiny.
- It's screenshot-friendly. People share it. Reddit comments link to it. ("This guide is solid, I wish I'd read it before I picked my last guy.")
- It frames the buying decision around criteria *you happen to meet*. If the checklist says "look for someone who'll do an in-home consult before quoting," and you do in-home consults, you've pre-qualified the lead.

Don't sandbag this — write a real checklist someone would actually use, even against you. The credibility is the whole point.

## Block 5 — the supporting content cluster

The money page can't carry everything alone. The cluster is five more pages, each of which:

- Targets one of the long-tail questions or angles from the research.
- Links back to the money page.
- Gets its own AI-Overview-friendly structure (see lesson 6).

For example, if the money page is for an Austin anxious-dog trainer, the cluster might be:

1. "How long does anxious-dog training actually take in Austin?"
2. "Is in-home dog training worth it for reactive dogs?"
3. "How to tell if a dog trainer is using real positive reinforcement (or just calling it that)"
4. "Adult rescue suddenly reactive — what to do in the first 30 days"
5. "Group obedience class vs private session for anxious dogs"

Each one targets a specific search someone in the audience makes *before they're ready to buy*. Each one builds topical authority for the money page. Each one is a separate page on your site, internally linking to the money page with the audience's preferred anchor text.

This is what an SEO would call a topical silo. The Reddit research tells you exactly which topics belong in it.

## How the agent generates the suite

One prompt, one output:

```bash
sniper run -k "..." -c "..." -s "..." -l "..." -u "..."
```

The agent writes `04a_seo_suite.md` containing all five blocks. Paste it into your CMS. It's ready to ship; you might want to humanize an awkward sentence here or there, but most of it is publishable as-is.

The full prompt is in [`prompts/module4a_seo_suite.txt`](https://redditsniper.mikee.ai/dl/reddit-sniper-ai.zip). The next lesson covers Block 6: rewriting all of this for AI Overview specifically.

## Publishing notes

- **Don't paste it all on one page.** Move the supporting cluster pages to their own URLs. The money page should have the FAQ, CTA, comparison, and checklist; the cluster lives elsewhere and links inward.
- **Add real internal links manually.** The agent writes the cluster page *titles*. You need to add the actual `<a href>`s on the live site once they exist.
- **Add a real person somewhere.** A bio, a face, an "I'm the one who'll actually answer the phone" line. AI generates copy; humans generate trust. The combination is unbeatable.
