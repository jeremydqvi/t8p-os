#!/usr/bin/env python3
"""Check that the T8P workspace on this computer is set up. Prints OK / MISSING with a fix for each line.
Usage: python3 execution/check_setup.py"""
import os, shutil, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
results = []

def check(ok, label, fix):
    results.append((ok, label, fix))

def read_env(path):
    env = {}
    if not os.path.exists(path):
        return env
    for line in open(path):
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            k, v = line.split("=", 1)
            env[k.strip()] = v.strip().strip('"').strip("'")
    return env

check(sys.version_info >= (3, 9), f"Python {sys.version.split()[0]}", "Install Python 3.9+ (ask Claude to help).")
check(shutil.which("claude") is not None, "claude command installed",
      "In the terminal run: curl -fsSL https://claude.ai/install.sh | bash  then close and reopen the terminal.")
check(shutil.which("git") is not None, "git installed", "Run 'git --version' in the terminal and click Install when the Mac asks.")
check(not os.environ.get("ANTHROPIC_API_KEY"), "No ANTHROPIC_API_KEY set (you use the Max plan)",
      "Remove ANTHROPIC_API_KEY from your shell settings, or it bills per use instead of your plan.")

for d in ["directives", "execution", "clients", "references", "reports", ".claude/skills"]:
    check(os.path.isdir(os.path.join(ROOT, d)), f"folder {d}/", f"The folder {d}/ is missing. Ask Claude to recreate it.")
for f in ["CLAUDE.md", "AGENTS.md", "GEMINI.md", ".mcp.json", ".gitignore"]:
    check(os.path.isfile(os.path.join(ROOT, f)), f"file {f}", f"{f} is missing. Ask Claude to recreate it from the template repo.")

gi = open(os.path.join(ROOT, ".gitignore")).read() if os.path.isfile(os.path.join(ROOT, ".gitignore")) else ""
check(".env" in gi and ".tmp/" in gi, ".env and .tmp/ are never uploaded", "Add '.env' and '.tmp/' lines to .gitignore.")

env_path = os.path.join(ROOT, ".env")
check(os.path.isfile(env_path), ".env file exists", "Copy .env.example to a new file named .env (ask Claude: 'create my .env from .env.example').")
env = read_env(env_path)
url, key = env.get("SUPABASE_URL", ""), env.get("SUPABASE_SECRET_KEY", "")
check(url.startswith("https://") and "YOUR-PROJECT-REF" not in url, "SUPABASE_URL filled in",
      "Supabase > t8p-pipeline > Project Settings > API Keys: copy the Project URL into .env.")
check(len(key) > 20, "SUPABASE_SECRET_KEY filled in", "Supabase > t8p-pipeline > Project Settings > API Keys: copy the secret key into .env.")

brain = open(os.path.join(ROOT, "CLAUDE.md")).read() if os.path.isfile(os.path.join(ROOT, "CLAUDE.md")) else ""
n = brain.count("FILL IN")
check(n == 0, "Business Brain filled in" if n == 0 else f"Business Brain: {n} blanks left", "Say to Claude: 'Run the business brain interview.'")

try:
    remote = subprocess.run(["git", "-C", ROOT, "remote", "get-url", "origin"], capture_output=True, text=True).stdout.strip()
except Exception:
    remote = ""
check(bool(remote) and "jeremydqvi/t8p-os" not in remote, "Saved to YOUR GitHub repo" if remote else "GitHub repo connected",
      "Make your own PRIVATE copy with 'Use this template' on GitHub, then clone that copy (SETUP_FOR_ISA.md Part 4).")

width = max(len(l) for _, l, _ in results)
for ok, label, fix in results:
    print(f"{'OK     ' if ok else 'MISSING'}  {label.ljust(width)}" + ("" if ok else f"\n         -> {fix}"))
missing = sum(1 for ok, _, _ in results if not ok)
print(f"\n{len(results) - missing} OK, {missing} missing.")
sys.exit(1 if missing else 0)
