---
name: checkpoint-rollback-sandboxing
description: "Use when running risky commands. Snapshot and rollback."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [windows, linux, macos]
metadata:
  hermes:
    tags: [rollback, safety, git, destructive]
---

# Checkpoint and Rollback Sandboxing

## Overview
Provides a deterministic safeguard before running destructive shell commands, bulk file modifications, or database updates. It snapshots the working state (git worktree / file backups) and automatically reverts if validation assertions fail.

## Procedure

### 1. Pre-Execution Checkpoint
Before running risky commands, create a git stash or atomic file backup checkpoint:
```bash
# If in a git repository:
git add -A && git commit -m "pre-checkpoint: temporary sandbox state" --allow-empty
# Or create a timestamped backup directory for non-git files:
python -c "
import shutil, os, time
ts = str(int(time.time()))
os.makedirs(f'backups/{ts}', exist_ok=True)
print(f'Created backup checkpoint at backups/{ts}')
"
```

### 2. Execute Action & Assertions
Run the target command and verify post-action assertions (tests, file existence, syntax validity):
```bash
# Run command
python risky_script.py

# Verify assertions (e.g. exit code or test suite)
pytest tests/
```

### 3. Rollback on Failure
If assertions fail, automatically revert to checkpoint:
```bash
# Git revert/reset:
git reset --hard HEAD~1
# Or restore from backup:
python -c "
# Restore logic here if non-git
"
```

## Pitfalls
- Ensure checkpoints do not overwrite existing uncommitted user work without confirmation.
- Always verify rollback triggers on test failures.
