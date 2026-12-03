#!/bin/bash
# Runs the context watchdog. Wired on UserPromptSubmit in .claude/settings.json because
# Claude Code only adds a hook's plain output to Claude's context on UserPromptSubmit /
# SessionStart (see code.claude.com/docs/en/hooks). Same file name as the original hook.
DIR="${CLAUDE_PROJECT_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"
PY="$(command -v python3 || echo /usr/bin/python3)"
exec "$PY" "$DIR/.claude/hooks/context_watchdog.py"
