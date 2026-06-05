"""The 5-email SOAP sequence sent on subscribe.

Each entry: subject, preview, plain-text body, HTML body.
Two template variables get substituted at send time:
    {{base_url}}        — https://redditsniper.mikee.ai
    {{unsubscribe_url}} — signed link unique to the subscriber

Drip cadence: emails fire at +0min, +24h, +72h, +144h, +216h after subscribe.
"""
from __future__ import annotations
import html as _html
from dataclasses import dataclass
from typing import Sequence


@dataclass(frozen=True)
class Email:
    n: int
    delay_hours: int
    subject: str
    preview: str
    text: str
    html: str


def _wrap_html(preview: str, body_html: str) -> str:
    """Wrap email body in a simple, deliverability-friendly HTML shell."""
    return f"""<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width,initial-scale=1" />
    <title></title>
  </head>
  <body style="margin:0;padding:0;background:#f6f7f9;color:#111;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,Helvetica,Arial,sans-serif;line-height:1.55;">
    <!-- inbox preview text -->
    <div style="display:none;max-height:0;overflow:hidden;visibility:hidden;mso-hide:all;">{_html.escape(preview)}</div>
    <table role="presentation" cellspacing="0" cellpadding="0" border="0" width="100%" style="background:#f6f7f9;">
      <tr>
        <td align="center" style="padding:24px 12px;">
          <table role="presentation" cellspacing="0" cellpadding="0" border="0" width="600" style="max-width:600px;background:#ffffff;border-radius:10px;border:1px solid #e5e7eb;">
            <tr>
              <td style="padding:28px 32px 8px 32px;">
                <a href="{{{{base_url}}}}/" style="text-decoration:none;color:#111;font-weight:800;font-size:14px;letter-spacing:0.5px;">
                  reddit<span style="color:#e64a19;">sniper</span>
                </a>
              </td>
            </tr>
            <tr>
              <td style="padding:8px 32px 32px 32px;font-size:16px;color:#1f2937;">
{body_html}
              </td>
            </tr>
            <tr>
              <td style="padding:0 32px 28px 32px;font-size:12px;color:#6b7280;border-top:1px solid #f1f2f4;padding-top:18px;">
                Sent by mikee at <a href="{{{{base_url}}}}/" style="color:#6b7280;">redditsniper.mikee.ai</a>.
                You're getting these because you subscribed to the free agent.
                <a href="{{{{unsubscribe_url}}}}" style="color:#6b7280;text-decoration:underline;">Unsubscribe</a> any time, one click.
              </td>
            </tr>
          </table>
        </td>
      </tr>
    </table>
  </body>
</html>"""


# Helpers for body composition — keep each email's body in one block.
def _p(s: str) -> str:
    return f'<p style="margin:0 0 16px 0;">{s}</p>'


def _h2(s: str) -> str:
    return f'<h2 style="font-size:18px;font-weight:700;margin:28px 0 10px 0;color:#111;">{s}</h2>'


def _btn(href: str, label: str) -> str:
    return (
        f'<p style="margin:24px 0;"><a href="{href}" '
        'style="display:inline-block;background:#e64a19;color:#fff;font-weight:700;'
        'padding:12px 22px;border-radius:8px;text-decoration:none;">'
        f'{label}</a></p>'
    )


def _ps(s: str) -> str:
    return (
        '<p style="margin:28px 0 0 0;font-size:14px;color:#374151;border-top:1px solid #f1f2f4;padding-top:18px;">'
        f'{s}</p>'
    )


# ═════════════════════════════════════════════════════════════════════════════
# Email 1 — SET THE STAGE
# ═════════════════════════════════════════════════════════════════════════════

E1_TEXT = """A confession before we go any further.

Last year I worked on a project I'm now slightly embarrassed to talk about.

A client hired me to figure out what their actual customers cared about. Not what surveys said. Not what the marketing director thought. The real, raw, "what are they bitching about on the internet at 11pm" version of their audience.

The right answer was simple: go where those people hung out, read the conversations, write down their actual words.

The way I did it was idiotic.

I opened Reddit. I made a spreadsheet. And for the next three weeks I sat there, manually, reading thread after thread after thread. Highlighting quotes. Categorizing complaints. Trying to keep my eyes from glazing over after the seventh "anyone else have this problem with...?" thread of the day.

Three weeks of my life.

When I delivered the report, the client loved it. They said it was the first time they'd seen their own customers described in words their own customers would actually use. They paid the invoice without a single line-item question. They asked when I could do it for the other two service lines.

That should have been the win.

It wasn't, because by the third "can you do it again?" I was looking at my calendar and doing the math.

Three weeks per service line. Three service lines per client. I could maybe juggle two clients before I'd be working seventy hours a week reading internet strangers complain about dentists.

Something was very wrong with the picture.

I'll spare you the next two months of bad decisions. The short version: I tried hiring it out. The contractors did the work, but the quality dropped — the magic wasn't in the volume of threads, it was in noticing the one sentence in the one thread that captured the whole thing. That was instinct, and instinct doesn't outsource cleanly.

Then I tried building a template. The template was fine, but it was still me doing the work.

Then — finally — I tried writing a small script.

Not a complicated thing. A hundred lines of Python that opened a browser, searched Reddit for a keyword, pulled the top threads, and dumped them into a text file. Twenty minutes of work, sloppy, ugly.

That's when it hit me.

Hold on — what would have taken me three weeks just took ninety seconds.

And the part that mattered — noticing which quote was the killer one — could be done by an LLM in another sixty seconds if I gave it the right prompt.

The whole project. Three weeks. Compressed into two and a half minutes.

I sat there staring at the terminal output for probably five full minutes without moving.

Because once you see that, you can't unsee it. The thing I'd been selling my hours for — the thing I thought was my hard-won professional skill — was 95% mechanical. And it was the mechanical 95% that the new tools were quietly eating in real time, while most of my peers in the agency space were still doing it by hand.

That was the door.

You signed up to this list because you wanted what's behind it — the agent that does this collection + analysis pipeline end-to-end. It's yours. Take it. Run it on a real keyword tonight.

→ {{base_url}}/

But I want to be honest with you about something while you're at the top of this journey.

The agent isn't the win.

Read that sentence again. The agent isn't the win.

The agent is a worker. One worker, doing one thing. That's useful — it'll save you the three weeks I burned — but if you stop at "I have an agent," you're going to end up doing what I used to do, only faster.

The actual win is the system around the agent. Knowing what to feed it. Knowing what to do with the output. Knowing how to chain it to the next worker. Knowing which of your hours it can permanently replace, and which it can't.

That's what the 12-lesson course is built around. The agent is the first move. The course is the system that turns that one move into something you can deploy across every client, every keyword, every campaign.

→ {{base_url}}/course/

You don't have to take the course in one sitting. Most people I trust read lesson 2 (the keyword formula), run the agent once on a real keyword, then come back to lesson 5 with the results in their hand. That order — read a little, run it, read more — sticks better than trying to read all twelve in a row.

Tomorrow I want to tell you about the moment a few months after that ninety-second realization when I almost lost a client over this exact thing. It wasn't the win story. It was the part right before, where I nearly torched the whole experiment because I thought I had to do everything myself.

I made every classic mistake. I think you might be about to make a few of them yourself. I want to put you in front of them before you do.

Watch your inbox tomorrow.

— mikee

P.S. — If you've already downloaded the agent and you're staring at the zip going "OK, but what do I actually type first," lesson 11 ("Running the free agent end-to-end") has the exact command for your first run. Pair it with lesson 2's keyword formula and you'll be looking at real output in ten minutes flat. {{base_url}}/course/
"""

