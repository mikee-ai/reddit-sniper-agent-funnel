---
num: 11
slug: 11-run-the-agent
title: Running the free agent end-to-end
summary: Install, configure, first run. Where the outputs land, how to read them, common errors, and how to tune behavior without editing code.
minutes: 7
---

## Prerequisites

- A Linux, macOS, or WSL machine. (Native Windows works too; the commands below assume bash.)
- Python 3.11 or newer.
- An Anthropic API key. Get one at console.anthropic.com — typical cost per full run is $0.50 to $2.00 of tokens.
- About 10 minutes for setup.

You do not need: an OpenAI account, a Reddit API key, a server, Docker, or any external accounts other than Anthropic.

## Install

```bash
# 1. Download and unzip
curl -O https://redditsniper.mikee.ai/dl/reddit-sniper-ai.zip
unzip reddit-sniper-ai.zip
cd reddit-sniper-ai

# 2. Run the setup script — creates venv, installs deps, installs Chromium
./setup.sh

# 3. Activate the venv (every new terminal)
source .venv/bin/activate

# 4. Add your Anthropic key to .env
#    (the setup script copies .env.example → .env automatically)
nano .env
```

`.env` looks like:

```bash
ANTHROPIC_API_KEY=sk-ant-...your-key-here...
ANTHROPIC_MODEL=claude-opus-4-7
SNIPER_HEADLESS=false
SNIPER_BROWSER_CHANNEL=chrome
SNIPER_REDDIT_THREAD_LIMIT=12
SNIPER_OUTPUT_DIR=./outputs
```

Smoke test:

```bash
sniper config
```

You should see your model, that the key is present, and the output directory. If `has_key` is `False`, the agent isn't reading `.env` — make sure you ran the command from the project root.

## First run

Start with `SNIPER_HEADLESS=false` so you can watch the browser. Pick a keyword you're personally curious about and a fake-but-coherent business profile:

```bash
sniper run \
  -k "best dog trainer for anxious dogs in Austin Texas" \
  -c "Austin Calm Canines" \
  -s "dog trainer" \
  -l "Austin, TX" \
  -u "https://example.com/austin-anxious-dog-training"
```

What you'll see:
1. A Chromium window opens.
2. It searches Reddit, scrolls a bit, then starts opening threads in new tabs.
3. The console prints progress as each thread is harvested.
4. Once collection is done, the browser closes and the LLM phase starts — you'll see lines like `[sniper] M3 pain points…`.
5. About 4–8 minutes after kickoff, the final line: `[sniper] done → outputs/<timestamp>__<keyword>/`.

## What you get

Inside `outputs/<timestamp>__<keyword>/`:

```
00_context.json              the business profile you passed
01_reddit_threads.json       raw scraped threads
02_research.json             normalized audience research (the load-bearing artifact)
03_pain_points.md            human-readable pain-point report (lesson 4)
04a_seo_suite.md             FAQ, CTA, comparison, checklist, cluster (lesson 5)
04b_ai_aligned_content.md    snippet, Q&A, SAPs, voice-match (lesson 6)
05_google_ads.md             3–5 RSAs + extensions (lesson 7)
06_facebook_ads.md           short + long FB ads (lesson 8)
07_youtube_shorts.md         2 Shorts scripts (lesson 9)
08_lead_magnet.md            full lead-magnet text (lesson 10)
08_lead_magnet.pdf           rendered PDF
```

Every markdown file is publishable as-is. The JSON files are for your records and for reusing in subsequent runs.

## Reusing a scrape (don't pay tokens twice)

If you want to iterate on prompts without re-scraping Reddit each time:

```bash
# 1. Just scrape (no LLM calls)
sniper collect -k "your keyword" --limit 12 -o threads.json

# 2. Run the LLM phase against the saved file
sniper run \
  -k "your keyword" \
  -c "..." -s "..." -l "..." -u "..." \
  --threads-json threads.json
```

This lets you tweak the prompt files in `prompts/` and re-run for cheap.

## Tuning behavior

All knobs live in `.env`:

| Variable | Effect |
| --- | --- |
| `ANTHROPIC_MODEL` | `claude-opus-4-7` for best quality, `claude-sonnet-4-6` for ~3x cheaper and almost as good |
| `SNIPER_HEADLESS` | `true` for silent runs after you've signed in once; `false` for visible browser |
| `SNIPER_BROWSER_CHANNEL` | `chrome` uses your system Chrome if installed; `chromium` uses Playwright's |
| `SNIPER_REDDIT_THREAD_LIMIT` | Default 12. Push to 15–20 for lead-magnet-quality depth |
| `SNIPER_OUTPUT_DIR` | Where outputs land |

## Editing the prompts

Every prompt the agent runs lives in `prompts/`. Plain text files. Edit them in any editor.

If you want a different output format for, say, the Google Ads variation — open `prompts/module5_google_ads.txt`, change the structure, save. The next `sniper run` uses the new version.

The placeholders the agent fills in:
- `{COMPANY_NAME}` — `-c`
- `{SERVICE_TYPE}` — `-s`
- `{LOCATION}` — `-l`
- `{TARGET_URL}` — `-u`
- `{KEYWORD}` — `-k`
- `{REDDIT_DATA}` — substituted into module2 only, the raw thread bundle
- (the rest of the prompts receive the normalized research JSON as a prepended context blob automatically)

## Common errors and fixes

**"ANTHROPIC_API_KEY not set."**
The agent isn't seeing your key. Confirm `.env` is in the project root (not a subfolder), the line is `ANTHROPIC_API_KEY=sk-ant-...` with no quotes, and you ran `sniper` from the project root.

**Browser opens but Reddit shows a login wall on every thread.**
Run once with `SNIPER_HEADLESS=false`, sign in manually in the Chromium window, close the window. The session is stored in `.playwright_state/` for future runs.

**Scraper grabs 0 threads.**
Your keyword is too narrow or has no Reddit presence. Test by pasting it into reddit.com/search yourself — if Reddit's own search shows fewer than 4 results, the agent will too. Broaden the keyword.

**Claude returns malformed JSON during the research step.**
The agent retries 4 times with exponential backoff. If it still fails, your scrape probably included threads in a non-English language or with no text content. Re-run with a different keyword.

**One specific prompt produces weak output.**
Open that prompt file, look at it, decide what's wrong, edit it, re-run with `--threads-json` to avoid re-scraping. This is the supported way to tune output quality.

## What to do after your first successful run

Pick the asset that maps most directly to revenue for you:

- If you have an active money page already, start with `04a_seo_suite.md` and `04b_ai_aligned_content.md`. Get them on the page this week.
- If you have an active ad budget, start with `05_google_ads.md` and `06_facebook_ads.md`.
- If you want lead capture, start with the lead magnet PDF and an opt-in page.

Whichever one you pick, finish it. The mistake people make with this workflow is running it five times across five keywords without publishing any of the outputs. The agent makes assets free; *shipping* assets is what makes money. Lesson 12 is about that gap.
