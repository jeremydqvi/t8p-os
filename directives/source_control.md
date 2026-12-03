# Saving to GitHub (source control)

**Goal:** the folder is backed up to our PRIVATE GitHub repo, safely, with no passwords inside.

**When:** every Friday ("Save and back up everything to GitHub."), at the end of any session that
changed files, and at "wrap up".

## Steps
1. Run: `python3 execution/git_checkpoint.py -m "<what changed, in plain words>"`
   It stages everything, checks for secrets, `.env` and files over 5 MB, commits, uploads, checks
   GitHub has the same version, and adds a line to `logs/SOURCE_CONTROL_LOG.md`.
2. If it ends with `backed up. GitHub main = <code>`: tell David/Isa "Backed up."
3. If it says **STOPPED**: read the reason in plain words. Common ones:
   - "looks like a ... key": a password is inside a file. Remove it (keys belong in `.env`), try again.
   - ".env: password/key file": never upload `.env`. Check `.gitignore` has `.env`.
   - "bigger than 5 MB": put the file in Google Drive and link it, or add it to `.gitignore`.
   - "GitHub has changes we do not have": the other computer saved first. Ask Claude to merge.
4. One time per computer: `bash execution/install_git_hooks.sh` (also done by `install_tools.sh`),
   so the same safety check runs even on a normal `git commit`.

## Rules
- Never commit any other way (no plain `git commit` / `git push` unless the script is broken and
  David or Isa agree).
- The repo stays PRIVATE.
- Token Savior memory is NOT in GitHub (it lives on the Mac). Files are the backup.

## Lessons learned