E1_HTML = (
    _p("A confession before we go any further.")
    + _p("Last year I worked on a project I'm now slightly embarrassed to talk about.")
    + _p("A client hired me to figure out what their actual customers cared about. Not what surveys said. Not what the marketing director thought. The real, raw, &ldquo;what are they bitching about on the internet at 11pm&rdquo; version of their audience.")
    + _p("The right answer was simple: go where those people hung out, read the conversations, write down their actual words.")
    + _p("The way I did it was idiotic.")
    + _p("I opened Reddit. I made a spreadsheet. And for the next <em>three weeks</em> I sat there, manually, reading thread after thread after thread. Highlighting quotes. Categorizing complaints. Trying to keep my eyes from glazing over after the seventh &ldquo;anyone else have this problem with&hellip;?&rdquo; thread of the day.")
    + _p("Three weeks of my life.")
    + _p("When I delivered the report, the client loved it. They said it was the first time they&rsquo;d seen their own customers described in words their own customers would actually use. They paid the invoice without a single line-item question. They asked when I could do it for the other two service lines.")
    + _p("That should have been the win.")
    + _p("It wasn&rsquo;t, because by the third &ldquo;can you do it again?&rdquo; I was looking at my calendar and doing the math.")
    + _p("Three weeks per service line. Three service lines per client. I could maybe juggle two clients before I&rsquo;d be working seventy hours a week reading internet strangers complain about dentists.")
    + _p("Something was very wrong with the picture.")
    + _p("I&rsquo;ll spare you the next two months of bad decisions. The short version: I tried hiring it out. The contractors did the work, but the quality dropped &mdash; the magic wasn&rsquo;t in the volume of threads, it was in noticing the <em>one</em> sentence in the <em>one</em> thread that captured the whole thing. That was instinct, and instinct doesn&rsquo;t outsource cleanly.")
    + _p("Then I tried building a template. The template was fine, but it was still me doing the work.")
    + _p("Then &mdash; finally &mdash; I tried writing a small script.")
    + _p("Not a complicated thing. A hundred lines of Python that opened a browser, searched Reddit for a keyword, pulled the top threads, and dumped them into a text file. Twenty minutes of work, sloppy, ugly.")
    + _p("That&rsquo;s when it hit me.")
    + _p("Hold on &mdash; what would have taken me three weeks just took ninety seconds.")
    + _p("And the part that mattered &mdash; <em>noticing which quote was the killer one</em> &mdash; could be done by an LLM in another sixty seconds if I gave it the right prompt.")
    + _p("The whole project. Three weeks. Compressed into two and a half minutes.")
    + _p("I sat there staring at the terminal output for probably five full minutes without moving.")
    + _p("Because once you see that, you can&rsquo;t unsee it. The thing I&rsquo;d been <em>selling my hours for</em> &mdash; the thing I thought was my hard-won professional skill &mdash; was 95% mechanical. And it was the mechanical 95% that the new tools were quietly eating in real time, while most of my peers in the agency space were still doing it by hand.")
    + _p("That was the door.")
    + _p("You signed up to this list because you wanted what&rsquo;s behind it &mdash; the agent that does this collection + analysis pipeline end-to-end. It&rsquo;s yours. Take it. Run it on a real keyword tonight.")
    + _btn("{{base_url}}/", "Open your downloads →")
    + _p("But I want to be honest with you about something while you&rsquo;re at the top of this journey.")
    + _p("<strong>The agent isn&rsquo;t the win.</strong>")
    + _p("Read that sentence again. The agent isn&rsquo;t the win.")
    + _p("The agent is a worker. One worker, doing one thing. That&rsquo;s useful &mdash; it&rsquo;ll save you the three weeks I burned &mdash; but if you stop at &ldquo;I have an agent,&rdquo; you&rsquo;re going to end up doing what I used to do, only faster.")
    + _p("The actual win is the <em>system around the agent</em>. Knowing what to feed it. Knowing what to do with the output. Knowing how to chain it to the next worker. Knowing which of your hours it can permanently replace, and which it can&rsquo;t.")
    + _p("That&rsquo;s what the 12-lesson course is built around. The agent is the first move. The course is the system that turns that one move into something you can deploy across every client, every keyword, every campaign.")
    + _btn("{{base_url}}/course/", "Open the course →")
    + _p("You don&rsquo;t have to take it in one sitting. Most people I trust read lesson 2 (the keyword formula), run the agent once on a real keyword, then come back to lesson 5 with the results in their hand. That order &mdash; read a little, run it, read more &mdash; sticks better than trying to read all twelve in a row.")
    + _p("Tomorrow I want to tell you about the moment a few months after that ninety-second realization when I almost lost a client over this exact thing. It wasn&rsquo;t the win story. It was the part right before, where I nearly torched the whole experiment because I thought I had to do everything myself.")
    + _p("I made every classic mistake. I think you might be about to make a few of them yourself. I want to put you in front of them before you do.")
    + _p("Watch your inbox tomorrow.")
    + _p("&mdash; mikee")
    + _ps("<strong>P.S.</strong> &mdash; If you&rsquo;ve already downloaded the agent and you&rsquo;re staring at the zip going &ldquo;OK, but what do I actually type first,&rdquo; lesson 11 (&ldquo;Running the free agent end-to-end&rdquo;) has the exact command for your first run. Pair it with lesson 2&rsquo;s keyword formula and you&rsquo;ll be looking at real output in ten minutes flat. <a href=\"{{base_url}}/course/\" style=\"color:#e64a19;\">{{base_url}}/course/</a>")
)


# ═════════════════════════════════════════════════════════════════════════════
# Email 2 — HIGH DRAMA
# ═════════════════════════════════════════════════════════════════════════════

