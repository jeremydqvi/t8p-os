#!/bin/bash
# Install the T8P power tools. Safe to run again at any time.
#
#   bash execution/install_tools.sh            install everything
#   bash execution/install_tools.sh --dry-run  install the Python tools, but only PRINT
#                                              the "claude mcp add" command (changes nothing
#                                              in Claude's settings)
#
# What it does:
#   1. Finds Python 3.11 or newer (Token Savior needs it).
#   2. Makes a private Python folder for this repo: .venv/ (never uploaded).
#   3. Installs Token Savior (memory) at an exact version into .venv/.
#   4. Checks Node.js 20+ (needed for the Playwright browser tool). Warns only.
#   5. Checks the Impeccable design skill is in .claude/skills/impeccable/.
#   6. Adds the safety check that runs before every git commit (install_git_hooks.sh).
#   7. Registers Token Savior with Claude (user scope), pointing at this folder.
#
# Nothing is installed globally on the Mac. Everything lives in this folder,
# except the Claude setting from step 7 (in ~/.claude.json).

set -euo pipefail

# ---- Exact versions (security rule: never "latest") --------------------------
TOKEN_SAVIOR_VERSION="3.0.0"   # https://pypi.org/project/token-savior-recall/3.0.0/
MCP_SDK_VERSION="1.27.0"       # https://pypi.org/project/mcp/1.27.0/ (Token Savior's MCP extra)
TOKEN_SAVIOR_CLIENT="claude-code"
MIN_NODE_MAJOR=20               # @playwright/mcp needs Node 20+

DRY_RUN=0
for arg in "$@"; do
  case "$arg" in
    --dry-run) DRY_RUN=1 ;;
    -h|--help) sed -n '2,20p' "$0"; exit 0 ;;
    *) echo "Unknown option: $arg (use --dry-run or --help)"; exit 2 ;;
  esac
done

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"

ok()   { echo "OK       $*"; }
warn() { echo "WARNING  $*"; }
fail() { echo "STOPPED  $*"; exit 1; }
step() { echo; echo "== $* =="; }

# ---- 1. Python 3.11+ ---------------------------------------------------------
step "1/7 Python"
PY=""
for cand in python3.14 python3.13 python3.12 python3.11 python3; do
  if command -v "$cand" >/dev/null 2>&1 && \
     "$cand" -c 'import sys; sys.exit(0 if sys.version_info >= (3, 11) else 1)' 2>/dev/null; then
    PY="$(command -v "$cand")"
    break
  fi
done
if [ -z "$PY" ]; then
  echo "Token Savior needs Python 3.11 or newer. This Mac has: $(python3 --version 2>&1 || echo 'no python3')"
  echo "Fix: go to https://www.python.org/downloads/macos/ , download the latest"
  echo "     'macOS 64-bit universal2 installer', open it, click Continue until it is done,"
  echo "     then close and reopen the terminal and run this script again."
  fail "Python 3.11+ not found."
fi
ok "Using $PY ($("$PY" --version 2>&1))"

# ---- 2. Private Python folder (.venv) ----------------------------------------
step "2/7 Private Python folder (.venv)"
VENV="$ROOT/.venv"
if [ -x "$VENV/bin/python" ] && \
   "$VENV/bin/python" -c 'import sys; sys.exit(0 if sys.version_info >= (3, 11) else 1)' 2>/dev/null; then
  ok ".venv already exists ($("$VENV/bin/python" --version 2>&1)), reusing it"
else
  if [ -e "$VENV" ]; then
    echo "The old .venv is broken or too old. Moving it to .venv.old-$(date +%Y%m%d%H%M%S)"
    mv "$VENV" "$VENV.old-$(date +%Y%m%d%H%M%S)"
  fi
  "$PY" -m venv "$VENV"
  ok "Created .venv"
fi

# ---- 3. Token Savior (memory) ------------------------------------------------
step "3/7 Token Savior $TOKEN_SAVIOR_VERSION"
"$VENV/bin/python" -m pip install --quiet --disable-pip-version-check \
  "token-savior-recall[mcp]==$TOKEN_SAVIOR_VERSION" "mcp==$MCP_SDK_VERSION"
