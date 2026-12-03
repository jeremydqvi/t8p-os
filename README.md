# T8P OS

The starter workspace for **T8P Studios**: run the whole sales pipeline (find leads, answer inquiries,
prepare calls, close, deliver) from one iMac with **Claude Code** inside the **Antigravity** editor.
Same setup Transparency runs on.

> **This is a template.** Do not put business information in this public repo.
> Click **Use this template > Create a new repository**, choose **Private**, and work in your own copy.

## Start here
- **Isa:** open **[SETUP_FOR_ISA.md](SETUP_FOR_ISA.md)** and follow it step by step (about 1 hour).
- **Everyone:** daily prompts are in **[PROMPTS.md](PROMPTS.md)**.

## What is inside

```
T8P-OS/
  CLAUDE.md            Rules + Business Brain (Claude reads it every time). Copied to AGENTS.md and GEMINI.md
  SETUP_FOR_ISA.md     Complete setup guide, step by step
  PROMPTS.md           Copy-paste prompt library
  .mcp.json            Connections: Supabase, Apify, Apollo, Fathom (you log in once with /mcp)
  .env.example         Copy to .env and fill in (never uploaded)
  directives/          Plain-English instructions, one per job
  execution/           Small Python scripts for the repeatable parts (+ tests)
  .claude/skills/      Shortcuts: "Run the morning inbox", "Run the Monday report", ...
  clients/_TEMPLATE/   Copy for each new client or prospect
  references/          Intro pack, voice examples, case studies
  reports/             Monday reports
```

## How it works (3 layers)
1. **Directives** say what to do, in plain English.
2. **Claude** reads them, makes decisions, runs the steps, and asks before anything risky.
3. **Scripts** do the repeatable parts the same way every time.

When something goes wrong: Claude fixes it, tests it, and **writes the lesson into the directive**. The system gets better every week.

## The pipeline
| Stage | Tool | Run it |
|---|---|---|
| 1 Find | Apollo + Apify | `Find 40 [title] at [companies] in [city].` |
| 2 Reach | Outreach mailbox (Gmail) | `Run today's outreach.` |
| 3 Reply | Gmail | `Run the morning inbox.` |
| 4 Discovery | Calendly + Fathom | `Prep me for my call with [name].` / `I just finished the discovery call with [company].` |
| 5 Close | Client portal (agreement + Stripe deposit) | directives/close_call.md |
| 6 Produce | Saturation | `Check the margin on [project].` |
| 7 Deliver | Portal + Gmail | `[Client] got their final files.` |

Every lead lives in one tracker (Supabase project `t8p-pipeline`, created in setup).

## Rules
1. Drafts only. A human presses send.
2. No prices in writing before the discovery call.
3. Cold email only from the outreach mailbox, max 50 per day, after warm-up.
4. Show the cost before any Apollo or Apify run.
5. Keys live in `.env`. Your copy of this repo stays **Private**.

## What you need (about $150-250/month total)
Claude Max ($100/mo), Google Workspace, Supabase (free to start), Apify (free plan has $5/mo usage), Apollo (free to start, work email required),
Fathom (free plan works), Calendly, Stripe, Saturation, GitHub. You do not need PandaDoc, Attio or Zapier.

Built by Transparency Solutions.