E2_TEXT = """A few months after the discovery I told you about yesterday, I almost set the whole thing on fire.

Here's what happened.

The agent was working. Reddit collection, sentiment analysis, the whole pipeline. I'd hooked it up to two clients and the deliverables were going out faster and cleaner than anything I'd shipped manually. On paper, it was a win.

The problem was, I hadn't actually changed how I worked.

I still treated every client like a custom project. I still wrote every blog post personally. I still rebuilt the same Google Ads structure from scratch every time I onboarded someone new. The agent was saving me the research week, sure — but I was filling that week back up with seven other manual tasks I'd convinced myself I had to personally do.

If you've ever been busy without making progress, you know exactly what that month felt like.

By week three of that month my fiancée walked into the office at 11pm and said, in the calm voice that meant we were going to have an actual conversation, "What are you doing?"

I said I was finishing a deliverable.

She said, "You finished one at 6. You finished one at 9. You're starting another one at 11."

I didn't have an answer. Just a list.

The list — the one I was rebuilding for every client — was the problem.

The next Monday a client emailed.

You know the email I mean. The one where the subject line is just their name and a question mark. The one that loads slowly because your stomach drops while you're still on the preview.

They wanted to talk. Not on email. On a call.

I'll spare you the dramatic re-creation. Here's what was actually wrong: they'd seen a competitor's site outrank theirs on a keyword they'd been paying me to win for six months. The competitor's content was, in their words, "kind of cheap-looking." So how, they wanted to know, were they losing to a worse-looking site?

I opened the competitor's site while we were still on the call. I could see immediately what had happened.

Their pages weren't prettier. Their domain wasn't stronger. They had no extra backlinks.

But every page on their site — and there were hundreds — was clearly produced from the same template. Same FAQ structure. Same comparison table. Same "here's what most people get wrong" lead. Even the bad ones had a discipline to them. Like a small army was producing them on a schedule.

They were producing content like a system. I was producing content like an artisan.

And the model didn't care which one was prettier. The model cared which one was structured for it to lift.

After we got off the call I sat there for a long time. Long enough that I think my coffee was actually cold for the first time in a year.

There's a moment in every project — every business, every job, every relationship — where you realize the problem isn't what you've been doing. The problem is the level you've been doing it at.

That was the moment.

The work I'd been calling "craft" was actually just expensive friction. The competitor I'd been quietly looking down on had figured out that the leverage wasn't in any single piece of content. It was in the machine that produced the content.

Their machine wasn't sophisticated. From what I could tell from their footer + a little snooping, it was someone with a templated WordPress theme + a content brief + maybe one freelance writer + a routine. That was it. No fancy AI. No agency. Just discipline applied at a scale that I, with my "premium quality custom work" pitch, couldn't match.

But here's the thing that actually unlocked the next chapter, and this is the part I want you to sit with:

Their machine was just barely better than nothing. Templated FAQ. Templated CTA. Templated table. The model picked them up because they had any structure at all and my client's pages had none.

If their machine was beating mine while I had three weeks of audience research and they had a template — what happens when I take their discipline and stack my research on top of it?

I shut the laptop. Went to bed at a reasonable hour for the first time in two months.

The next morning I started something different.

I'll show you what in tomorrow's email, because the moment I'm describing in it is genuinely the one where everything pivoted for me, and I think it's the moment you're going to need too if you're going to get any real return out of the agent you downloaded yesterday.

For now, two things you can do:

1. If you've run the agent on a keyword already — pull up the output folder. Don't read the markdown yet. Just count the files. Notice how many of them are individual templates the agent already built for you. (FAQ, comparison, ads, shorts, lead magnet.) You already have a content machine. Most people stare at it and don't realize it.

→ {{base_url}}/

2. If you haven't run it yet, lesson 11 has the install + first run in about three minutes. The bottleneck for most readers between today and tomorrow's email isn't time. It's that they haven't seen a real output folder of their own yet. Don't read more of the course until you've seen yours.

→ {{base_url}}/course/

Tomorrow: the realization that turned "I have an agent" into "I have a business."

— mikee

P.S. — If you're reading this thinking "I'm not running an agency, this doesn't apply to me" — read it again with the word "client" replaced with "project." The shape is the same. Doesn't matter whether you're running an agency, a SaaS, a freelance thing, or your own product. The expensive friction in your week is the same kind of thing.
"""

E2_HTML = (
    _p("A few months after the discovery I told you about yesterday, I almost set the whole thing on fire.")
    + _p("Here&rsquo;s what happened.")
    + _p("The agent was working. Reddit collection, sentiment analysis, the whole pipeline. I&rsquo;d hooked it up to two clients and the deliverables were going out faster and cleaner than anything I&rsquo;d shipped manually. On paper, it was a win.")
    + _p("The problem was, <em>I hadn&rsquo;t actually changed how I worked.</em>")
    + _p("I still treated every client like a custom project. I still wrote every blog post personally. I still rebuilt the same Google Ads structure from scratch every time I onboarded someone new. The agent was saving me the research week, sure &mdash; but I was filling that week back up with seven other manual tasks I&rsquo;d convinced myself I had to personally do.")
    + _p("If you&rsquo;ve ever been busy without making progress, you know exactly what that month felt like.")
    + _p("By week three of that month my fianc&eacute;e walked into the office at 11pm and said, in the calm voice that meant we were going to have an actual conversation, &ldquo;What are you doing?&rdquo;")
    + _p("I said I was finishing a deliverable.")
    + _p("She said, &ldquo;You finished one at 6. You finished one at 9. You&rsquo;re starting another one at 11.&rdquo;")
    + _p("I didn&rsquo;t have an answer. Just a list.")
    + _p("The list &mdash; the one I was rebuilding for every client &mdash; was the problem.")
    + _p("The next Monday a client emailed.")
    + _p("You know the email I mean. The one where the subject line is just their name and a question mark. The one that loads slowly because your stomach drops while you&rsquo;re still on the preview.")
    + _p("They wanted to talk. Not on email. On a call.")
    + _p("I&rsquo;ll spare you the dramatic re-creation. Here&rsquo;s what was actually wrong: they&rsquo;d seen a competitor&rsquo;s site outrank theirs on a keyword they&rsquo;d been paying me to win for six months. The competitor&rsquo;s content was, in their words, &ldquo;kind of cheap-looking.&rdquo; So how, they wanted to know, were they losing to a worse-looking site?")
    + _p("I opened the competitor&rsquo;s site while we were still on the call. I could see immediately what had happened.")
    + _p("Their pages weren&rsquo;t prettier. Their domain wasn&rsquo;t stronger. They had no extra backlinks.")
    + _p("But every page on their site &mdash; and there were hundreds &mdash; was clearly produced from the same template. Same FAQ structure. Same comparison table. Same &ldquo;here&rsquo;s what most people get wrong&rdquo; lead. Even the bad ones had a discipline to them. Like a small army was producing them on a schedule.")
    + _p("They were producing content <em>like a system.</em> I was producing content <em>like an artisan.</em>")
    + _p("And the model didn&rsquo;t care which one was prettier. The model cared which one was <em>structured for it to lift</em>.")
    + _p("After we got off the call I sat there for a long time. Long enough that I think my coffee was actually cold for the first time in a year.")
    + _p("There&rsquo;s a moment in every project &mdash; every business, every job, every relationship &mdash; where you realize the problem isn&rsquo;t what you&rsquo;ve been doing. The problem is the <em>level</em> you&rsquo;ve been doing it at.")
    + _p("That was the moment.")
    + _p("The work I&rsquo;d been calling &ldquo;craft&rdquo; was actually just expensive friction. The competitor I&rsquo;d been quietly looking down on had figured out that the leverage wasn&rsquo;t in any single piece of content. It was in the <em>machine that produced the content</em>.")
    + _p("Their machine wasn&rsquo;t sophisticated. Templated WordPress theme + a content brief + maybe one freelance writer + a routine. That was it. No fancy AI. No agency. Just discipline applied at a scale that I, with my &ldquo;premium quality custom work&rdquo; pitch, couldn&rsquo;t match.")
    + _p("But here&rsquo;s the thing that actually unlocked the next chapter, and this is the part I want you to sit with:")
    + _p("Their machine was <em>just barely</em> better than nothing. The model picked them up because they had <em>any</em> structure at all and my client&rsquo;s pages had none.")
    + _p("If their machine was beating mine while I had three weeks of audience research and they had a template &mdash; what happens when I take their discipline and stack <em>my research</em> on top of it?")
    + _p("I shut the laptop. Went to bed at a reasonable hour for the first time in two months.")
    + _p("The next morning I started something different.")
    + _p("I&rsquo;ll show you what in tomorrow&rsquo;s email, because the moment I&rsquo;m describing in it is genuinely the one where everything pivoted for me, and I think it&rsquo;s the moment you&rsquo;re going to need too.")
    + _h2("Two things you can do today")
    + _p("<strong>1.</strong> If you&rsquo;ve run the agent on a keyword already &mdash; pull up the output folder. Don&rsquo;t read the markdown yet. Just count the files. Notice how many of them are individual <em>templates</em> the agent already built for you. (FAQ, comparison, ads, shorts, lead magnet.) You already have a content machine. Most people stare at it and don&rsquo;t realize it.")
    + _btn("{{base_url}}/", "Open your downloads →")
    + _p("<strong>2.</strong> If you haven&rsquo;t run it yet, lesson 11 has the install + first run in about three minutes. The bottleneck for most readers between today and tomorrow&rsquo;s email isn&rsquo;t time. It&rsquo;s that they haven&rsquo;t seen a real output folder of their own yet. Don&rsquo;t read more of the course until you&rsquo;ve seen yours.")
    + _btn("{{base_url}}/course/11-run-the-agent", "Lesson 11 — first run →")
    + _p("Tomorrow: the realization that turned &ldquo;I have an agent&rdquo; into &ldquo;I have a business.&rdquo;")
    + _p("&mdash; mikee")
    + _ps("<strong>P.S.</strong> &mdash; If you&rsquo;re reading this thinking &ldquo;I&rsquo;m not running an agency, this doesn&rsquo;t apply to me&rdquo; &mdash; read it again with the word &ldquo;client&rdquo; replaced with &ldquo;project.&rdquo; The shape is the same. Doesn&rsquo;t matter whether you&rsquo;re running an agency, a SaaS, a freelance thing, or your own product. The expensive friction in your week is the same kind of thing.")
)


