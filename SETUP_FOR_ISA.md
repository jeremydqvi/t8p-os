# Setup Guide for Isa

Hi Isa. This guide sets up the T8P system on the iMac, one step at a time.

- **Time:** about 1 hour the first time.
- **You do not need to know code.** You only click, copy and paste.
- **Do the steps in order.** Do not skip a step.
- Each step says **what you should see**. If you do not see it, look at **"If it does not work"**.
- **You can talk to Claude in your own language.** Once Claude is installed (Part 2), you can write
  for example: *"Explícame este paso en español"* or *"Spiegamelo in italiano"*. Claude will answer in that language.

---

## Before you start: what you need

Have these ready. Write the passwords somewhere safe (not in email).

| # | What | Why |
|---|---|---|
| 1 | The iMac, connected to the internet | The system lives here |
| 2 | The Claude login (the account with the **Max** plan) | Claude does the work |
| 3 | The T8P **Google** login (Gmail) | To read emails and write drafts |
| 4 | The T8P **GitHub** login | To save and back up the folder |
| 5 | The **Supabase** login | The lead tracker |
| 6 | The **Apollo** login (must use a work email like isa@ or david@) | To find contacts |
| 7 | The **Apify** login | To find lists of companies |
| 8 | The **Fathom** login | To read call notes |

---

## Part 1: Install the editor (Antigravity)

The "editor" is the app where you work. Files are on the left, Claude is in a panel, and a terminal is at the bottom.

1. Open Safari or Chrome.
2. Go to **antigravity.google/download**
3. Click the download for **macOS**. If it asks "Apple Silicon or Intel", choose the one that matches the iMac
   (Apple menu  > About This Mac. "Chip: Apple M..." = Apple Silicon. "Processor: Intel" = Intel).
4. Open the downloaded file. Drag **Antigravity** into the **Applications** folder.
5. Open **Applications** and double-click **Antigravity**. If the Mac asks "Are you sure you want to open it?", click **Open**.
6. Sign in with the T8P Google account when it asks.

**What you should see:** a dark window with a welcome screen.

**If it does not work:** the iMac needs macOS 12 or newer (Apple menu > About This Mac). If it is older, tell David.

> Prefer Cursor? Go to **cursor.com**, download, install. Every step below is the same in Cursor.

---

## Part 2: Add Claude to the editor

1. In Antigravity, press **Cmd + Shift + X** (hold Cmd and Shift, then press X). The **Extensions** panel opens on the left.
2. In the search box, type: **Claude Code**
3. Find the one made by **Anthropic**. Click **Install**.
4. A small Claude icon appears (on the left bar or top right). Click it. A Claude panel opens.
5. Click **Sign in**. Choose **Claude account** (NOT "API key").
6. A browser window opens. Log in with the Claude Max account. Click **Authorize** / **Allow**.
7. Go back to Antigravity.

**What you should see:** a chat box in the Claude panel.

**Test:** type `Hello, are you working?` and press Enter. Claude answers.

**If it does not work:**
- Cannot find the Claude icon? Press **Cmd + Shift + P**, type **Claude**, and choose "Open in New Tab" or similar.
- It asks for an "API key"? Do not use one. Choose the Claude account (subscription) option.

---

## Part 3: Install the Claude command (one time)

You need this to connect the apps. You only do it once.

1. In Antigravity, open the terminal: press **Ctrl + `** (Control and the key above Tab, left of the number 1).
   A panel opens at the bottom.
2. Copy this line exactly. Paste it in the terminal. Press **Enter**:

   ```
   curl -fsSL https://claude.ai/install.sh | bash
   ```

3. Wait until it finishes (about 1 minute).
4. Close the terminal panel and open it again (**Ctrl + `** two times).
5. Copy, paste, press **Enter**:

   ```
   claude --version
   ```

**What you should see:** a version number, for example `2.1.122 (Claude Code)`.

