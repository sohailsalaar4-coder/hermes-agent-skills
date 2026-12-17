---
name: multi-agent-merge-resolver
description: "Use for parallel edits. Resolve git merge conflicts across agents."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [windows, linux, macos]
metadata:
  hermes:
    tags: [agent, skill, automation, advanced]
---

# Multi-Agent Diff & Merge Conflict Resolution

## Overview
Coordinates parallel subagents in isolated worktrees, resolves merge conflicts, and runs tests.

## Procedure
1. Initialize the capability pre-check.
2. Execute primary action within safety bounds.
3. Validate output and handle error recovery or rollback if necessary.

## Pitfalls
- Ensure strict context and token budget management.
- Always verify validation assertions before committing state changes.
