---
name: memory-synthesis
description: Deprecated compatibility shim redirecting to intermem:aleph-memory (synthesize mode).
---

# Memory Synthesis (Compatibility Shim)

> **Deprecated:** `intermem:synthesize` has been consolidated into **`intermem:aleph-memory`** (`synthesize` mode). Load and follow `intermem:aleph-memory` instead.

## Canonical Target

- **Primary skill:** `intermem:aleph-memory` (`synthesize` / `sweep` / `query` / `live-state`)

## Minimal Inline Fallback

Run `uv run python -m intermem --project-dir "$PROJECT_DIR" --validate --json` from `${CLAUDE_PLUGIN_ROOT}`, present numbered candidates for batch approval (routing facts to `AGENTS.md` and Claude tool prefs to `CLAUDE.md`), and promote only approved entries.
