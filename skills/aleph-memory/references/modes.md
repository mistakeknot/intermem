# Aleph Memory — Mode Details & Operational Caveats

## Resolving Optional Companion Plugin Paths

```bash
INTERMEM_DIR="${CLAUDE_PLUGIN_ROOT:-$(find "${HOME}/.claude/plugins/cache" -path '*/intermem/*/pyproject.toml' -not -path '*/tests/*' -printf '%h\n' 2>/dev/null | sort -V | tail -1)}"
INTERKNOW_ROOT="$(find "${HOME}/.claude/plugins/cache" -path '*/interknow/*/config/knowledge' -printf '%h/..\n' 2>/dev/null | sort -V | tail -1)"
INTERLEARN_ROOT="$(find "${HOME}/.claude/plugins/cache" -path '*/interlearn/*/scripts/index-solutions.sh' -printf '%h/..\n' 2>/dev/null | sort -V | tail -1)"
MONOREPO_ROOT="$(git rev-parse --show-toplevel 2>/dev/null || pwd)"
```

## `synthesize` Real CLI Behavior & Follow-Up

- Running `uv run --project "$INTERMEM_DIR" python -m intermem --project-dir . --validate --json` records a stability snapshot in `.intermem/stability.jsonl` (first run is baseline-only with 0 promotions) and returns JSON counts (`total_entries`, `stable_entries`, `candidates_count`, `promoted_count`, `candidates_deferred`).
- The CLI currently does **not** print individual candidate bodies for selective approval; passing `--auto-approve` promotes all eligible candidates to the first target doc (`AGENTS.md`) without per-item filtering. Review auto-memory files directly with the user before promoting, or inspect stored entries with `query --search <kw>`, `query --topics`, or `query --demoted`.
- `sweep` (`python -m intermem sweep --project-dir .`) re-validates citations, applies decay, and demotes stale entries **in place** with no `--dry-run` flag.

## `live-state` Behavior

- Always invoke from `$PROJECT_DIR` with `uv run --project "$INTERMEM_DIR"` so relative paths (`./AGENTS.md`, `<note.md>`, `--out`) resolve against `$PROJECT_DIR`, not the plugin directory.
- `live-state` prints a Markdown list of current live values for referenced beads, git refs, files, and waits. It intentionally avoids pass/fail verdicts and never modifies `<note.md>`.

## `recall` via qmd 2.x

- Use the qmd MCP `query` tool (`searches`, `collections`, `limit`).
- If `qmd` is absent, returns an error, or returns 0 hits, fall back immediately to scanning `docs/solutions/**/*.md` (excluding `INDEX.md`, `critical-patterns.md`, `search-surfaces.md`, and `archive/`). Check `${INTERKNOW_ROOT}/config/knowledge/*.md` only if `docs/solutions/` has no matches.

## `index` & `audit` Caveats

- Legacy `interlearn/scripts/index-solutions.sh` scans `hub/ plugins/ services/ infra/ docs/` and exits non-zero if expected directories are absent (e.g., `interverse/`/`apps/` monorepo layouts). If it fails, scan `*/docs/solutions/*.md` directly and never auto-commit generated index files.
- For reflect audits (`bd list --status=closed` from the workspace tracker root), note that many historical beads do not populate `sprint_artifacts`; check `docs/solutions/` bead frontmatter and commit logs alongside `bd state <id> sprint_artifacts`.
