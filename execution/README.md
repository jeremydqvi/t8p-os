# Execution scripts

Small Python scripts (no installs needed, standard library only; Token Savior is the one tool installed, into `.venv/`) for the parts that must come out the same every time.
Claude runs these for you. Check here before writing a new script.

| Script | What it does | Run |
|---|---|---|
| check_setup.py | Checks the iMac setup, prints OK / MISSING with a fix | `python3 execution/check_setup.py` |
| schema.sql | Creates the `leads` and `touches` tables in the t8p-pipeline Supabase project | Claude applies it once (directives/tracker.md) |
| clean_leads_csv.py | Cleans an Apollo CSV: maps columns, removes duplicates, generic inboxes, unverified emails, people already in the tracker | `python3 execution/clean_leads_csv.py .tmp/apollo.csv --verified-only` |
| pipeline_report.py | Weekly report from the tracker, saved in reports/ | `python3 execution/pipeline_report.py` |
| install_tools.sh | Installs the power tools: Token Savior (pinned) in `.venv/`, checks Impeccable and Node, adds the commit safety check, connects Token Savior to Claude. Safe to re-run. `--dry-run` only prints the Claude command | `bash execution/install_tools.sh` |
| git_checkpoint.py | The only way to back up: stages, refuses secrets / `.env` / files over 5 MB, commits, pushes, checks GitHub has the same SHA, logs to `logs/SOURCE_CONTROL_LOG.md` | `python3 execution/git_checkpoint.py -m "Friday backup"` |
| install_git_hooks.sh | Runs the same safety check before every `git commit` | `bash execution/install_git_hooks.sh` |
| new_folder.py | New client or project folder from the template (never overwrites) | `python3 execution/new_folder.py client "Acme Beauty"` |

Test data lives in `tests/`. Try: `python3 execution/pipeline_report.py --csv execution/tests/leads_sample.csv --today 2026-12-02 --out-dir .tmp`
