# Directives

One file per job. Each one says: goal, when to run it, inputs, steps, what "done" looks like, and what can go wrong.
Claude reads the directive before doing the job. When something goes wrong, Claude fixes it and writes the lesson here.

| Directive | Run it by saying | Skill |
|---|---|---|
| business_brain.md | "Run the business brain interview." | business-brain |
| tracker.md | "Set up the lead tracker." | (none, one time) |
| setup_check.md | "Run the setup check." | setup-check |
| morning_inbox.md | "Run the morning inbox." | morning-inbox |
| find_leads.md | "Find 40 [title] at [type of company] in [city]." | find-leads |
| outreach.md | "Run today's outreach." | outreach |
| call_prep.md | "Prep me for my call with [name] at [company]." | call-prep |
| after_discovery.md | "I just finished the discovery call with [company]." | after-discovery |
| close_call.md | "Help me run the close call with [company]." | (read before close calls) |
| delivery.md | "[Client] got their final files." | delivery |
| monday_report.md | "Run the Monday report." | monday-report |
| margin_check.md | "Check the margin on [project]." | (after every job) |
| new_client.md | "New client: [name]." | new-client |
| wrap_up.md | "Wrap up." / "Save this conversation." | wrap-up |
| weekly_review.md | "Run the weekly review." (Mondays) | weekly-review |
| source_control.md | "Save and back up everything to GitHub." (Fridays) | (uses execution/git_checkpoint.py) |