**If it does not work:**
- "command not found": close Antigravity completely (Cmd + Q), open it again, try step 5 again.
- Still not working: ask Claude in the panel: *"I installed Claude Code but `claude --version` says command not found. Help me step by step."*
- **Never type** `ANTHROPIC_API_KEY` anywhere. That changes billing from your plan to pay-per-use.

---

## Part 4: Get the T8P folder

This folder has all the instructions Claude needs. You make your own **private** copy.

### 4a. Make your private copy on GitHub
1. In the browser, log in to **github.com** with the T8P account.
2. Go to the link Jeremy sent you (the `t8p-os` page).
3. Click the green button **Use this template** > **Create a new repository**.
4. Fill in:
   - **Owner:** the T8P account
   - **Repository name:** `t8p-os`
   - Choose **Private** (very important: your business information will go here)
5. Click **Create repository**.
6. On the new page, click the green **Code** button. Copy the link that starts with `https://`.

### 4b. Open it on the iMac
1. In Antigravity, press **Cmd + Shift + P**. A search box opens at the top.
2. Type **Git: Clone** and press Enter.
3. Paste the link you copied. Press Enter.
4. If it asks you to sign in to GitHub, click **Allow** and log in in the browser.
5. It asks where to save. Choose your **home folder** (the house icon, your name). Click **Select**.
6. It asks "Open the cloned repository?". Click **Open**.

**What you should see:** on the left, folders called `directives`, `execution`, `clients`, and files like `CLAUDE.md` and `SETUP_FOR_ISA.md`.

**If it does not work:**
- The Mac says "git requires command line developer tools": click **Install**, wait (5 to 15 minutes), then try again.
- Ask Claude: *"Help me clone my GitHub repository t8p-os into my home folder, step by step."*

From now on, Antigravity opens this folder every time.

---

## Part 5: Install the power tools (memory, design, safety checks)

This adds Claude's long-term memory (**Token Savior**), checks the design tool (**Impeccable**),
and adds a safety check that stops passwords from being uploaded to GitHub. About 5 minutes.

