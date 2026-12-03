#!/usr/bin/env python3
"""Weekly pipeline report from the lead tracker.
Reads leads from Supabase (SUPABASE_URL + SUPABASE_SECRET_KEY in .env), or from a CSV with --csv.
Writes reports/<YYYY-MM-DD>.md and prints it.
Usage: python3 execution/pipeline_report.py            (from Supabase)
       python3 execution/pipeline_report.py --csv FILE (from a CSV export of the leads table)"""
import argparse, csv, json, os, sys, urllib.request
from collections import Counter
from datetime import date, datetime, timedelta

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OPEN_STAGES = {"new", "contacted", "replied", "qualified", "discovery"}
CLOSED = {"won", "lost", "not_a_fit", "in_production", "delivered"}
WON_LIKE = {"won", "in_production", "delivered"}

def read_env():
    env, p = {}, os.path.join(ROOT, ".env")
    if os.path.exists(p):
        for line in open(p):
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                k, v = line.split("=", 1)
                env[k.strip()] = v.strip().strip('"').strip("'")
    return env

def fetch_supabase():
    env = read_env()
    url, key = env.get("SUPABASE_URL", "").rstrip("/"), env.get("SUPABASE_SECRET_KEY", "")
    if not url or not key or "YOUR-PROJECT-REF" in url:
        sys.exit("SUPABASE_URL or SUPABASE_SECRET_KEY missing in .env. Run: python3 execution/check_setup.py")
    headers = {"apikey": key, "Accept": "application/json"}
    if key.startswith("eyJ"):  # legacy service_role JWT keys also need the Bearer header; new sb_secret_ keys must not send it
        headers["Authorization"] = f"Bearer {key}"
    rows, offset = [], 0
    while True:
        req = urllib.request.Request(f"{url}/rest/v1/leads?select=*&order=id&limit=1000&offset={offset}", headers=headers)
        with urllib.request.urlopen(req, timeout=30) as r:
            page = json.loads(r.read())
        rows += page
        if len(page) < 1000:
            return rows
        offset += 1000

def d(v):
    if not v:
        return None
    try:
        return datetime.fromisoformat(str(v).replace("Z", "+00:00")).date()
    except ValueError:
        try:
            return date.fromisoformat(str(v)[:10])
        except ValueError:
            return None

def money(x):
    return f"${x:,.0f}"

def build(rows, today):
    week_ago = today - timedelta(days=7)
    for r in rows:
        r["_created"], r["_won"], r["_touch"], r["_next"] = d(r.get("created_at")), d(r.get("won_at")), d(r.get("last_touch")), d(r.get("next_step_date"))
        try:
            r["_value"] = float(r.get("est_value") or 0)
        except ValueError:
            r["_value"] = 0.0
    new = [r for r in rows if r["_created"] and r["_created"] >= week_ago]
    won_week = [r for r in rows if r["_won"] and r["_won"] >= week_ago]
    won_all = [r for r in rows if (r.get("stage") in WON_LIKE) and r["_won"]]
    cycle = [(r["_won"] - r["_created"]).days for r in won_all if r["_created"]]
    stages = Counter(r.get("stage") or "new" for r in rows)
    pipeline_value = sum(r["_value"] for r in rows if r.get("stage") in OPEN_STAGES)
    contacted = sum(1 for r in rows if r.get("source") in ("apollo", "apify") and r.get("stage") != "new")
    replied = sum(1 for r in rows if r.get("source") in ("apollo", "apify") and r.get("stage") in {"replied", "qualified", "discovery"} | WON_LIKE)
    stuck = [r for r in rows if r.get("stage") in OPEN_STAGES and r.get("stage") != "new"
             and (not r.get("next_step") or not r["_touch"] or r["_touch"] < week_ago)]

    L = [f"# T8P pipeline report: {today.isoformat()}", "", "## This week (last 7 days)", ""]
    by_src = Counter(r.get("source") or "other" for r in new)
    L.append(f"- New leads: **{len(new)}**" + (" (" + ", ".join(f"{k} {v}" for k, v in by_src.most_common()) + ")" if new else ""))
    L.append(f"- Closes: **{len(won_week)}**, worth **{money(sum(r['_value'] for r in won_week))}**")
    L += ["", "## Pipeline now", "", "| Stage | Leads |", "|---|---|"]
    for s in ["new", "contacted", "replied", "qualified", "discovery", "won", "in_production", "delivered", "lost", "not_a_fit"]:
        if stages.get(s):
            L.append(f"| {s} | {stages[s]} |")
    L += ["", f"- Open pipeline value (estimated): **{money(pipeline_value)}**"]
    if won_all:
        L.append(f"- Average deal (all wins): **{money(sum(r['_value'] for r in won_all) / len(won_all))}**")
    if cycle:
        L.append(f"- Average days from first contact to deposit: **{sum(cycle) / len(cycle):.1f}** (goal: under 10)")
    if contacted:
        L.append(f"- Outreach reply rate (all time): **{replied}/{contacted} = {replied / contacted:.0%}**")
    L += ["", f"## Stuck ({len(stuck)}): no next step, or no touch in 7+ days", ""]
    if stuck:
        L += ["| Name | Company | Stage | Last touch | Next step |", "|---|---|---|---|---|"]
        for r in sorted(stuck, key=lambda r: r["_touch"] or date.min)[:25]:
            L.append(f"| {r.get('name') or ''} | {r.get('company') or ''} | {r.get('stage')} | {r['_touch'] or 'never'} | {r.get('next_step') or 'none'} |")
    else:
        L.append("Nothing stuck.")
    L += ["", "## 3 things to do this week", "", "(Claude fills this in after reading the report.)", ""]
    return "\n".join(L)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv")
    ap.add_argument("--today", help="YYYY-MM-DD (for testing)")
    ap.add_argument("--out-dir", default=os.path.join(ROOT, "reports"))
    a = ap.parse_args()
    today = date.fromisoformat(a.today) if a.today else date.today()
    if a.csv:
        with open(a.csv, newline="", encoding="utf-8-sig") as f:
            rows = list(csv.DictReader(f))
    else:
        rows = fetch_supabase()
    md = build(rows, today)
    os.makedirs(a.out_dir, exist_ok=True)
    path = os.path.join(a.out_dir, f"{today.isoformat()}.md")
    open(path, "w").write(md)
    print(md)
    print(f"\nSaved: {path}")

if __name__ == "__main__":
    main()
