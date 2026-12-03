#!/usr/bin/env python3
"""Clean an Apollo (or any) contacts CSV into tracker-ready rows.
- Maps common Apollo column names to tracker columns
- Removes rows with no email (unless --keep-no-email) and generic inboxes (info@, hello@ ...)
- Removes duplicates by email, and anyone already in --existing (a CSV with an email column)
- --verified-only keeps rows whose Email Status is Verified (when that column exists)
Usage: python3 execution/clean_leads_csv.py .tmp/apollo_export.csv [--existing .tmp/tracker.csv] [--verified-only]
Output: .tmp/leads_clean.csv (or --out PATH). Prints a short summary."""
import argparse, csv, os, sys

ALIASES = {
    "first_name": ["first name", "first_name", "firstname"],
    "last_name": ["last name", "last_name", "lastname"],
    "name": ["name", "full name", "full_name"],
    "title": ["title", "job title", "position"],
    "company": ["company name", "company", "organization name", "account name"],
    "email": ["email", "email address", "work email"],
    "email_status": ["email status", "email_status"],
    "phone": ["mobile phone", "work direct phone", "corporate phone", "phone", "phone number"],
    "website": ["website", "company website", "domain"],
    "city": ["city", "person city"],
    "instagram": ["instagram", "instagram url"],
    "linkedin": ["person linkedin url", "linkedin url", "linkedin"],
}
GENERIC = ("info@", "hello@", "contact@", "admin@", "support@", "sales@", "office@", "team@", "press@", "jobs@", "careers@", "noreply@", "no-reply@")
OUT_COLS = ["name", "company", "title", "email", "phone", "instagram", "website", "city", "source", "stage", "notes"]

def header_map(headers):
    low = {h.strip().lower(): h for h in headers}
    return {k: next((low[a] for a in al if a in low), None) for k, al in ALIASES.items()}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("csv")
    ap.add_argument("--existing", help="CSV with an 'email' column of people already in the tracker")
    ap.add_argument("--out", default=os.path.join(".tmp", "leads_clean.csv"))
    ap.add_argument("--source", default="apollo")
    ap.add_argument("--verified-only", action="store_true")
    ap.add_argument("--keep-no-email", action="store_true")
    a = ap.parse_args()

    existing = set()
    if a.existing:
        with open(a.existing, newline="", encoding="utf-8-sig") as f:
            for r in csv.DictReader(f):
                e = (r.get("email") or r.get("Email") or "").strip().lower()
                if e:
                    existing.add(e)

    with open(a.csv, newline="", encoding="utf-8-sig") as f:
        rd = csv.DictReader(f)
        hm = header_map(rd.fieldnames or [])
        rows = list(rd)

    def g(r, k):
        col = hm.get(k)
        return (r.get(col) or "").strip() if col else ""

    seen, out = set(), []
    skipped = {"no email": 0, "generic inbox": 0, "not verified": 0, "duplicate": 0, "already in tracker": 0}
    for r in rows:
        email = g(r, "email").lower()
        if not email:
            if not a.keep_no_email:
                skipped["no email"] += 1
                continue
        elif email.startswith(GENERIC):
            skipped["generic inbox"] += 1
            continue
        if a.verified_only and hm.get("email_status") and g(r, "email_status").lower() != "verified":
            skipped["not verified"] += 1
            continue
        if email and email in existing:
            skipped["already in tracker"] += 1
            continue
        if email and email in seen:
            skipped["duplicate"] += 1
            continue
        if email:
            seen.add(email)
        name = g(r, "name") or " ".join(x for x in [g(r, "first_name"), g(r, "last_name")] if x)
        notes = f"LinkedIn: {g(r, 'linkedin')}" if g(r, "linkedin") else ""
        out.append({"name": name, "company": g(r, "company"), "title": g(r, "title"), "email": email,
                    "phone": g(r, "phone"), "instagram": g(r, "instagram"), "website": g(r, "website"),
                    "city": g(r, "city"), "source": a.source, "stage": "new", "notes": notes})

    os.makedirs(os.path.dirname(a.out) or ".", exist_ok=True)
    with open(a.out, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=OUT_COLS)
        w.writeheader()
        w.writerows(out)
    print(f"Read {len(rows)} rows. Kept {len(out)}. Saved to {a.out}")
    for k, v in skipped.items():
        if v:
            print(f"  skipped {v}: {k}")
    missing = [k for k in ("email", "company", "title") if not hm.get(k)]
    if missing:
        print(f"  note: no column found for {', '.join(missing)}. Check the CSV headers.", file=sys.stderr)

if __name__ == "__main__":
    main()
