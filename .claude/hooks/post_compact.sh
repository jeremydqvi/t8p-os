#!/bin/bash
# Runs when a session restarts after compaction (SessionStart, matcher "compact").
# Its output is added to Claude's context.
cat <<'TXT'
THE CONVERSATION WAS JUST COMPACTED. Before continuing: run memory_search for the current
client or project to reload context. Anything the summary marks UNSAVED: save it now to the
folder STATUS.md, Token Savior (memory_save) and conversations/. Then tell David/Isa in one
sentence that you are back on track.
TXT
