#!/usr/bin/env python3
"""Check that the T8P workspace on this computer is set up. Prints OK / MISSING with a fix for each line.
Usage: python3 execution/check_setup.py"""
import json, os, shutil, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
results = []
warnings = []  # (ok, label, fix): shown, but never counted as missing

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

for d in ["directives", "execution", "clients", "projects", "conversations", "logs", "references", "reports", ".claude/skills"]:
    check(os.path.isdir(os.path.join(ROOT, d)), f"folder {d}/", f"The folder {d}/ is missing. Ask Claude to recreate it.")
for f in ["CLAUDE.md", "AGENTS.md", "GEMINI.md", "DECISIONS.md", ".mcp.json", ".gitignore"]:
    check(os.path.isfile(os.path.join(ROOT, f)), f"file {f}", f"{f} is missing. Ask Claude to recreate it from the template repo.")

gi = open(os.path.join(ROOT, ".gitignore")).read() if os.path.isfile(os.path.join(ROOT, ".gitignore")) else ""
check(".env" in gi and ".tmp/" in gi and ".venv/" in gi, ".env, .tmp/ and .venv/ are never uploaded", "Add '.env', '.tmp/' and '.venv/' lines to .gitignore.")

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

# Power tools (SETUP_FOR_ISA.md Part 5: bash execution/install_tools.sh)
venv_py = os.path.join(ROOT, ".venv", "bin", "python")
ts_bin = os.path.join(ROOT, ".venv", "bin", "token-savior")
check(os.path.isfile(venv_py), ".venv (private Python folder) exists", "In the terminal run: bash execution/install_tools.sh")
ts_version = ""
if os.path.isfile(venv_py):
    try:
        ts_version = subprocess.run([venv_py, "-c", "from importlib.metadata import version; print(version('token-savior-recall'))"],
                                    capture_output=True, text=True, timeout=30).stdout.strip()
    except Exception:
        ts_version = ""
check(os.path.isfile(ts_bin) and bool(ts_version), f"Token Savior installed ({ts_version})" if ts_version else "Token Savior installed",
      "In the terminal run: bash execution/install_tools.sh")
imp = os.path.join(ROOT, ".claude", "skills", "impeccable")
check(os.path.isfile(os.path.join(imp, "SKILL.md")) and os.path.isfile(os.path.join(imp, "scripts", "impeccable")),
      "Impeccable design skill present", "The folder .claude/skills/impeccable/ is missing. Copy it back from the template repo.")
hooks_ok = False
try:
    hooks = json.load(open(os.path.join(ROOT, ".claude", "settings.json"))).get("hooks", {})
    hooks_ok = all(e in hooks for e in ("UserPromptSubmit", "PreCompact", "SessionStart")) and all(
        os.path.isfile(os.path.join(ROOT, ".claude", "hooks", f))
        for f in ("context_watchdog.py", "stop_save_reminder.sh", "pre_compact.sh", "post_compact.sh"))
except Exception:
    hooks_ok = False
check(hooks_ok, "Conversation-size hooks set up (.claude/settings.json)",
      "The hooks in .claude/settings.json or .claude/hooks/ are missing. Copy them back from the template repo.")
mcp_ok = False
try:
    servers = json.load(open(os.path.join(ROOT, ".mcp.json"))).get("mcpServers", {})
    mcp_ok = all(s in servers for s in ("supabase", "apify", "apollo", "fathom", "context7", "playwright"))
except Exception:
    mcp_ok = False
check(mcp_ok, ".mcp.json lists all 6 connections", "Copy .mcp.json back from the template repo.")
gh_hook = os.path.join(ROOT, ".git", "hooks", "pre-commit")
check(os.path.isfile(gh_hook) and "t8p-os safety check" in open(gh_hook, errors="replace").read(),
      "Commit safety check installed", "In the terminal run: bash execution/install_git_hooks.sh")

# Node.js is a warning only (Playwright needs it; everything else works without it).
node = shutil.which("node")
node_v = ""
if node:
    try:
        node_v = subprocess.run([node, "--version"], capture_output=True, text=True, timeout=10).stdout.strip()
    except Exception:
        node_v = ""
try:
    node_major = int(node_v.lstrip("v").split(".")[0])
except ValueError:
    node_major = 0
warnings.append((node_major >= 20, f"Node.js {node_v} (for Playwright)" if node_v else "Node.js (for Playwright)",
                 "Optional. Install the LTS version from https://nodejs.org/en/download (macOS Installer .pkg)."))

try:
    remote = subprocess.run(["git", "-C", ROOT, "remote", "get-url", "origin"], capture_output=True, text=True).stdout.strip()
except Exception:
    remote = ""
check(bool(remote) and "jeremydqvi/t8p-os" not in remote, "Saved to YOUR GitHub repo" if remote else "GitHub repo connected",
      "Make your own PRIVATE copy with 'Use this template' on GitHub, then clone that copy (SETUP_FOR_ISA.md Part 4).")

width = max(len(l) for _, l, _ in results + warnings)
for ok, label, fix in results:
    print(f"{'OK     ' if ok else 'MISSING'}  {label.ljust(width)}" + ("" if ok else f"\n         -> {fix}"))
for ok, label, fix in warnings:
    print(f"{'OK     ' if ok else 'WARNING'}  {label.ljust(width)}" + ("" if ok else f"\n         -> {fix}"))
missing = sum(1 for ok, _, _ in results if not ok)
print(f"\n{len(results) - missing} OK, {missing} missing.")
sys.exit(1 if missing else 0)
