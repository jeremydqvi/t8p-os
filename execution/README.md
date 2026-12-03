# Execution scripts

Small Python scripts (no installs needed, standard library only) for the parts that must come out the same every time.
Claude runs these for you. Check here before writing a new script.

| Script | What it does | Run |
|---|---|---|
| check_setup.py | Checks the iMac setup, prints OK / MISSING with a fix | `python3 execution/check_setup.py` |
| schema.sql | Creates the `leads` and `touches` tables in the t8p-pipeline Supabase project | Claude applies it once (directives/tracker.md) |
| clean_leads_csv.py | Cleans an Apollo CSV: maps columns, removes duplicates, generic inboxes, unverified emails, people already in the tracker | `python3 execution/clean_leads_csv.py .tmp/apollo.csv --verified-only` |
| pipeline_report.py | Weekly report from the tracker, saved in reports/ | `python3 execution/pipeline_report.py` |

Test data lives in `tests/`. Try: `python3 execution/pipeline_report.py --csv execution/tests/leads_sample.csv --today 2026-12-02 --out-dir .tmp`
