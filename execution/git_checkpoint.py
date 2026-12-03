#!/usr/bin/env python3
"""git_checkpoint.py: the ONE way we save (commit) and back up (push) this folder.
SOP: directives/source_control.md

  python3 execution/git_checkpoint.py -m "what changed, in plain words"
  python3 execution/git_checkpoint.py -m "..." --dry-run     check only, commit nothing
  python3 execution/git_checkpoint.py -m "..." --no-push     commit, but do not upload
  python3 execution/git_checkpoint.py --guard-only           only run the safety check on
                                                             what is staged (the pre-commit
                                                             hook uses this)

Steps (each one stops everything if it fails):
  1. stage    everything (`git add -A`; .gitignore is respected)
  2. guard    refuse if .env or another password file is staged, if a staged line looks
              like a secret key, or if a file is bigger than 5 MB
  3. log      add one line to logs/SOURCE_CONTROL_LOG.md (committed with the change)
  4. commit   with your message
  5. push     upload to GitHub, then check GitHub has exactly our commit (same SHA)

Exit code 0 only when GitHub has the commit. Python standard library only (3.9+).
"""
from __future__ import annotations

import argparse
import datetime as dt
import os
import re
import subprocess
import sys

MAX_BYTES = 5 * 1024 * 1024
MIN_ENV_VALUE = 16
LEDGER_REL = os.path.join("logs", "SOURCE_CONTROL_LOG.md")
LEDGER_HEAD = (
    "# Source control log\n\n"
    "One line per save made with `execution/git_checkpoint.py`. Newest at the bottom.\n\n"
    "| When | Commit message | Files | Parent |\n|---|---|---|---|\n"
)

# Files that must never be uploaded (passwords, keys).
FORBIDDEN = re.compile(
    r"(^|/)(\.env(\..+)?|credentials\.json|token\.json|service_account[^/]*\.json"
    r"|id_rsa|id_ed25519|[^/]+\.pem|[^/]+\.key|[^/]+\.p12)$")
FORBIDDEN_OK = re.compile(r"(^|/)\.env\.example$")

# Well-known secret formats. A line containing "gitguard:allow" is skipped (documented
# false positives only).
PATTERNS = {
    "Anthropic key": r"sk-ant-[A-Za-z0-9_\-]{20,}",
    "OpenAI key": r"sk-(proj-|svcacct-)?[A-Za-z0-9_\-]{32,}",
    "GitHub token": r"(ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{40,}",
    "Slack token": r"xox[abposr]-[A-Za-z0-9\-]{10,}",
    "Google API key": r"AIza[0-9A-Za-z_\-]{35}",
    "Google OAuth secret": r"GOCSPX-[A-Za-z0-9_\-]{20,}",
    "AWS key": r"\b(AKIA|ASIA)[0-9A-Z]{16}\b",
    "Stripe live key": r"\b(sk|rk)_live_[0-9A-Za-z]{20,}",
    "Supabase secret key": r"\bsb_secret_[A-Za-z0-9_\-]{20,}",
    "Apify token": r"\bapify_api_[A-Za-z0-9]{20,}",
    "JWT (e.g. Supabase service key)": r"\beyJ[A-Za-z0-9_\-]{10,}\.eyJ[A-Za-z0-9_\-]{10,}\.[A-Za-z0-9_\-]{10,}",
    "private key": r"-----BEGIN [A-Z ]*PRIVATE KEY-----",
}
PATTERNS = {k: re.compile(v) for k, v in PATTERNS.items()}

ROOT = ""


def git(*args, check=True, stdin=None):
    r = subprocess.run(["git", *args], capture_output=True, text=True, encoding="utf-8",
                       errors="replace", cwd=ROOT or None, input=stdin)
    if check and r.returncode:
        stop(f"git {' '.join(args)} failed:\n{(r.stderr or r.stdout).strip()}")
    return r


def stop(msg, code=1):
    print(f"checkpoint: STOPPED. {msg}", file=sys.stderr)
    sys.exit(code)


def env_values():
    """{value: KEY} for each .env value long enough to be a secret. Values are never printed."""
    out = {}
    path = os.path.join(ROOT, ".env")
    if not os.path.exists(path):
        return out
    for line in open(path, encoding="utf-8", errors="replace"):
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        k, v = line.split("=", 1)
        k = k.replace("export ", "").strip()
        v = v.strip().strip('"').strip("'")
        if len(v) < MIN_ENV_VALUE or v.startswith(("http://", "https://", "/", "~", "./")):
            continue
        out[v] = k
    return out


def staged_files():
    raw = git("diff", "--cached", "--name-status", "-z", "--no-renames").stdout
    parts = [p for p in raw.split("\0") if p]
    return list(zip(parts[0::2], parts[1::2]))


def added_lines():
    """{path: [(line_number, text)]} for every added line in the staged changes."""
    diff = git("diff", "--cached", "-U0", "--no-color", "--no-renames", "--diff-filter=AMT").stdout
    out, path, n = {}, None, 0
    for line in diff.splitlines():
        if line.startswith("+++ "):
            path = line[6:] if line.startswith("+++ b/") else None
        elif line.startswith("@@"):
            m = re.search(r"\+(\d+)", line)
            n = int(m.group(1)) if m else 0
        elif path and line.startswith("+"):
            out.setdefault(path, []).append((n, line[1:]))
            n += 1
    return out


