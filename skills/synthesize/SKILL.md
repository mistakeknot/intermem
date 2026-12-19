---
name: memory-synthesis
description: Deprecated compatibility shim redirecting to intermem:aleph-memory (synthesize mode).
---

# Memory Synthesis (Compatibility Shim)

> **Deprecated:** `intermem:synthesize` has been consolidated into **`intermem:aleph-memory`** (`synthesize` mode). Load and follow `intermem:aleph-memory` instead.

## Canonical Target

- **Primary skill:** `intermem:aleph-memory` (`synthesize` / `sweep` / `query` / `live-state`)

## Minimal Inline Fallback

From `$PROJECT_DIR`, run `uv run --project "${CLAUDE_PLUGIN_ROOT}" python -m intermem --project-dir . --validate --json` (records snapshots and returns candidate counts; inspect auto-memory files before promoting, and do not pass `--auto-approve` without explicit user sign-off).
