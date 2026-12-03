#!/usr/bin/env python3
"""Context watchdog for T8P. Reads the live conversation file and tells Claude how big
the conversation really is, so the 100K / 130K / 150K rules in CLAUDE.md actually happen.

Claude Code runs this on every new message (UserPromptSubmit hook, see .claude/settings.json).
What it prints is added to Claude's context. It prints nothing under 100K.
Test: python3 .claude/hooks/context_watchdog.py < fake_hook_input.json
"""
import json
import os
import sys


def context_tokens(transcript_path):
    """Return (tokens in the latest request, number of requests) from the transcript JSONL."""
    ctx, turns = 0, 0
    with open(transcript_path, errors="replace") as fh:
        for line in fh:
            line = line.strip()
            if not line:
                continue
            try:
                d = json.loads(line)
            except ValueError:
                continue
            msg = d.get("message") if isinstance(d, dict) else None
            u = msg.get("usage") if isinstance(msg, dict) else None
            if not u:
                continue
            turns += 1
            c = (u.get("input_tokens", 0) + u.get("cache_read_input_tokens", 0)
                 + u.get("cache_creation_input_tokens", 0))
            if c:
                ctx = c
    return ctx, turns


def main():
    try:
        hook = json.load(sys.stdin)
    except Exception:
        return
    tp = hook.get("transcript_path") or ""
    if not tp or not os.path.exists(tp):
        return
    try:
        ctx, turns = context_tokens(tp)
    except Exception:
        return
    k = ctx // 1000
    if k >= 150:
        print(f"CONTEXT {k}K: HARD LIMIT REACHED ({turns} requests). Per CLAUDE.md: do not start "
              f"new work. First tell David/Isa in one sentence that the conversation is full. Then "
              f"save everything open: the folder STATUS.md (and DECISIONS.md), Token Savior "
              f"(memory_save), and conversations/YYYY-MM-DD_<topic>.md. Say where you saved it, "
              f"then ask them to type /clear. Every extra step now re-reads {k}K.")
    elif k >= 130:
        print(f"CONTEXT {k}K: close to the 150K limit. Warn David/Isa now. Start saving open "
              f"items to the folder STATUS.md, Token Savior and conversations/ so /clear loses nothing.")
    elif k >= 100:
        print(f"CONTEXT {k}K. Tell David/Isa in one short sentence: the conversation is getting "
              f"long; finish this task, then wrap up and /clear. Limit is 150K.")


if __name__ == "__main__":
    main()
