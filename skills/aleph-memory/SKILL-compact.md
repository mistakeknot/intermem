---
name: aleph-memory
description: Unified memory synthesis, MEMORY.md tidy, live-state inspection, solution recall, and cross-repo reflect audit; supersedes intermem:{synthesize,tidy}, interknow:recall, interlearn.
---

# Aleph Memory (Compact)

Resolve `INTERMEM_DIR` via `${CLAUDE_PLUGIN_ROOT}` or plugin cache. **Always run from `$PROJECT_DIR` using `uv run --project "$INTERMEM_DIR"`** (never `cd "$INTERMEM_DIR"`).

1. **`synthesize` (default):** `uv run --project "$INTERMEM_DIR" python -m intermem --project-dir . --validate --json` records snapshots and returns counts only (no interactive picker; `--auto-approve` promotes all to the first target doc — do not run without explicit approval). `sweep` edits in place with no `--dry-run`; `query` inspects metadata.
2. **`tidy`:** Preview `uv run --project "$INTERMEM_DIR" python -m intermem tidy --project-dir . --json` (`--budget 120`, `--section-threshold 15`), then `--apply` after review.
3. **`live-state`:** `uv run --project "$INTERMEM_DIR" python -m intermem live-state <note.md> [--bead-prefix ...] [--bd-dir ...] [--waits ...] [--out ...]` — non-destructively prints Markdown live state for comparison (no verdicts).
4. **`recall`:** Call qmd MCP `query` (`searches`, `collections`, `limit`); on any error, absence, or empty result, keyword-scan `docs/solutions/**/*.md` (excluding `archive/`), top 5 by `lastConfirmed` & `provenance: independent`.
5. **`index` / `audit`:** Scan `*/docs/solutions/*.md` (legacy `index-solutions.sh` may fail on `interverse/` layouts); audit closed beads from tracker root via `bd list --status=closed`.

Details: [references/modes.md](references/modes.md). Supersedes `synthesize`, `tidy`, `interknow:recall`, `interlearn`.
