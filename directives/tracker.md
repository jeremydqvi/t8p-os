# Lead tracker setup

**Goal:** one table with every lead from every source.
**Where:** a NEW Supabase project called `t8p-pipeline`. Never the client portal project.

## Steps (one time)
1. Use the Supabase connector. List projects. Confirm with the user which one is the portal and do not touch it.
2. Ask: "OK to create a new free project called t8p-pipeline?" If yes, create it (region: East US).
   Free plan allows 2 active projects. If they already have 2, stop and tell them.
3. Run `execution/schema.sql` in the new project (apply it as a migration). It creates `leads` and `touches`.
4. Walk the user through getting the project URL and secret key:
   Supabase dashboard > t8p-pipeline > Project Settings > API Keys. Tell them to copy `.env.example` to a new file `.env`
   and paste the values into SUPABASE_URL and SUPABASE_SECRET_KEY. Never ask them to paste the key into chat.
5. Run `python3 execution/check_setup.py`. Fix anything MISSING.
6. Backfill: search Gmail for business inquiries and outreach replies from the last 90 days. Show the list first.
   After the user says OK, add each as a lead (right source and stage, one-line note).

## Daily use (no skill needed, just ask)
| User says | You do |
|---|---|
| "Add [person] from this email to the tracker" | Insert a lead. source + stage from context. Log a touch. |
| "Move [person] to discovery, call Thursday 2pm" | Update stage, next_step, next_step_date. |
| "Who haven't we touched in 7 days?" | Leads not in won/lost/not_a_fit/delivered with last_touch older than 7 days. |
| "What's the pipeline worth?" | Sum est_value by stage. |

## Stages (use exactly these)
new, contacted, replied, qualified, discovery, won, lost, not_a_fit, in_production, delivered

## Sources (use exactly these)
inbound, instagram, apollo, apify, referral, other

## Watch out
- Always check for an existing lead by email before inserting (no duplicates).
- When a lead becomes won, set won_at to today.
- Supabase free projects pause after 1 week with no activity. Daily use keeps it awake. If paused, the user restores it in the dashboard.
