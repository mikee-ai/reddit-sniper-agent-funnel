---
num: 2
slug: 02-keywords
title: The hyper-local keyword formula
summary: Generic keywords pull generic threads. Specific keywords pull gold. This lesson is the exact formula for picking inputs that make every downstream prompt 10x better — and the anti-patterns that waste runs.
minutes: 5
---

## The formula

```
<modifier> + <service> + <qualifier> + <geo>
```

- **Modifier (optional but powerful):** best, cheapest, honest, affordable, holistic, ethical, no-contract, women-owned…
- **Service:** the thing you actually sell. Be specific. Not "dentist" — "Invisalign provider." Not "lawyer" — "uncontested divorce attorney."
- **Qualifier (the secret ingredient):** the *condition* or *use case* your audience is filtering for. "for anxious dogs," "for first-time buyers," "without breaking my lease."
- **Geo:** city + state. Always both. State alone is too broad, city alone is ambiguous (Austin TX vs Austin MN).

## Examples

| Weak                       | Strong                                                          |
| -------------------------- | --------------------------------------------------------------- |
| dog trainer                | best dog trainer for anxious dogs in Austin Texas               |
| chiropractor               | honest chiropractor for sciatica in Charlotte NC                |
| solar installer            | solar installer with no-financing-required option in Phoenix AZ |
| Spanish tutor              | Spanish tutor for adults restarting after college in Denver CO  |
| Invisalign                 | affordable Invisalign for adults in Brooklyn NY                 |

The strong column does three things at once:
1. It filters search results to people with a *specific problem*, not browsers.
2. It tells the agent which subreddits and threads are relevant (r/Austin, r/dogtraining, regional threads).
3. It produces research that maps cleanly onto a real money page on a real website. Generic research can't be published anywhere specific.

## How to brainstorm 5–10 of these in 10 minutes

Sit down with your business (or your client's business) and answer these:

1. **What is the actual condition or use case your best customers had when they walked in?** Not "they needed a trainer" — "their adult rescue dog started lunging at other dogs six months after adoption." Three to five of those.
2. **What's the modifier you would use yourself if you were a buyer?** People aren't searching for "dentist" — they're searching for the cheapest dentist, or the dentist that accepts their HSA, or the dentist that won't shame them for skipping a decade. Pick the one your differentiation supports.
3. **Geo:** city + state. If you serve multiple cities, do this exercise once per city — they pull *different* threads.

Five minutes, and you'll have a list of 8–10 keywords. Pick the three with the strongest qualifier — those are your first three agent runs.

## Anti-patterns

**Pure search volume.** A keyword with 12,000 monthly searches and no qualifier ("dentist Austin") will pull threads where half the discussion is irrelevant. A keyword with 90 searches and a sharp qualifier ("dentist that doesn't push veneers Austin TX") will pull threads where every line is gold.

**Brand name keywords.** "Invisalign Austin" — Invisalign's own marketing dominates the results. Reframe as the underlying buyer problem ("crooked teeth as an adult Austin").

**Service-only with no condition.** "Roofer in Dallas" gives you contractor-vs-contractor flame wars. "Roofer who handles insurance claims after hail damage in Dallas TX" gives you actual buyer pain.

**National keywords.** "Online therapy" is a different game — much more competitive, less buyer-specific, and the threads are huge. This whole workflow is most powerful in *local* + *niche*. Stay there until you've shipped.

## A test before you spend a run

Take your candidate keyword and type it into Reddit's search bar (not Google's). If the first 8–10 threads are:
- buyers asking other buyers for help, OR
- people complaining about a bad experience, OR
- recommendations and counter-recommendations between strangers,

you have a good keyword. Run the agent.

If the first 8–10 threads are mostly:
- self-promotion from local businesses,
- bots, or
- "any recommendations?" threads with two replies,

reframe. Add a qualifier. Try a sub-niche.

## What the agent does with your keyword

The agent searches Reddit for your exact keyword string, sorted by relevance over the last year, and grabs the first N threads (default 12). It opens each one, scrolls, expands collapsed comment chains, and grabs the body + top comments. Then it normalizes everything into a research JSON before any prompt runs.

If the keyword is weak, the research JSON is thin and every downstream prompt produces generic output. If the keyword is sharp, the research JSON is dense and every downstream prompt produces something you can actually publish.

This is the highest-leverage step in the entire workflow. Spend more time here than feels reasonable.

<div class="callout">
<strong>Rule of thumb:</strong> if your keyword would be a useful prompt to ask a knowledgeable friend ("hey, who's the best ___ for ___ in ___?"), it'll work. If it sounds like a search ad ("local plumber"), it won't.
</div>