def blob_size(path):
    parts = git("ls-files", "-s", "--", path).stdout.split()
    if len(parts) < 2:
        return 0
    return int(git("cat-file", "-s", parts[1]).stdout.strip() or 0)


def guard():
    """Return a list of problems in what is staged. Empty list = safe."""
    problems = []
    for status, path in staged_files():
        if status.startswith("D"):
            continue
        if FORBIDDEN.search(path) and not FORBIDDEN_OK.search(path):
            problems.append(f"{path}: password/key file, must never be uploaded")
        size = blob_size(path)
        if size > MAX_BYTES:
            problems.append(f"{path}: {size / 1048576:.1f} MB (limit 5 MB). Keep big files in "
                            f"Google Drive, or add the file to .gitignore")
    secrets = env_values()
    any_secret = re.compile("|".join(map(re.escape, sorted(secrets, key=len, reverse=True)))) \
        if secrets else None
    for path, lines in added_lines().items():
        for n, text in lines:
            if "gitguard:allow" in text:
                continue
            if any_secret:
                for m in any_secret.finditer(text):
                    problems.append(f"{path}:{n}: contains the value of {secrets[m.group(0)]} from .env")
            for name, rx in PATTERNS.items():
                if rx.search(text):
                    problems.append(f"{path}:{n}: looks like a {name}")
    return problems


def append_ledger(msg, n_files, parent):
    path = os.path.join(ROOT, LEDGER_REL)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    if not os.path.exists(path):
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LEDGER_HEAD)
    when = dt.datetime.now().astimezone().strftime("%Y-%m-%d %H:%M %z")
    safe = msg.replace("|", "/").replace("\n", " ")
    with open(path, "a", encoding="utf-8") as fh:
        fh.write(f"| {when} | {safe} | {n_files} | `{parent[:10]}` |\n")
    git("add", "--", LEDGER_REL)


def push_and_verify(branch):
    git("fetch", "-q", "origin", branch, check=False)
    behind = git("rev-list", "--count", f"HEAD..origin/{branch}", check=False).stdout.strip()
    if behind and behind != "0":
        r = git("pull", "-q", "--rebase", "origin", branch, check=False)
        if r.returncode:
            git("rebase", "--abort", check=False)
            stop(f"GitHub has {behind} change(s) we do not have, and they clash with ours. "
                 f"Your commit is safe on this computer. Ask Claude to help merge them.")
    p = git("push", "-q", "origin", branch, check=False)
    if p.returncode:
        stop(f"upload (push) failed. Your commit is safe on this computer:\n{p.stderr.strip()}")
    local = git("rev-parse", "HEAD").stdout.strip()
    remote = git("ls-remote", "origin", f"refs/heads/{branch}").stdout.split()
    if not remote or remote[0] != local:
        stop(f"push said OK but GitHub has {remote[0][:10] if remote else 'nothing'}, "
             f"this computer has {local[:10]}")
    print(f"checkpoint: backed up. GitHub {branch} = {local[:10]}")
    return 0


def main():
    global ROOT
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawTextHelpFormatter)
    ap.add_argument("-m", "--message", help="what changed, in plain words")
    ap.add_argument("--dry-run", action="store_true", help="stage and check, then unstage; commit nothing")
    ap.add_argument("--no-push", action="store_true", help="commit on this computer only")
    ap.add_argument("--guard-only", action="store_true", help="only check what is already staged")
    a = ap.parse_args()

    r = subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True)
    if r.returncode:
        stop("this folder is not a git repository.")
    ROOT = r.stdout.strip()

    if a.guard_only:
        problems = guard()
        if problems:
            print("Safety check found a problem. Nothing was committed:", file=sys.stderr)
            for p in problems:
                print(f"  - {p}", file=sys.stderr)
            return 1
        return 0

    if not a.message:
        stop('add a message, for example: -m "Friday backup"')
    branch = git("symbolic-ref", "--short", "HEAD").stdout.strip()

    # 1. stage
    git("add", "-A")
    files = staged_files()
    if not files:
        print("checkpoint: nothing new to save.")
        return 0 if (a.no_push or a.dry_run) else push_and_verify(branch)

    # 2. guard
    problems = guard()
    if problems:
        git("reset", "-q", check=False)
        print("Safety check found a problem:", file=sys.stderr)
        for p in problems:
            print(f"  - {p}", file=sys.stderr)
        stop("nothing was committed. Remove the secret or file (or add it to .gitignore), then try again.")
    print(f"checkpoint: {len(files)} file(s) staged, safety check OK")
    if a.dry_run:
        git("reset", "-q")
        print("checkpoint: dry run, nothing committed")
        return 0

    # 3. log, 4. commit
    parent = git("rev-parse", "--verify", "-q", "HEAD", check=False).stdout.strip() or "none"
    append_ledger(a.message, len(files), parent)
    c = git("commit", "-q", "-F", "-", stdin=a.message.strip() + "\n", check=False)
    if c.returncode:
        stop(f"git commit failed:\n{(c.stderr or c.stdout).strip()}")
    print(f"checkpoint: committed {git('rev-parse', 'HEAD').stdout.strip()[:10]}")

    # 5. push + verify
    if a.no_push:
        print("checkpoint: --no-push, saved on this computer only")
        return 0
    return push_and_verify(branch)


if __name__ == "__main__":
    sys.exit(main() or 0)
