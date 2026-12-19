---
name: aleph-memory
description: Unified memory & institutional-knowledge lifecycle — synthesize stable auto-memory facts, tidy MEMORY.md, inspect live handoff state (live-state), recall solutions, and audit cross-repo docs/solutions; supersedes intermem:{synthesize,tidy}, interknow:recall, and interlearn.
---

# Aleph Memory — Synthesis, Tidy, Live-State & Knowledge Recall

Manage durable memory and institutional knowledge across five modes — **`synthesize`**, **`tidy`**, **`live-state`**, **`recall`**, and **`index` / `audit`** — while `clavain:engineering-docs` remains the canonical writer for new solved-problem docs.

## Portable CLI Invocation (CRITICAL: Stay in `$PROJECT_DIR`)

Resolve `INTERMEM_DIR` portably and invoke `uv run --project "$INTERMEM_DIR"` **from `$PROJECT_DIR`** — NEVER `cd "$INTERMEM_DIR"` first, or relative paths (`./AGENTS.md`, `<note.md>`, `--out`) will resolve against the plugin directory instead of the project:

```bash
INTERMEM_DIR="${CLAUDE_PLUGIN_ROOT:-$(find "${HOME}/.claude/plugins/cache" -path '*/intermem/*/pyproject.toml' -not -path '*/tests/*' -printf '%h\n' 2>/dev/null | sort -V | tail -1)}"
```

## Mode Selection

| Mode | Command / Backing Engine | Summary |
|---|---|---|
| **`synthesize`** (default) | `uv run --project "$INTERMEM_DIR" python -m intermem --project-dir . --validate --json` | Snapshot stability & report candidate counts; also `sweep` (in-place) and `query` |
| **`tidy`** | `uv run --project "$INTERMEM_DIR" python -m intermem tidy --project-dir . [--apply]` | Preview/extract oversized `MEMORY.md` sections (`>15L`, budget `120`) & stale counts |
| **`live-state`** | `uv run --project "$INTERMEM_DIR" python -m intermem live-state <note.md> [...]` | Non-destructively prints Markdown live state alongside cited refs (no verdicts) |
| **`recall`** | qmd MCP `query` (fallback: keyword scan of `docs/solutions/**/*.md`) | Retrieve prior patterns before reviews or debugging |
| **`index` / `audit`** | `docs/solutions/` scan + workspace `bd` 1.1+ | Search cross-repo solutions & check closed-bead reflect/solution coverage |

Load [references/modes.md](references/modes.md) for full companion-path resolution, flags, and operational caveats.

## Mode 1: `synthesize` (Auto-Memory Graduation, `sweep`, `query`)

- Run from `$PROJECT_DIR`: `uv run --project "$INTERMEM_DIR" python -m intermem --project-dir . --validate --json` (`--validate`, `--no-validate`, `--validate-only`, `--project-root`, `--max-candidates N`, `--dry-run`).
- **Actual CLI behavior:** Default and `--dry-run` runs record snapshots and emit counts only (`candidates_count`, `promoted_count: 0`, `candidates_deferred`) without listing candidate text or promoting. Read auto-memory files (or run `query --search/--topics/--demoted`) to review entries with the user before updating `AGENTS.md` (architecture/facts) or `CLAUDE.md` (Claude tool config only).
- **Do NOT blindly pass `--auto-approve`:** it promotes *all* candidates unconditionally to the first target doc with no selective approval; require explicit user sign-off first.
- **`sweep` warning:** `sweep --project-dir .` mutates promoted files in place with **no `--dry-run`**.

## Mode 2: `tidy` (Housekeep `MEMORY.md`)

Preview first from `$PROJECT_DIR`: `uv run --project "$INTERMEM_DIR" python -m intermem tidy --project-dir . --json` (`--budget 120`, `--section-threshold 15`; protects `## Quick Reference` and `## Topic Files`). Re-run with `--apply` only after review.

## Mode 3: `live-state` (Inspect Live Handoff Context)

Run from `$PROJECT_DIR`:
`uv run --project "$INTERMEM_DIR" python -m intermem live-state <note.md> [--bead-prefix <pfx>] [--bd-dir <tracker-root>] [--waits <waits.json>] [--out <report.md>]`
Never modifies `<note.md>`; prints Markdown live values for operator comparison (no pass/fail verdicts).

## Mode 4: `recall` (Retrieve Solutions & Patterns)

1. If qmd MCP is available, call **`query`** (`searches`, `collections`, `limit`) against `docs/solutions`.
2. **Fallback (on any qmd error, absence, or empty hit):** keyword-scan `docs/solutions/**/*.md` (excluding `INDEX.md`, `critical-patterns.md`, `search-surfaces.md`, `archive/`). Check `${INTERKNOW_ROOT}/config/knowledge/*.md` only if `docs/solutions/` has no matches.
3. Rank top 5 by recent `lastConfirmed` and `provenance: independent` over `primed`.

## Mode 5: `index` & `audit`

See [references/modes.md](references/modes.md). Legacy `index-solutions.sh` expects the older `hub/ plugins/ services/ infra/ docs/` layout and may fail on `interverse/`/`apps/` layouts — fall back to direct `*/docs/solutions/*.md` scanning and never auto-commit generated indexes.

## Legacy Compatibility

Supersedes `intermem:synthesize`, `intermem:tidy`, `interknow:recall`, and `interlearn:interlearn`. Use `clavain:engineering-docs` to author new solution docs.
