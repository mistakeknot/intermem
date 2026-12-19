---
name: aleph-memory
description: Unified memory & institutional-knowledge lifecycle — synthesize stable auto-memory facts, tidy MEMORY.md, verify live handoff state (live-state), recall solutions, and index/audit cross-repo docs/solutions; supersedes intermem:{synthesize,tidy}, interknow:recall, and interlearn.
---

# Aleph Memory — Synthesis, Tidy, Live-State & Knowledge Recall

Manage durable agent memory and institutional knowledge across five deterministic modes — **`synthesize`**, **`tidy`**, **`live-state`**, **`recall`**, and **`index` / `audit`** — while keeping `clavain:engineering-docs` as the canonical writer for new solved-problem writeups.

## Mode Selection

| Mode | Command / Backing Engine | Purpose |
|---|---|---|
| **`synthesize`** (default) | `uv run python -m intermem --project-dir <dir> --validate --json` | Graduate auto-memory facts stable across 3+ snapshots into `AGENTS.md`/`CLAUDE.md` with batch user approval; also supports `sweep` and `query` |
| **`tidy`** | `uv run python -m intermem tidy --project-dir <dir> [--apply]` | Extract oversized `MEMORY.md` sections (`>15` lines, budget `120`) into linked topic files and detect stale counts |
| **`live-state`** | `uv run python -m intermem live-state <note> [--bead-prefix ...] [--bd-dir ...]` | Non-destructively verify handoff notes against live Beads/git/filesystem/wait state without editing the note |
| **`recall`** | `qmd:vsearch` (fallback: keyword scan over `docs/solutions/**/*.md`) | Retrieve relevant institutional patterns before reviews or debugging |
| **`index` / `audit`** | `interlearn` `scripts/index-solutions.sh` + workspace `bd` 1.1+ | Rebuild cross-repo `docs/solutions/index.json`, search across modules, and audit closed-bead reflect coverage |

Resolve `INTERMEM_DIR` portably (never hardcode machine paths):

```bash
INTERMEM_DIR="${CLAUDE_PLUGIN_ROOT:-$(find "${HOME}/.claude/plugins/cache" -path '*/intermem/*/pyproject.toml' -not -path '*/tests/*' -printf '%h\n' 2>/dev/null | sort -V | tail -1)}"
```

## Mode 1: `synthesize` (Graduate Auto-Memory → `AGENTS.md` / `CLAUDE.md`)

1. Run `(cd "$INTERMEM_DIR" && uv run python -m intermem --project-dir "$PROJECT_DIR" --validate --json)`.
   - Flags: `--validate` (filter deleted-file citations), `--no-validate`, `--validate-only` (check already-promoted entries), `--project-root <path>`, `--max-candidates N` (default 10, `0`=unlimited), `--dry-run`.
   - Maintenance subcommands: `sweep` (re-validate, apply decay, demote stale) and `query [--search <kw> | --topics | --demoted]`.
2. **First run:** Records baseline `.intermem/stability.jsonl` with 0 promotions; re-run after 3+ snapshots.
3. **Batch approval:** Present numbered candidates grouped by target file (`AGENTS.md` for architecture/workflows/facts; `CLAUDE.md` for Claude Code tool preferences only; default to `AGENTS.md` when unsure) before promoting and pruning.

## Mode 2: `tidy` (Housekeep `MEMORY.md`)

1. Always preview first: `(cd "$INTERMEM_DIR" && uv run python -m intermem tidy --project-dir "$PROJECT_DIR" --json)`.
2. Review proposed section extractions (`--budget 120`, `--section-threshold 15`; protects `## Quick Reference` and `## Topic Files`) and stale-count drift findings.
3. Apply only after review: re-run with `--apply`.

## Mode 3: `live-state` (Verify Handoff Notes Against Live Reality)

Run `(cd "$INTERMEM_DIR" && uv run python -m intermem live-state <note.md> [--bead-prefix <pfx>] [--bd-dir <tracker-root>] [--waits <waits.json>] [--out <report.md>] [--json])`.
- Never modifies `<note.md>`. Reports verified vs drifted bead states, paths, and waits before resuming a handoff.

## Mode 4: `recall` (Retrieve Solutions & Patterns)

1. Check `qmd:status`; if available, run `qmd:vsearch query="<topic>" path="docs/solutions" top_k=10`. Otherwise keyword-scan `docs/solutions/**/*.md` (excluding `INDEX.md`, `critical-patterns.md`, `search-surfaces.md`, and `archive/`).
2. Fall back to `config/knowledge/*.md` only if `docs/solutions/` returns no matches.
3. Rank by recency (`lastConfirmed`) and `provenance: independent` over `primed`; present top 5 concise findings.

## Mode 5: `index` & `audit` (Cross-Repo Solutions & Reflect Coverage)

- **Index:** Run `bash "$INTERLEARN_ROOT/scripts/index-solutions.sh" "$MONOREPO_ROOT"` (never auto-commit generated `docs/solutions/INDEX.md` or `index.json`).
- **Search:** Query `docs/solutions/index.json` (tag > title > path), falling back to full-text grep across `*/docs/solutions/*.md`.
- **Reflect audit:** From the workspace Beads tracker root (`bd` 1.1+), compare `bd list --status=closed` against `bd state "<bead-id>" sprint_artifacts` (`reflect`) and `index.json` bead mentions; report uncovered closed beads.

## Legacy Compatibility

Supersedes `intermem:synthesize`, `intermem:tidy`, `interknow:recall`, and `interlearn:interlearn`. For documenting a newly solved problem, use `clavain:engineering-docs` (supersedes deprecated `interknow:compound`).
