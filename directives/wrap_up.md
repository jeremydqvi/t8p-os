# Wrap up (exit handoff)

**Goal:** when a working session ends, nothing open exists only in the chat. The next conversation
(or the other person) can pick up from the files alone.

**When:** David or Isa say "wrap up", "save this conversation", "I'm closing this out", "I'm done for
today", or before `/clear` after real work. Also when the conversation reaches 150K tokens.

## Steps
1. **List what is open.** Go through the conversation: unfinished tasks, promises made to a client,
   drafts not yet sent, questions not yet answered, things that broke.
2. **Client or project folder.** For each client or project we worked on, update its `STATUS.md`:
   - change the `As of` date to today,
   - add or tick items under **Open items** (each with an owner and a date),
   - add what was decided under **Decisions**,
   - write the **Next step**.
   If the folder does not exist yet, make it first (`python3 execution/new_folder.py client "<name>"`).
3. **Decisions.** Any question only David or Isa can answer goes into `DECISIONS.md` under **Open**,
   with A/B/C options and a recommendation.
4. **Memory.** Save to Token Savior (`memory_save`), one memory per topic, each starting with
   "As of YYYY-MM-DD:". Use the client or project name in `project` and `tags`.
5. **Conversation file.** Write `conversations/YYYY-MM-DD_<short-topic>.md` using the format in
   `conversations/README.md`. Status OPEN if anything is still open, else DONE.
6. **Back up** if files changed: `python3 execution/git_checkpoint.py -m "Wrap up: <topic>"`.
7. **Say where everything went** in a short list, for example:
   - `clients/acme-beauty/STATUS.md`: 2 open items, next step Friday
   - `DECISIONS.md`: D4 rush fee for Acme
   - Token Savior: 2 memories saved
   - `conversations/2026-12-02_acme-discovery.md`
   - Backed up to GitHub
   Then say: "You can type /clear now."

## Watch out
- Do not write a vague summary ("we worked on Acme"). Write what is open, who owns it, by when.
- Never pre-tick an item that is not really done.
- If the backup says STOPPED, explain why in plain words and fix it before saying "done".

## Lessons learned
