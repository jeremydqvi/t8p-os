#!/usr/bin/env python3
"""Make a new client or project folder from the template. Never overwrites.

  python3 execution/new_folder.py client "Acme Beauty"      -> clients/acme-beauty/
  python3 execution/new_folder.py project "New website"     -> projects/new-website/
  python3 execution/new_folder.py client "Acme" --date 2026-12-02   (date for "As of", default today)

Copies clients/_TEMPLATE/ or projects/_TEMPLATE/, puts the real name and today's date into
STATUS.md (and NOTES.md for clients). Prints the new folder path.
Python standard library only (3.9+).
"""
from __future__ import annotations

import argparse
import datetime as dt
import os
import re
import shutil
import sys
import unicodedata

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KINDS = {"client": "clients", "project": "projects"}


def slugify(name):
    s = unicodedata.normalize("NFKD", name).encode("ascii", "ignore").decode()
    s = re.sub(r"[^a-zA-Z0-9]+", "-", s).strip("-").lower()
    return re.sub(r"-{2,}", "-", s)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawTextHelpFormatter)
    ap.add_argument("kind", choices=sorted(KINDS), help="client or project")
    ap.add_argument("name", help='the real name, for example "Acme Beauty"')
    ap.add_argument("--date", help="YYYY-MM-DD for the 'As of' line (default: today)")
    ap.add_argument("--root", default=ROOT, help=argparse.SUPPRESS)  # for tests
    a = ap.parse_args(argv)

    date = a.date or dt.date.today().isoformat()
    try:
        dt.date.fromisoformat(date)
    except ValueError:
        print(f"STOPPED. The date must look like 2026-12-02, not '{date}'.", file=sys.stderr)
        return 2

    slug = slugify(a.name)
    if not slug or slug.startswith("_"):
        print(f"STOPPED. '{a.name}' does not make a usable folder name. Use letters or numbers.",
              file=sys.stderr)
        return 2

    base = os.path.join(a.root, KINDS[a.kind])
    template = os.path.join(base, "_TEMPLATE")
    target = os.path.join(base, slug)
    if not os.path.isdir(template):
        print(f"STOPPED. The template folder is missing: {KINDS[a.kind]}/_TEMPLATE/", file=sys.stderr)
        return 1
    if os.path.exists(target):
        print(f"STOPPED. {KINDS[a.kind]}/{slug}/ already exists. Nothing was changed.", file=sys.stderr)
        return 1

    shutil.copytree(template, target)
    placeholder = "[Company name]" if a.kind == "client" else "[Project name]"
    for fname in ("STATUS.md", "NOTES.md"):
        path = os.path.join(target, fname)
        if not os.path.isfile(path):
            continue
        with open(path, encoding="utf-8") as fh:
            text = fh.read()
        text = text.replace(placeholder, a.name).replace("As of YYYY-MM-DD", f"As of {date}")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)

    print(f"Created {KINDS[a.kind]}/{slug}/")
    for dirpath, _, files in sorted(os.walk(target)):
        for f in sorted(files):
            print("  " + os.path.relpath(os.path.join(dirpath, f), a.root))
    return 0


if __name__ == "__main__":
    sys.exit(main())
