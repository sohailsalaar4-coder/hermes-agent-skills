---
name: checkpoint-rollback-sandboxing
description: "Use when running risky commands. Snapshot and rollback."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [windows, linux, macos]
metadata:
  hermes:
    tags: [agent, skill, automation, advanced]
---

# Checkpoint and Rollback Sandboxing

## Overview
Automatically snapshots local files and git worktrees before destructive commands with deterministic revert.

## Procedure
1. Initialize the capability pre-check.
2. Execute primary action within safety bounds.
3. Validate output and handle error recovery or rollback if necessary.

## Pitfalls
- Ensure strict context and token budget management.
- Always verify validation assertions before committing state changes.
