# Spark Console — theme spec

Custom dark theme for redditsniper.mikee.ai. Premium dev-tool aesthetic — slightly cooler than the previous palette, with a secondary teal accent that complements the primary orange without competing.

## Colors

```
--bg                #0a0d14    deepest, page background — colder than #0b0f17
--surface           #11151f    cards, sections-on-bg
--surface-2         #161c2a    raised elements, popovers, code-on-card
--surface-3         #1d2538    inputs, hover targets
--border            #1d2538    subtle dividers
--border-strong     #293449    hover/active borders

--fg                #edf1f7    primary text (very slightly warm — easier to read than pure #fff)
--fg-soft           #a6b0c4    secondary text, labels
--fg-mute           #6a7491    captions, hints, footers

--accent            #ff5722    primary CTA, brand
--accent-soft       #ff7849    hover/lighter
--accent-dim        rgba(255, 87, 34, 0.14)
--accent-2          #5eead4    teal — info, "live", success-adjacent
--accent-2-dim      rgba(94, 234, 212, 0.12)

--good              #4ade80
--warn              #fbbf24
--danger            #f87171
--link              #93c5fd

--code-bg           #080b12    deepest, code blocks on cards
--code-fg           #e6ebf5
```

## Type scale

Variable Inter for UI, JetBrains Mono for code.

```
--text-xs    12px / 16px / 500
--text-sm    14px / 20px / 500
--text-base  16px / 24px / 400
--text-md    17px / 26px / 400   ← body default
--text-lg    19px / 28px / 500
--text-xl    22px / 30px / 600
--text-2xl   28px / 34px / 700
--text-3xl   36px / 42px / 800
--text-4xl   48px / 54px / 800
--text-hero  clamp(38px, 5.5vw, 64px) / 1.05 / 800

font-feature-settings: "cv11" 1, "ss01" 1;    /* Inter alt 4/6/9 + curved tail */
letter-spacing-tight: -0.025em;
letter-spacing-eyebrow: 0.08em;
```

## Spacing

```
--space-xs    4px
--space-sm    8px
--space-md    12px
--space-lg    16px
--space-xl    24px
--space-2xl   32px
--space-3xl   48px
--space-4xl   64px
--space-5xl   96px
```

## Radius

```
--r-xs   4px
--r-sm   6px
--r-md   8px
--r-lg   10px     ← default for cards
--r-xl   14px
--r-2xl  20px
--r-full 9999px
```

## Shadow

```
--shadow-xs    0 1px 2px rgba(0,0,0,0.4)
--shadow-sm    0 2px 6px rgba(0,0,0,0.5)
--shadow-md    0 8px 24px rgba(0,0,0,0.55)
--shadow-lg    0 18px 48px -12px rgba(0,0,0,0.7)
--shadow-glow  0 24px 60px -22px rgba(255,87,34,0.30)
```

## How it's different from v3

- Background +1 step deeper, more graphite tone
- Adds a secondary teal accent (`--accent-2`) so non-CTA elements (proof strip stats, "live" pills, inline links inside cards) have a place to live without competing with the orange CTA
- Three surface elevations instead of one
- Inter font features turned on (cv11 + ss01) — sharper 4/6/9 and tail forms
- Tighter eyebrow letter-spacing
- New `--shadow-glow` for the hero form card
