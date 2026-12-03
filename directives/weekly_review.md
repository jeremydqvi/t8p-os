# Weekly review

**Goal:** once a week, look at everything we said we would do and have not done, so the
to-do list cannot quietly grow. About 20 minutes, David and Isa together.

**When:** every Monday, right after the Monday report. Say: "Run the weekly review."

## Steps
1. **Collect every open item** (read each file once):
   - every `clients/*/STATUS.md` and `projects/*/STATUS.md`: unticked lines under **Open items**,
   - `DECISIONS.md`: everything under **Open**,
   - `conversations/*.md` with `Status: OPEN`,
   - Token Savior: `memory_search("open")` and `memory_search("T8P RULES")` for standing reminders.
2. **Show one list**, grouped by client/project, oldest first. Each line: what, owner, how old.
3. **Go through it one item at a time.** For each one, David or Isa picks:
   - **Done**: it is finished. Tick it.
   - **Doing**: someone owns it this week. Write the owner and the day.
   - **Dated**: it has a real date later. Write the date.
   - **Dead**: we drop it. Write one line why.
   No item stays without one of these four.
4. **Write it back:** update each `STATUS.md` (and its `As of` date), move answered decisions out of
   `DECISIONS.md` (the answer goes into the folder STATUS.md), set finished conversation files to DONE.
5. **Save** a memory: "As of YYYY-MM-DD: weekly review done. X done, Y doing, Z dated, W dead."
6. **Back up:** `python3 execution/git_checkpoint.py -m "Weekly review YYYY-MM-DD"`.
7. **Show the result:** the "Doing this week" list, with owners.

## Watch out
- Do not decide for them. Recommend, then let David or Isa choose.
- Old items (more than 3 weeks) get a recommendation of Dated or Dead.

## Lessons learned
