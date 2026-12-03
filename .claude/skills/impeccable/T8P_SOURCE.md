# Where this skill comes from

- Impeccable skill **4.3.1**, copied unchanged from the upstream git tag `skill-v4.3.1`
  (commit `cd12f8660e2dde57b9615c8a6b8ea674101f9cfc`) of https://github.com/pbakaus/impeccable
- License: Apache 2.0 (see `LICENSE` and `NOTICE.md` in this folder).
- Not included: `scripts/bin/`. The launcher `scripts/impeccable` downloads its engine
  (version in `scripts/VERSION`) once, on first use, from the upstream GitHub release
  `engine-v0.1.5` into `~/.impeccable/bin/0.1.5/`, and refuses to run it unless the
  SHA-256 checksum matches.
- Telemetry: the skill can fetch design directions from impeccable.style. To turn that off,
  set `DO_NOT_TRACK=1` or put `{"telemetry": false}` in `.impeccable/config.json`.
- To update: copy `.claude/skills/impeccable/` from a newer `skill-v*` tag, keep this file,
  update the version above, and test it before committing.