# ═════════════════════════════════════════════════════════════════════════════
# Email 3 — EPIPHANY
# ═════════════════════════════════════════════════════════════════════════════

E3_TEXT = """I told you yesterday that the next morning I started something different.

Here's the realization that made it possible.

I'd been thinking about AI wrong.

For about a year leading up to that moment, I'd treated every AI tool I used like a faster version of the manual thing I was already doing. ChatGPT was a faster way to write a paragraph. Midjourney was a faster way to make an image. The agent I'd built was a faster way to read Reddit.

Faster. Faster. Faster.

Every one of those was true, and every one of those was a small win, and every one of those added up to nothing because I was still the one doing the work. The AI was a coffee machine that made my coffee 5% faster, but I was still the barista.

The reframe was this:

AI is not a tool. AI is a worker.

I know — that sounds like a LinkedIn slide deck. Stay with me for a second because the implication is real.

If AI is a tool, you ask: "How can I use this to do my job better?"

If AI is a worker, you ask: "What part of my job can I just hand to it?"

Those are different questions and they lead to violently different decisions.

The first question keeps you in the loop. You're still doing the work, just with a faster pencil. You scale linearly with your hours.

The second question takes you out of the loop. The work happens whether you're at the desk or asleep. You scale with the number of workers — and you can hire more without paying salaries.

The shift between those two questions is the whole game.

Most people, even people who use AI every day, are still inside question one. They think they're being efficient. They're actually just sweating in a slightly cooler room.

OK, so what does it actually look like to treat AI as a worker?

Three pieces. I'm going to keep this concrete.

PIECE ONE: every worker has a job description.

A worker is hired to do one job, reliably, on a defined input, producing a defined output. Not "be helpful." Not "write good content." One job.

In the agent you downloaded, every prompt in the chain is a job description for a different worker.

- The "research extractor" worker is hired to read a batch of Reddit threads and produce a JSON file of pains, quotes, and sentiment. That's its whole job. It doesn't know anything else.
- The "Google Ads writer" worker is hired to take that JSON and produce 3-5 RSA variations within the 30/90 character limits. That's its whole job.
- The "lead magnet writer" worker is hired to produce a 1,200-word PDF outline. That's its whole job.

Each one is small. Each one is replaceable. Each one is auditable.

This is why "use ChatGPT to do my marketing" never works for most people. It's like hiring one employee and assigning them every role in the company. They'll do all of it badly because none of it is a clear job.

PIECE TWO: every system is a chain of jobs.

The leverage doesn't come from one worker. It comes from chaining them.

When the research extractor finishes, its output is the input to four other workers — ads, content, scripts, lead magnet. None of them have to read the threads themselves. None of them duplicate effort. They all reference the same source of truth.

The chain is the system. The chain is what produces results while you sleep.

This is the part most people skip. They build one good prompt, run it manually, copy the output, run another good prompt, copy that output, run a third. They've automated nothing. They've just typed more.

The chain has to actually be wired together. The output of step one has to flow into step two without you in the middle.

PIECE THREE: you become the supervisor, not the labor.

Once you have a system that runs end-to-end on its own, your job changes.

You stop writing FAQs. You start deciding which FAQs are good and which need a rewrite.

You stop reading Reddit threads. You start picking the keywords the agent gets pointed at.

You stop spending hours producing. You start spending minutes reviewing.

The math of that change is enormous. A bad day of producing manually is maybe two deliverables. A bad day of supervising is twelve. And the supervisor's day doesn't burn you out — because reviewing is light cognitive work, not heavy creative work.

The skill ceiling goes up. The hours go down. The output goes up. All three at the same time.

If you've never sat in the supervisor seat of a working system, this sounds like a slogan. Once you have, it sounds like an obvious description of reality.

OK. So how do you actually get there from the agent download in your inbox?

You already have the worker. That's the agent.
You need the job descriptions — those are the prompts in the chain. Already in the zip.
You need the chain itself — that's pipeline.py. Already in the zip.

What you don't have yet is the operator's manual for being the supervisor. That's what the course is for.

If you only do one lesson today, do lesson 4 (the four-bucket pain-point frame) plus lesson 7 (Google Ads from real complaints). Those two together will teach you more about what "reviewing AI output" actually looks like than ten hours of YouTube videos.

→ {{base_url}}/course/

Tomorrow I want to show you what this looks like 90 days in. Not in theory. In what your week starts to feel like once the system runs without you in the middle of it. That part is honestly weirder than I expected.

You'll see what I mean.

— mikee

P.S. — Skeptical of "AI as a worker"? Fair. The cheap version of this is "use Zapier to send a Slack notification when a form gets filled out." That's a worker too. The expensive version is what we're building. The skill — and the reason most people stay stuck — is recognizing every place in your week where a small worker could be slotted in. The agent you have right now is one such place. There are probably eight more in your current workflow you haven't noticed yet.
"""

