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
  DECISIONS.md         Open questions for David and Isa (A/B/C + a recommendation)
  .mcp.json            Connections: Supabase, Apify, Apollo, Fathom, Context7, Playwright
  .env.example         Copy to .env and fill in (never uploaded)
  directives/          Plain-English instructions, one per job
  execution/           Small Python scripts for the repeatable parts (+ tests), installers, safe backup
  .claude/skills/      Shortcuts: "Run the morning inbox", "Wrap up", "Run the weekly review", ...
  .claude/skills/impeccable/  Design review and polish skill (Apache 2.0)
  .claude/hooks/       Automatic checks: warns at 100K / 130K / 150K conversation size
  .claude/settings.json  Turns the hooks on
  clients/_TEMPLATE/   Copied for each client: STATUS.md, NOTES.md, calls/, deliverables/, files/
  projects/_TEMPLATE/  Copied for each internal project: STATUS.md, notes/, files/
  conversations/       One summary per working session (written at "wrap up")
  logs/                Automatic logs (every backup)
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
6. Conversations stop at 150K tokens: wrap up, then `/clear`. Nothing open lives only in the chat.
7. Back up only with `python3 execution/git_checkpoint.py` (checks for secrets first).
8. Ask before any spend over $10 (Apify: over $2), and before installing any tool or MCP server.

## Power tools (installed with `bash execution/install_tools.sh`)
| Tool | What it does | Version (pinned) | Source |
|---|---|---|---|
| Token Savior | Claude's long-term memory (MCP server, runs from `.venv/`) | `token-savior-recall[mcp]==3.0.0` (+ `mcp==1.27.0`) | pypi.org/project/token-savior-recall, github.com/Mibayy/token-savior |
| Impeccable | Design review and polish skill | skill 4.3.1 (tag `skill-v4.3.1`), engine 0.1.5 | github.com/pbakaus/impeccable (Apache 2.0, copied into `.claude/skills/impeccable/`) |
| Context7 | Current docs for any tool | remote server `https://mcp.context7.com/mcp` | github.com/upstash/context7 |
| Playwright | Real-browser testing (needs Node.js 20+) | `@playwright/mcp@0.0.86` | npmjs.com/package/@playwright/mcp |

Never change a version to "latest". To update a tool: read its changes, change the exact version, test, then back up.

## What you need (about $150-250/month total)
Claude Max ($100/mo), Google Workspace, Supabase (free to start), Apify (free plan has $5/mo usage), Apollo (free to start, work email required),
Fathom (free plan works), Calendly, Stripe, Saturation, GitHub. You do not need PandaDoc, Attio or Zapier.

Built by Transparency Solutions.
