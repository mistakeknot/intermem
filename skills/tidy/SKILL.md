---
name: memory-tidy
description: Deprecated compatibility shim redirecting to intermem:aleph-memory (tidy mode).
---

# Memory Tidy (Compatibility Shim)

> **Deprecated:** `intermem:tidy` has been consolidated into **`intermem:aleph-memory`** (`tidy` mode). Load and follow `intermem:aleph-memory` instead.

## Canonical Target

- **Primary skill:** `intermem:aleph-memory` (`tidy` mode)

## Minimal Inline Fallback

Preview with `uv run python -m intermem tidy --project-dir "$PROJECT_DIR" --json` (`--budget 120`, `--section-threshold 15`), inspect extracted sections and stale-count drift, then run with `--apply` after review.
