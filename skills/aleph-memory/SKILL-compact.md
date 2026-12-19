---
name: aleph-memory
description: Unified memory synthesis, MEMORY.md tidy, live-state handoff verification, solution recall, and cross-repo reflect audit; supersedes intermem:{synthesize,tidy}, interknow:recall, interlearn.
---

# Aleph Memory (Compact)

Resolve `INTERMEM_DIR` via `${CLAUDE_PLUGIN_ROOT}` or plugin cache (never hardcode user paths). Five modes:

1. **`synthesize` (default):** `uv run python -m intermem --project-dir "$PROJECT_DIR" --validate --json` (also `sweep`, `query --search|--topics|--demoted`). Present numbered candidates for batch approval; route facts → `AGENTS.md`, Claude config → `CLAUDE.md`.
2. **`tidy`:** Preview `uv run python -m intermem tidy --project-dir "$PROJECT_DIR"` (`--budget 120`, `--section-threshold 15`), inspect stale counts, then apply with `--apply`.
3. **`live-state`:** `uv run python -m intermem live-state <note.md> [--bead-prefix ...] [--bd-dir ...] [--waits ...]` — verifies handoff claims non-destructively.
4. **`recall`:** Search `docs/solutions/` via `qmd:vsearch` (or keyword scan, excluding `archive/`); prioritize recent `lastConfirmed` and `provenance: independent` (top 5).
5. **`index` / `audit`:** Rebuild `docs/solutions/index.json` via `index-solutions.sh` (no auto-commit); audit closed beads from workspace tracker root (`bd list --status=closed`) for reflect/solution coverage.

Supersedes `intermem:synthesize`, `intermem:tidy`, `interknow:recall`, `interlearn:interlearn`. Use `clavain:engineering-docs` to author new solution docs.
