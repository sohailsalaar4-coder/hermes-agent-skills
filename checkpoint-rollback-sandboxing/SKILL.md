---
name: checkpoint-rollback-sandboxing
description: "Use when running risky code modifications. Automated snapshot and revert script."
version: 2.0.0
author: Hermes Agent
license: MIT
platforms: [windows, linux, macos]
metadata:
  hermes:
    tags: [rollback, safety, git, destructive, production]
---

# Checkpoint and Rollback Sandboxing (Production Module)

## Overview
Provides a production-grade automated sandbox wrapper (`scripts/sandbox_rollback.py`) that snapshots state (git or zip archive), executes arbitrary shell commands or code modifications, runs validation checks (pytest/syntax), and automatically rolls back on failure.

## Quick Start
```bash
python scripts/sandbox_rollback.py --target . --command "pytest tests/"
```

## Included Components
- `scripts/sandbox_rollback.py`: The atomic snapshot & rollback execution engine.
- `references/implementation.md`: Architecture and error recovery specifications.