E3_HTML = (
    _p("I told you yesterday that the next morning I started something different.")
    + _p("Here&rsquo;s the realization that made it possible.")
    + _p("I&rsquo;d been thinking about AI wrong.")
    + _p("For about a year I&rsquo;d treated every AI tool I used like a faster version of the manual thing I was already doing. ChatGPT was a faster way to write a paragraph. Midjourney was a faster way to make an image. The agent I&rsquo;d built was a faster way to read Reddit.")
    + _p("Faster. Faster. Faster.")
    + _p("Every one of those was true, and every one of those was a small win, and every one of those <em>added up to nothing</em> because I was still the one doing the work. The AI was a coffee machine that made my coffee 5% faster, but I was still the barista.")
    + _p("The reframe was this:")
    + _p("<strong>AI is not a tool. AI is a worker.</strong>")
    + _p("I know &mdash; that sounds like a LinkedIn slide deck. Stay with me for a second because the implication is real.")
    + _p("If AI is a tool, you ask: &ldquo;How can I use this to do my job better?&rdquo;")
    + _p("If AI is a worker, you ask: &ldquo;What part of my job can I just <em>hand to it</em>?&rdquo;")
    + _p("Those are different questions and they lead to violently different decisions.")
    + _p("The first question keeps you in the loop. You&rsquo;re still doing the work, just with a faster pencil. You scale linearly with your hours.")
    + _p("The second question takes you out of the loop. The work happens whether you&rsquo;re at the desk or asleep. You scale with the number of workers &mdash; and you can hire more without paying salaries.")
    + _p("The shift between those two questions is the whole game.")
    + _h2("Three pieces of a real automation system")
    + _p("<strong>Piece one: every worker has a job description.</strong>")
    + _p("A worker is hired to do <em>one</em> job, reliably, on a defined input, producing a defined output. Not &ldquo;be helpful.&rdquo; Not &ldquo;write good content.&rdquo; One job.")
    + _p("In the agent you downloaded, every prompt in the chain is a job description for a different worker.")
    + _p("&bull; The &ldquo;research extractor&rdquo; reads Reddit threads → JSON of pains, quotes, sentiment.<br/>&bull; The &ldquo;Google Ads writer&rdquo; reads that JSON → 3&ndash;5 RSA variations within 30/90 character limits.<br/>&bull; The &ldquo;lead magnet writer&rdquo; reads that JSON → a 1,200-word PDF outline.")
    + _p("Each one is small. Each one is replaceable. Each one is auditable.")
    + _p("This is why &ldquo;use ChatGPT to do my marketing&rdquo; never works. It&rsquo;s hiring one employee and assigning them every role in the company.")
    + _p("<strong>Piece two: every system is a chain of jobs.</strong>")
    + _p("The leverage doesn&rsquo;t come from one worker. It comes from chaining them.")
    + _p("When the research extractor finishes, its output is the <em>input</em> to four other workers. None of them duplicate effort. They all reference the same source of truth.")
    + _p("The chain is the system. The chain is what produces results while you sleep.")
    + _p("Most people skip this. They build one good prompt, run it manually, copy the output, run another good prompt. They&rsquo;ve automated nothing. They&rsquo;ve just typed more.")
    + _p("<strong>Piece three: you become the supervisor, not the labor.</strong>")
    + _p("Once you have a system that runs end-to-end on its own, your job changes.")
    + _p("You stop writing FAQs. You start deciding which FAQs are good and which need a rewrite.")
    + _p("You stop reading Reddit threads. You start picking the keywords the agent gets pointed at.")
    + _p("You stop spending hours producing. You start spending minutes <em>reviewing</em>.")
    + _p("The math of that change is enormous. A bad day of producing manually is maybe two deliverables. A bad day of supervising is twelve. And the supervisor&rsquo;s day doesn&rsquo;t burn you out &mdash; reviewing is light cognitive work, not heavy creative work.")
    + _p("The skill ceiling goes up. The hours go down. The output goes up. All three at the same time.")
    + _h2("Where you are right now")
    + _p("You already have the worker. That&rsquo;s the agent.<br/>You need the job descriptions &mdash; the prompts. Already in the zip.<br/>You need the chain &mdash; <code>pipeline.py</code>. Already in the zip.")
    + _p("What you don&rsquo;t have yet is the operator&rsquo;s manual for being the supervisor. That&rsquo;s the course.")
    + _p("If you only do one lesson today, do lesson 4 (the four-bucket pain-point frame) plus lesson 7 (Google Ads from real complaints). Those two together will teach you more about what &ldquo;reviewing AI output&rdquo; actually looks like than ten hours of YouTube videos.")
    + _btn("{{base_url}}/course/", "Open the course →")
    + _p("Tomorrow I want to show you what this looks like 90 days in. Not in theory. In what your week starts to feel like once the system runs without you in the middle of it. That part is honestly weirder than I expected.")
    + _p("You&rsquo;ll see what I mean.")
    + _p("&mdash; mikee")
    + _ps("<strong>P.S.</strong> &mdash; Skeptical of &ldquo;AI as a worker&rdquo;? Fair. The cheap version of this is &ldquo;use Zapier to send a Slack notification when a form gets filled out.&rdquo; That&rsquo;s a worker too. The expensive version is what we&rsquo;re building. The skill &mdash; and the reason most people stay stuck &mdash; is recognizing every place in your week where a small worker could be slotted in. The agent you have right now is one such place. There are probably eight more in your current workflow you haven&rsquo;t noticed yet.")
)


# ═════════════════════════════════════════════════════════════════════════════
# Email 4 — HIDDEN BENEFITS
# ═════════════════════════════════════════════════════════════════════════════