1. In Antigravity, open the terminal: press **Ctrl + `**.
2. Copy, paste, press **Enter**:

   ```
   bash execution/install_tools.sh
   ```

3. Wait until it says **Done.** Every line should start with **OK**. A **WARNING** about Node.js is
   fine for now (see "If it does not work").
4. In the Claude panel, type `/clear` and press Enter.
5. If Claude asks to **trust this folder**, to **approve hooks**, or to **approve MCP servers**, click
   **Yes** / **Trust** / **Approve**. (Hooks are the small automatic checks in `.claude/hooks/`.
   They warn you when a conversation gets too long.)
6. Type `/mcp` and press Enter. Look for **token-savior**. It should say **connected**.
7. Test the memory. Paste in the Claude panel:
   ```
   Search memory for T8P RULES
   ```
   The first time, Claude finds nothing. That is normal: the memory is empty.
8. Save your first memory. Paste (change the date to today):
   ```
   Save to memory: As of 2026-12-02: T8P RULES. Drafts only, a human presses send. No prices in writing before the discovery call. Wrap up at the end of every session. Back up every Friday. Weekly review every Monday.
   ```
9. Test again: `Search memory for T8P RULES`. Claude now finds it.

**What you should see:** in step 3, lines like `OK  token-savior-recall 3.0.0 installed`. In step 9, Claude shows the memory you saved.

**If it does not work:**
- "Token Savior needs Python 3.11 or newer": go to **python.org/downloads/macos**, download the latest
  **macOS 64-bit universal2 installer**, open it, click **Continue** until it is done. Close and reopen the terminal. Run step 2 again.
- WARNING "Node.js is not installed": go to **nodejs.org/en/download**, download the **macOS Installer (.pkg)**
  for the **LTS** version, open it, click **Continue** until it is done. Only the browser-testing tool (Playwright) needs it.
- "The claude command was not found": do Part 3 again, then run step 2 again.
- token-savior is not "connected" in `/mcp`: close Antigravity completely (Cmd + Q), open it again, check `/mcp` again.
- You can run `bash execution/install_tools.sh` again at any time. It is safe.

---

## Part 6: Connect Google (Gmail, Calendar, Drive)

1. In the browser, go to **claude.ai** and log in with the Claude Max account.
2. Click your name or icon (bottom left) > **Settings** > **Connectors**.
3. Find **Gmail**. Click **Connect**. Log in with the **T8P Google account**. Click **Allow**.
4. Do the same for **Google Calendar** and **Google Drive**.
5. Go back to Antigravity. In the Claude panel, type `/clear` and press Enter.

**Test:** in the Claude panel, paste:
```
Show me the last 5 emails in my inbox. Only list who sent them and the subject. Do not reply to anything.
```
**What you should see:** a list of 5 emails.

**If it does not work:** type `/mcp` in the Claude panel. Look for Gmail. If it says "needs authentication", click it and log in again.

---

## Part 7: Connect Supabase, Apify, Apollo and Fathom

The T8P folder already knows 6 apps (file `.mcp.json`). You only need to log in to these 4.
**Context7** (docs) and **playwright** (browser testing) need no login.

1. In the Claude panel, type `/clear` and press Enter.
2. Claude may ask: "Approve MCP servers from .mcp.json?" Click **Approve** / **Yes** for all.
3. Type `/mcp` and press Enter. You see a list: supabase, apify, apollo, fathom, context7, playwright, token-savior.
4. Click **supabase** > **Authenticate**. A browser opens. Log in. Click **Allow** / **Authorize**.
5. Go back to Antigravity. Do the same for **apify**, then **apollo**, then **fathom**.

**What you should see:** each one says **connected**.

**Test:** paste in the Claude panel:
```
Check every connection. List my Supabase projects, tell me my Apify plan, tell me if Apollo works, and show my last Fathom meeting. Read only. Do not change anything.
```

**If it does not work:**
- Apollo says it cannot search people: the Apollo account must use a **work email** (isa@ or david@). A personal Gmail account does not work.
- Something stays "failed": type `/mcp`, click it, click **Reconnect** or **Authenticate** again.
- Still not working: ask Claude *"The [name] connection is not working. Help me fix it step by step."*

---

## Part 8: Create the lead tracker

The tracker is one table with every lead. Claude builds it for you.

1. In the Claude panel, paste:
   ```
   Read directives/tracker.md and set up the lead tracker. Ask me before each change.
   ```
2. Claude will ask to create a new Supabase project called **t8p-pipeline**. Say **yes**.
   (It does NOT touch the client portal.)
3. Claude will ask you to copy two values into a file called `.env`. Follow its steps.
   Claude will tell you exactly where to click in Supabase.

**What you should see:** Claude says the tables `leads` and `touches` are ready.

---

## Part 9: Check everything

Paste in the Claude panel:
```
Run the setup check.
```
**What you should see:** a list where every line says **OK**. If a line says **MISSING**, Claude tells you how to fix it. Fix it, then run the check again.

---

## Part 10: Teach Claude about T8P (with David, about 1 hour)

This is the most important step. Do it together with David.

1. Before you start, decide together: your **minimum budget**, the **rush fee**, the **contingency %**, and **how many revisions** are included.
2. Paste in the Claude panel:
   ```
   Run the business brain interview.
   ```
3. Claude asks one question at a time. Answer by typing, or speak with Wispr Flow if it is installed.
4. At the end, Claude fills in the **BUSINESS BRAIN** part of `CLAUDE.md` and writes your intro pack.
5. Read it together. Ask Claude to change anything that is wrong.
6. Paste: `Save and back up everything to GitHub.`

---

## Part 11: Your first morning inbox

Paste in the Claude panel:
```
Run the morning inbox.
```
1. Claude reads new emails and writes replies as **drafts**. It never sends.
2. Open **Gmail** > **Drafts**.
3. Read each draft. Change anything you want. Press **Send** only when you are happy.
4. If a draft was wrong, tell Claude why. Example:
   ```
   The draft to Sarah was wrong because she is a returning client, not a new lead. Fix the instructions so this does not happen again.
   ```

You are done with setup.

---

## Every morning (about 30 minutes)

1. Open **Antigravity**. Click the **Claude** icon.
2. Type: `Run the morning inbox.` Then check Gmail Drafts and send.
3. Type: `Run today's outreach.` (Only after Jeremy says outreach is ready.) Check the drafts in the outreach mailbox and send.
4. Type: `What needs a follow-up or a call today?` Do those, or send them to David.
5. Type `/clear` before starting anything new.

