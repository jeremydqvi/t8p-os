#!/bin/bash
# Add the safety check that runs before EVERY git commit in this folder (even commits
# made without git_checkpoint.py). It refuses a commit that contains .env, a secret key,
# or a file bigger than 5 MB. Safe to run again.
#
#   bash execution/install_git_hooks.sh
#
# Remove it: delete the file .git/hooks/pre-commit

set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
HOOK_DIR="$(git -C "$ROOT" rev-parse --git-path hooks)"
case "$HOOK_DIR" in /*) ;; *) HOOK_DIR="$ROOT/$HOOK_DIR" ;; esac
HOOK="$HOOK_DIR/pre-commit"
MARKER="# t8p-os safety check"

mkdir -p "$HOOK_DIR"
if [ -f "$HOOK" ] && ! grep -q "$MARKER" "$HOOK"; then
  BACKUP="$HOOK.before-t8p-$(date +%Y%m%d%H%M%S)"
  mv "$HOOK" "$BACKUP"
  echo "Saved the old pre-commit hook as $BACKUP"
fi

cat > "$HOOK" <<'EOF'
#!/bin/sh
# t8p-os safety check (installed by execution/install_git_hooks.sh)
ROOT="$(git rev-parse --show-toplevel)"
PY="$(command -v python3 || echo /usr/bin/python3)"
exec "$PY" "$ROOT/execution/git_checkpoint.py" --guard-only
EOF
chmod +x "$HOOK"
echo "OK       Commit safety check installed (.git/hooks/pre-commit)"