INSTALLED="$("$VENV/bin/python" -c 'from importlib.metadata import version; print(version("token-savior-recall"))')"
[ "$INSTALLED" = "$TOKEN_SAVIOR_VERSION" ] || fail "Token Savior version is $INSTALLED, expected $TOKEN_SAVIOR_VERSION."
[ -x "$VENV/bin/token-savior" ] || fail "The token-savior program was not created in .venv/bin/."
"$VENV/bin/python" -c 'import token_savior.server' || fail "Token Savior is installed but does not load."
ok "token-savior-recall $INSTALLED installed in .venv/bin/token-savior"

# ---- 4. Node.js (warn only) --------------------------------------------------
step "4/7 Node.js (for the Playwright browser tool)"
if command -v node >/dev/null 2>&1; then
  NODE_V="$(node --version 2>/dev/null || echo v0)"
  NODE_MAJOR="$(echo "$NODE_V" | sed -E 's/^v([0-9]+).*/\1/')"
  if [ "${NODE_MAJOR:-0}" -ge "$MIN_NODE_MAJOR" ] 2>/dev/null; then
    ok "Node $NODE_V"
  else
    warn "Node $NODE_V is too old (need $MIN_NODE_MAJOR+). Install the LTS version from https://nodejs.org/en/download"
  fi
else
  warn "Node.js is not installed. Playwright (browser testing) will not start without it."
  echo "         Fix: go to https://nodejs.org/en/download , download the macOS Installer (.pkg)"
  echo "         for the LTS version, open it, click Continue until it is done."
fi

# ---- 5. Impeccable design skill ----------------------------------------------
step "5/7 Impeccable design skill"
if [ -f "$ROOT/.claude/skills/impeccable/SKILL.md" ]; then
  ok "Impeccable $(sed -n 's/^version: *//p' "$ROOT/.claude/skills/impeccable/SKILL.md" | head -1) is in .claude/skills/impeccable/"
  echo "         (Its small engine downloads once, on first use, into ~/.impeccable/ and is checksum-verified.)"
else
  warn "The Impeccable skill folder is missing. Get it back from the template repo: .claude/skills/impeccable/"
fi

# ---- 6. Git safety check -----------------------------------------------------
step "6/7 Git safety check (runs before every commit)"
if [ -d "$ROOT/.git" ]; then
  bash "$ROOT/execution/install_git_hooks.sh"
else
  warn "This folder is not a git repository yet, so the commit safety check was skipped."
fi

# ---- 7. Register Token Savior with Claude ------------------------------------
step "7/7 Connect Token Savior to Claude"
CLAUDE_BIN="$(command -v claude 2>/dev/null || true)"
[ -z "$CLAUDE_BIN" ] && [ -x "$HOME/.local/bin/claude" ] && CLAUDE_BIN="$HOME/.local/bin/claude"

ADD_CMD=(mcp add --scope user
  --env "WORKSPACE_ROOTS=$ROOT"
  --env "TOKEN_SAVIOR_CLIENT=$TOKEN_SAVIOR_CLIENT"
  --transport stdio
  token-savior -- "$VENV/bin/token-savior")

if [ "$DRY_RUN" = 1 ]; then
  echo "DRY RUN  Not changing Claude's settings. This is the command that would run:"
  printf '         claude'; printf ' %q' "${ADD_CMD[@]}"; echo
elif [ -z "$CLAUDE_BIN" ]; then
  warn "The claude command was not found. Do SETUP_FOR_ISA.md Part 3 first, then run this script again."
  exit 1
else
  # Re-running is safe: remove the old entry first, then add the current one.
  if "$CLAUDE_BIN" mcp remove --scope user token-savior >/dev/null 2>&1; then
    echo "         (Removed the old token-savior entry first.)"
  fi
  "$CLAUDE_BIN" "${ADD_CMD[@]}"
  ok "Token Savior is connected to Claude (user scope)."
fi

echo
echo "Done. Next: in the Claude panel type /clear, then type /mcp and check that"
echo "token-savior says connected. Then say: Search memory for T8P RULES"