## At the end of every session

Type: `Wrap up.` Claude saves every open item into the files (the client `STATUS.md`, `DECISIONS.md`,
memory and `conversations/`) and tells you where. Then type `/clear`.

If Claude says the conversation is getting long (100K or more), finish the task, then wrap up.

## Every Monday (with David, 20 minutes)

Type: `Run the Monday report.` Read it together. Do the 3 things it suggests.

Then type: `Run the weekly review.` Go through every open item together. Each one becomes
**Done**, **Doing** (who, this week), **Dated** (a real date) or **Dead** (we drop it).

## Every Friday

Type: `Save and back up everything to GitHub.`

Claude runs the safe backup (`execution/git_checkpoint.py`). It ends with **backed up**.
If it says **STOPPED**, Claude explains why (usually a password inside a file) and fixes it with you.

---

## Words you will see

| Word | What it means |
|---|---|
| Editor | The Antigravity app. Where you work. |
| Claude panel | The chat box inside Antigravity. |
| Terminal | The black box at the bottom (Ctrl + `). You almost never need it. |
| Repository / repo | Your T8P folder, saved on GitHub. |
| Directive | An instruction sheet for one job, in the `directives` folder. |
| Skill | A shortcut. "Run the morning inbox" is a skill. |
| Connector / MCP | A connection between Claude and an app (Gmail, Supabase...). |
| Draft | An email that is written but NOT sent. |
| Tracker | The table with every lead (in Supabase). |
| `.env` | A private file with passwords. Never share it. |
| `/clear` | Starts a new, clean conversation with Claude. |
| `/mcp` | Shows your app connections. |
| Token Savior | Claude's long-term memory. "Search memory for ..." / "Save to memory: ..." |
| Wrap up | End of session: Claude saves open items into files and says where. |
| STATUS.md | One file in each client or project folder that says where things stand. |
| Hook | A small automatic check (for example: "this conversation is getting long"). |
| Checkpoint | The safe backup to GitHub (`execution/git_checkpoint.py`). |
| Esc | Press it to stop Claude if it is doing the wrong thing. |

---

## If something goes wrong

| Problem | What to do |
|---|---|
| You see an error message | Copy it. Paste in Claude: *"Explain this error in simple words and help me fix it step by step: [paste]"* |
| Claude does the wrong thing | Press **Esc**. Then explain what you want. |
| Claude seems confused or slow | Type `/clear`. Start again with one clear sentence. |
| A connection stopped working | Type `/mcp`. Click it. Authenticate again. |
| Claude says you reached a limit | Wait. The Max plan resets after a few hours. Use `/clear` more often. |
| You are not sure if something is safe | Ask: *"Before you do that, tell me exactly what will change and if I can undo it."* |
| Nothing works | Text Jeremy a screenshot (Cmd + Shift + 4, then drag over the screen). |

## Safety rules (always)

1. Never press Send on a draft you did not read.
2. Never put prices in an email before the discovery call.
3. Never paste a password or key into an email, a text, or the chat. Keys go in `.env`.
4. Keep the GitHub repository **Private**.
5. Only one person runs the morning routine.
