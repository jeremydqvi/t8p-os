---
name: monday-report
description: Build the weekly pipeline report from the tracker. Use when the user says "run the Monday report" or asks how the pipeline is doing.
---

1. Read `CLAUDE.md` (rules and Business Brain). If the Business Brain still has FILL IN and this job writes client emails, stop and suggest "Run the business brain interview" first.
2. Read `directives/monday_report.md` and follow it step by step.
3. Use the scripts in `execution/` when the directive names one.
4. Never send emails. Drafts only. Ask before any change that costs money or edits a database.
5. If something goes wrong or the user corrects you: fix it, then add one line under "Lessons learned" in `directives/monday_report.md`.