E4_TEXT = """It's been a few days. If you've stayed with me this far, thank you. Most lists lose people at email two. The fact that you're still here means you take this seriously, which is the only signal I actually care about.

Today I want to talk about the part of this shift that nobody warns you about.

The boring part.

Specifically — what it feels like, 90 days in, when the system you built is actually running without you. Because the marketing version of this is "more freedom, more revenue, more time on the beach." The honest version is weirder than that, and I think it's the version you should know before you get there.

Let me describe what it actually looks like for the people I know who've made this shift.

WEEK ONE WITHOUT THE MANUAL WORK: euphoria.

You finish a workday at noon. The work is done. Better than you would have done it. You don't quite trust it. You re-read the output three times to find the flaw. You can't find the flaw. You spend the afternoon doing nothing because the muscle memory of "must be doing something" hasn't worn off yet.

WEEK TWO: low-grade panic.

Now you have time on your hands and you don't know what to do with it. You start inventing busywork. You "polish" pages that didn't need polish. You reach out to clients who didn't ask to hear from you. You convince yourself the system must be missing something, so you spend hours scrolling through the outputs looking for problems that aren't there.

This is the dangerous week. A lot of people fall off here. They rebuild the manual workflow around the system because they're more comfortable being busy than being effective.

WEEK THREE TO SIX: re-org.

Slowly you start to notice. The clients who used to take three weeks to onboard now take one. The keywords you used to spend a Saturday picking now get queued in twenty minutes. The Sunday-evening dread of "what am I going to ship next week?" is just… gone, because next week is already mostly shipped.

You start saying no to projects you would have said yes to. Not because you're suddenly arrogant. Because you can see your week clearly for the first time in years and you can see what would actually fit.

MONTH TWO: the pricing shift.

This is the part nobody warned me about.

When your delivery time drops from three weeks to two days, you have a choice. You can cut your price 5x and do 5x more clients (and burn out again). Or you can keep your prices, deliver in 2 days instead of 3 weeks, and become known as the person who delivers.

The smart move is the second one. Almost nobody picks the second one at first because their inner artisan revolts at the idea of charging the same price for "less work."

Here's the math the artisan misses: the work is the same. The client outcome is the same. The only thing that changed is your time. Charging less just because you are working less is a tax on your own efficiency. The market doesn't see your hours. The market sees the deliverable.

The people who get the pricing piece right end up running a half-day workweek at the same revenue. The people who get it wrong end up running 50 clients for the same price they used to charge 10.

Both versions are still better than where you were. But one of them is a business and one of them is a job.

MONTH THREE: the weird part.

By month three the system is humming. You're the supervisor, not the labor. Your week has space in it. Things are good.

This is when the weird thing happens.

You start working on the system itself.

Not because anything is broken. Because you have the bandwidth to notice the small things. The prompt that produces slightly weak Facebook ad hooks. The supporting cluster page idea that always comes back too generic. The lead magnet PDF that could use one extra section.

You spend a Tuesday tuning one prompt. You spend a Wednesday adding a new step to the pipeline that publishes outputs to Notion automatically. You spend a Thursday writing a worker that pulls Google Search Console data and pipes it back into the agent's keyword selector.

You're not doing the work anymore. You're upgrading the workers. And every upgrade compounds across every future run.

This is the part where your trajectory permanently changes. The person who is using AI as a tool gets a 30% productivity boost. The person who is upgrading a system of workers gets a 30% boost that keeps compounding every quarter. After two years they're doing things the tool-user can't even attempt.

A few honest specifics from people I've talked to who've actually made this shift:

- One agency operator dropped from 47 hours/week to 18 within four months, kept the same retainer revenue, used the new time to build a productized offer. That offer now does more revenue than the retainers.
- A solo SaaS founder turned the audience-voice pipeline into the input for her changelog. Every release post is written in the exact phrasing her customers use in support tickets. Her engagement metrics on those posts went up 4x. She didn't change the product. She changed the words.
- A freelance copywriter — the most resistant of the three to anything that smelled like "AI" — used the agent on two pilot projects. The second one closed at 3x her usual rate because the deliverable made the client's CMO say "this is the first time someone has actually understood our customers." She hasn't pitched a project without it since.

None of those people are special. They just got past the artisan instinct and let the system actually run.

If you've done the agent run by now and looked at your output folder, you're closer to month-one euphoria than you might realize. The next step is doing it on a second keyword. Then a third. Three runs in, you'll know whether this is real for you or not.

Three runs is the bar. Not one. Not ten. Three.

If you haven't done a single run yet, today is the day.

→ {{base_url}}/

If you've done one and you're stuck, the course has a "second run" walkthrough that pre-empts the three most common stumbles.

→ {{base_url}}/course/11-run-the-agent

Tomorrow is the last email in this series. I want to tell you the one thing I would have done differently if I could start over from the day I downloaded my first version of this system. It would have shaved six months off the path. Don't miss it.

— mikee

P.S. — The pricing-shift section above is the most important paragraph in this whole sequence. If you're going to re-read one part later, re-read that one. It's the difference between "I built a faster version of my old job" and "I built a business."
"""

E4_HTML = (
    _p("It&rsquo;s been a few days. If you&rsquo;ve stayed with me this far, thank you. Most lists lose people at email two. The fact that you&rsquo;re still here means you take this seriously, which is the only signal I actually care about.")
    + _p("Today I want to talk about the part of this shift that nobody warns you about.")
    + _p("<strong>The boring part.</strong>")
    + _p("Specifically &mdash; what it feels like, 90 days in, when the system you built is <em>actually running without you</em>. Because the marketing version of this is &ldquo;more freedom, more revenue, more time on the beach.&rdquo; The honest version is weirder than that, and I think it&rsquo;s the version you should know before you get there.")
    + _h2("Week one: euphoria")
    + _p("You finish a workday at noon. The work is done. Better than you would have done it. You don&rsquo;t quite trust it. You re-read the output three times to find the flaw. You can&rsquo;t find the flaw. You spend the afternoon doing nothing because the muscle memory of &ldquo;must be doing something&rdquo; hasn&rsquo;t worn off yet.")
    + _h2("Week two: low-grade panic")
    + _p("Now you have time on your hands and you don&rsquo;t know what to do with it. You start inventing busywork. You &ldquo;polish&rdquo; pages that didn&rsquo;t need polish. You reach out to clients who didn&rsquo;t ask to hear from you. You convince yourself the system must be missing something, so you spend hours scrolling through the outputs looking for problems that aren&rsquo;t there.")
    + _p("This is the dangerous week. A lot of people fall off here. They rebuild the manual workflow around the system because they&rsquo;re more comfortable being busy than being effective.")
    + _h2("Weeks three to six: re-org")
    + _p("Slowly you start to notice. The clients who used to take three weeks to onboard now take one. The keywords you used to spend a Saturday picking now get queued in twenty minutes. The Sunday-evening dread of &ldquo;what am I going to ship next week?&rdquo; is just&hellip; gone, because next week is already mostly shipped.")
    + _p("You start saying no to projects you would have said yes to. Not because you&rsquo;re suddenly arrogant. Because you can see your week clearly for the first time in years.")
    + _h2("Month two: the pricing shift")
    + _p("This is the part nobody warned me about.")
    + _p("When your delivery time drops from three weeks to two days, you have a choice. You can cut your price 5x and do 5x more clients (and burn out again). Or you can keep your prices, deliver in 2 days instead of 3 weeks, and become known as <em>the person who delivers</em>.")
    + _p("The smart move is the second one. Almost nobody picks it because their inner artisan revolts at the idea of charging the same price for &ldquo;less work.&rdquo;")
    + _p("Here&rsquo;s the math the artisan misses: the work is the same. The client outcome is the same. The only thing that changed is <em>your time</em>. Charging less just because you&rsquo;re working less is a tax on your own efficiency. The market doesn&rsquo;t see your hours. The market sees the deliverable.")
    + _p("The people who get the pricing piece right end up running a half-day workweek at the same revenue. The people who get it wrong end up running 50 clients for the same price they used to charge 10.")
    + _p("Both versions are still better than where you were. But one of them is a business and one of them is a job.")
    + _h2("Month three: the weird part")
    + _p("By month three the system is humming. You&rsquo;re the supervisor, not the labor. Your week has space in it. Things are good.")
    + _p("This is when the weird thing happens.")
    + _p("You start working <em>on the system itself</em>.")
    + _p("Not because anything is broken. Because you have the bandwidth to notice the small things. The prompt that produces slightly weak Facebook ad hooks. The supporting cluster page idea that always comes back too generic. The lead magnet PDF that could use one extra section.")
    + _p("You spend a Tuesday tuning one prompt. A Wednesday adding a new step to the pipeline that publishes outputs to Notion automatically. A Thursday writing a worker that pulls Google Search Console data and pipes it back into the agent&rsquo;s keyword selector.")
    + _p("You&rsquo;re not doing the work anymore. You&rsquo;re <em>upgrading the workers</em>. And every upgrade compounds across every future run.")
    + _p("This is the part where your trajectory permanently changes. The person using AI as a tool gets a 30% productivity boost. The person upgrading a system of workers gets a 30% boost <em>that keeps compounding every quarter</em>. After two years they&rsquo;re doing things the tool-user can&rsquo;t even attempt.")
    + _h2("Three honest specifics")
    + _p("&bull; One agency operator dropped from 47 hours/week to 18 within four months, kept the same retainer revenue, used the new time to build a productized offer. That offer now does more revenue than the retainers.")
    + _p("&bull; A solo SaaS founder turned the audience-voice pipeline into the input for her changelog. Every release post is written in the exact phrasing her customers use in support tickets. Engagement on those posts went up 4x. She didn&rsquo;t change the product. She changed the words.")
    + _p("&bull; A freelance copywriter &mdash; the most resistant of the three to anything that smelled like &ldquo;AI&rdquo; &mdash; used the agent on two pilot projects. The second one closed at 3x her usual rate because the deliverable made the client&rsquo;s CMO say &ldquo;this is the first time someone has actually understood our customers.&rdquo; She hasn&rsquo;t pitched a project without it since.")
    + _p("None of those people are special. They just got past the artisan instinct and let the system actually run.")
    + _h2("What to do today")
    + _p("If you&rsquo;ve done the agent run by now and looked at your output folder, you&rsquo;re closer to month-one euphoria than you might realize. The next step is doing it on a <em>second</em> keyword. Then a third. Three runs in, you&rsquo;ll know whether this is real for you or not.")
    + _p("Three runs is the bar. Not one. Not ten. Three.")
    + _btn("{{base_url}}/", "Get the agent (if you haven't yet) →")
    + _btn("{{base_url}}/course/11-run-the-agent", "Walkthrough for run #2 →")
    + _p("Tomorrow is the last email in this series. I want to tell you the one thing I would have done differently if I could start over from the day I downloaded my first version of this system. It would have shaved six months off the path. Don&rsquo;t miss it.")
    + _p("&mdash; mikee")
    + _ps("<strong>P.S.</strong> &mdash; The pricing-shift section above is the most important paragraph in this whole sequence. If you&rsquo;re going to re-read one part later, re-read that one. It&rsquo;s the difference between &ldquo;I built a faster version of my old job&rdquo; and &ldquo;I built a business.&rdquo;")
)


