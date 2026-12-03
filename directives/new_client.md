# New client (or prospect)

**Goal:** every client or prospect gets one folder, made the same way, with a STATUS.md that
always says where things stand.

**When:** "New client: [name]", a new inquiry that looks real, or before the first call.

## Steps
1. Check if the folder already exists: look in `clients/` for the name (and similar spellings).
   If it exists, use it. Do not make a second one.
2. Make the folder: `python3 execution/new_folder.py client "<Company name>"`.
   It copies `clients/_TEMPLATE/` to `clients/<slug>/` and refuses to overwrite.
3. Fill in what you know (from the email, DM or call): `NOTES.md` (contact, source, what they want
   in their words) and `STATUS.md` (stage, owner, next step).
4. Make sure the lead is in the tracker (Supabase `t8p-pipeline`, table `leads`). Ask before adding.
5. Save any document they sent into `files/` with a dated name.
6. Save a memory: "As of YYYY-MM-DD: new client <name>, source <x>, stage <y>, folder clients/<slug>/".
7. Tell David/Isa the folder path and the next step.

## Folder layout
- `STATUS.md`: stage, open items, decisions, next step (always current)
- `NOTES.md`: who they are, what they want, timeline, production details
- `calls/`: one file per call (Fathom summary + decisions)
- `deliverables/`: treatments, close plans, crew briefs (links for big files)
- `files/`: documents they gave us

## Lessons learned
