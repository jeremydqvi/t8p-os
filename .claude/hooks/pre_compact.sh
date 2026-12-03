#!/bin/bash
# Runs just before Claude compacts (shortens) the conversation. Claude Code uses this
# output as instructions for the summary, so nothing open gets lost.
cat <<'TXT'
When you write the summary, keep: every open item and who owns it (David or Isa), every
decision made, every file created or changed (with its path), the client or project name,
and anything NOT yet saved to the folder STATUS.md, DECISIONS.md, Token Savior or
conversations/. Mark those unsaved items clearly as UNSAVED.
TXT