# ═════════════════════════════════════════════════════════════════════════════
# Email 5 — URGENCY + CTA
# ═════════════════════════════════════════════════════════════════════════════

E5_TEXT = """Last email in the series.

I want to make this one count, so I'm going to drop the storytelling for a minute and tell you the thing as plainly as I can.

I've been thinking, while writing these emails, about what I'd do if I could go back to the version of me who was three weeks into manually reading Reddit threads and just starting to suspect that the way I was working was wrong.

What would I do, knowing what I know now, to get from "suspect" to "running a real system" as fast as possible?

I would do three things, in this order, this week.

ONE: I'd run the agent today on a keyword I actually care about.

Not a test keyword. Not "let me see what it does on something random." A keyword that maps directly to a deliverable I either owe a client, owe my own business, or owe to a project I've been procrastinating on.

The reason this matters: an agent run on a real keyword forces you to confront the output as work product, not as a demo. You'll see things you didn't see in the example bundle. You'll notice gaps. You'll have opinions. That's the start of supervisor brain.

A demo run teaches you the format. A real run teaches you the work.

→ {{base_url}}/

TWO: I'd read three specific lessons in the course, in this order, before I touched anything else.

Lesson 2 — the keyword formula. Most of the people who run the agent and aren't impressed picked the wrong keyword. Spend ten minutes here and your first real run improves more than from a week of prompt-tuning.

Lesson 5 — the SEO content suite. This is where the supervisor's eye gets trained. You'll learn what "good output" actually looks like across the five on-page blocks. After this you can review the agent's output in under five minutes per asset.

Lesson 12 — making it pay. The boring monetization math. If you skip this, you're going to build a working system and forget to charge accordingly. Read it before your second client conversation, not after.

→ {{base_url}}/course/

Three lessons. Maybe twenty minutes of reading. The leverage in those twenty minutes is genuinely the largest in the whole course.

THREE: I'd schedule one 25-minute conversation with someone further along the path.

Not a sales call. A conversation. Specifically with the goal of having someone who's two steps ahead look at your specific situation and tell you the one thing you're about to spend a month figuring out the hard way.

I do these for free a few times a week. I'm not the only person on the planet who does. If I'm not available — find someone in the community who is.

The reason this one matters more than it sounds: every single person I know who got to "running a real system" had at least one short, high-density conversation in the first month that saved them weeks of wrong direction. The cost of skipping it is paid in your own time, and your time is the most expensive thing on the table right now.

That's it. Run. Read. Talk.

Now — about why I'm telling you all this right now, this week, and not next quarter:

The AI shift is not a future event. It happened. It's still happening. AI Overview started taking the top of the SERP for buyer-intent queries last year. ChatGPT is now used by hundreds of millions of people as their primary search interface. Reddit signed deals to keep feeding the training set. The companies building on top of all this are moving faster than any cycle I've watched in twenty years of being on the internet.

Most people are going to look up in twelve months and realize their business is structurally behind. Their content reads like brochure copy. Their SEO is built for a search engine that doesn't exist anymore. Their hourly model is competing with people who built systems.

You — sitting here, reading email five of a sequence, with an agent zip already on your desktop — are not in that group. You're early. The agent in your downloads folder is, today, six to twelve months ahead of where most operators in your space will be when they finally pay attention.

That window closes. Not dramatically — there's no countdown timer here. The window closes quietly. By the time the average operator catches up, the people who started early will have a year of compounding optimizations on their workers, a year of refined prompts, a year of pricing power.

The one regret I have from my own journey is that I treated the early window like I had unlimited time in it. I didn't. Nobody does. The compounding starts the day you take the first real action.

So today is the day. Not because of urgency theater. Because today is the day every "today is the day" eventually has to be.

Run. Read. Talk.

→ {{base_url}}/

→ {{base_url}}/course/

I'm not going anywhere. The next emails after this one are less structured — I'll send you something every week or two as I build new pieces, find new patterns, or hear stories from people who took this further than I have. You can unsubscribe with one click any time. You won't hurt my feelings.

But if you only do one thing as a result of these five emails, do the first run. Today. The whole rest of the path opens up from that one decision.

Thanks for reading the series. I'll see you on the other side.

— mikee

P.S. — If you got value from these five emails, the kindest thing you can do is forward the first one to one person in your life who would also benefit. Not as marketing. As a favor to them. There is no "share this post" link on this email on purpose — I'd rather have you forward it manually to the one specific person you have in mind right now. You know who that person is.
"""

E5_HTML = (
    _p("Last email in the series.")
    + _p("I want to make this one count, so I&rsquo;m going to drop the storytelling for a minute and tell you the thing as plainly as I can.")
    + _p("I&rsquo;ve been thinking, while writing these emails, about what I&rsquo;d do if I could go back to the version of me who was three weeks into manually reading Reddit threads and just starting to suspect that the way I was working was wrong.")
    + _p("What would I do, knowing what I know now, to get from &ldquo;suspect&rdquo; to &ldquo;running a real system&rdquo; as fast as possible?")
    + _p("I would do three things, in this order, this week.")
    + _h2("One: run the agent today on a keyword I actually care about")
    + _p("Not a test keyword. Not &ldquo;let me see what it does on something random.&rdquo; A keyword that maps directly to a deliverable I either owe a client, owe my own business, or owe to a project I&rsquo;ve been procrastinating on.")
    + _p("The reason this matters: an agent run on a real keyword forces you to confront the output as work product, not as a demo. You&rsquo;ll see things you didn&rsquo;t see in the example bundle. You&rsquo;ll notice gaps. You&rsquo;ll have opinions. <em>That&rsquo;s the start of supervisor brain.</em>")
    + _p("A demo run teaches you the format. A real run teaches you the work.")
    + _btn("{{base_url}}/", "Open the agent →")
    + _h2("Two: read three specific lessons, in this order")
    + _p("Lesson 2 &mdash; the keyword formula. Most of the people who run the agent and aren&rsquo;t impressed picked the wrong keyword. Ten minutes here improves your first run more than a week of prompt-tuning.")
    + _p("Lesson 5 &mdash; the SEO content suite. This is where the supervisor&rsquo;s eye gets trained.")
    + _p("Lesson 12 &mdash; making it pay. The boring monetization math. Read it before your second client conversation, not after.")
    + _btn("{{base_url}}/course/", "Open the course →")
    + _p("Three lessons. Maybe twenty minutes of reading. The leverage in those twenty minutes is genuinely the largest in the whole course.")
    + _h2("Three: have one 25-minute conversation with someone further along")
    + _p("Not a sales call. A conversation. Specifically with the goal of having someone who&rsquo;s two steps ahead look at your situation and tell you the <em>one</em> thing you&rsquo;re about to spend a month figuring out the hard way.")
    + _p("I do these for free a few times a week. I&rsquo;m not the only person on the planet who does. If I&rsquo;m not available, find someone in the community who is.")
    + _p("Every single person I know who got to &ldquo;running a real system&rdquo; had at least one short, high-density conversation in the first month that saved them weeks of wrong direction. The cost of skipping it is paid in your own time.")
    + _p("&mdash;")
    + _p("That&rsquo;s it. <strong>Run. Read. Talk.</strong>")
    + _h2("Why now, and not next quarter")
    + _p("The AI shift is not a future event. It happened. It&rsquo;s still happening. AI Overview started taking the top of the SERP for buyer-intent queries last year. ChatGPT is now used by hundreds of millions of people as their primary search interface. Reddit signed deals to keep feeding the training set.")
    + _p("Most people are going to look up in twelve months and realize their business is structurally behind. Their content reads like brochure copy. Their SEO is built for a search engine that doesn&rsquo;t exist anymore. Their hourly model is competing with people who built systems.")
    + _p("You &mdash; sitting here, reading email five of a sequence, with an agent zip already on your desktop &mdash; are <em>not</em> in that group. You&rsquo;re early.")
    + _p("That window closes. Not dramatically &mdash; there&rsquo;s no countdown timer here. The window closes quietly. By the time the average operator catches up, the people who started early will have a year of compounding optimizations on their workers, a year of refined prompts, a year of pricing power.")
    + _p("The one regret I have from my own journey is that I treated the early window like I had unlimited time in it. I didn&rsquo;t. Nobody does. The compounding starts the day you take the first real action.")
    + _p("So today is the day. Not because of urgency theater. Because today is the day every &ldquo;today is the day&rdquo; eventually has to be.")
    + _p("<strong>Run. Read. Talk.</strong>")
    + _btn("{{base_url}}/", "Run →")
    + _btn("{{base_url}}/course/", "Read →")
    + _p("I&rsquo;m not going anywhere. The next emails after this one are less structured &mdash; I&rsquo;ll send you something every week or two as I build new pieces, find new patterns, or hear stories from people who took this further than I have. You can unsubscribe with one click any time. You won&rsquo;t hurt my feelings.")
    + _p("But if you only do one thing as a result of these five emails, do the first run. Today. The whole rest of the path opens up from that one decision.")
    + _p("Thanks for reading the series. I&rsquo;ll see you on the other side.")
    + _p("&mdash; mikee")
    + _ps("<strong>P.S.</strong> &mdash; If you got value from these five emails, the kindest thing you can do is forward the first one to one person in your life who would also benefit. Not as marketing. As a favor to them. There is no &ldquo;share this post&rdquo; link on this email on purpose &mdash; I&rsquo;d rather have you forward it manually to the one specific person you have in mind right now. You know who that person is.")
)


SEQUENCE: Sequence[Email] = (
    Email(
        n=1, delay_hours=0,
        subject="I burned 3 weeks doing what an agent now does in 10 minutes",
        preview="A small confession before we go any further.",
        text=E1_TEXT, html=_wrap_html("A small confession before we go any further.", E1_HTML),
    ),
    Email(
        n=2, delay_hours=24,
        subject="The night I almost burned the whole thing down",
        preview="Honestly should've gone to bed. Tried to be a hero instead.",
        text=E2_TEXT, html=_wrap_html("Honestly should've gone to bed. Tried to be a hero instead.", E2_HTML),
    ),
    Email(
        n=3, delay_hours=72,
        subject="The day I stopped thinking of AI as a tool",
        preview="It turns out I'd been holding a hammer like it was a paintbrush.",
        text=E3_TEXT, html=_wrap_html("It turns out I'd been holding a hammer like it was a paintbrush.", E3_HTML),
    ),
    Email(
        n=4, delay_hours=144,
        subject="What 90 days of letting the system work actually feels like",
        preview="There's a part of this nobody warns you about.",
        text=E4_TEXT, html=_wrap_html("There's a part of this nobody warns you about.", E4_HTML),
    ),
    Email(
        n=5, delay_hours=216,
        subject="If I had to start over, here's what I'd do this week",
        preview="The 6-month head start I'd give my past self.",
        text=E5_TEXT, html=_wrap_html("The 6-month head start I'd give my past self.", E5_HTML),
    ),
)


def render(email: Email, *, base_url: str, unsubscribe_url: str) -> dict:
    """Substitute the two template variables in subject/text/html."""
    def sub(s: str) -> str:
        return s.replace("{{base_url}}", base_url).replace("{{unsubscribe_url}}", unsubscribe_url)
    return {
        "subject": sub(email.subject),
        "text":    sub(email.text),
        "html":    sub(email.html),
    }
