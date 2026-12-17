---
name: episodic-memory-compaction
description: "Use when compacting sessions. Distill long debugging into rules."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [windows, linux, macos]
metadata:
  hermes:
    tags: [agent, skill, automation, advanced]
---

# Cross-Session Episodic Memory Compaction

## Overview
Distills long session transcripts into structured lessons learned and SKILL.md patches.

## Procedure
1. Initialize the capability pre-check.
2. Execute primary action within safety bounds.
3. Validate output and handle error recovery or rollback if necessary.

## Pitfalls
- Ensure strict context and token budget management.
- Always verify validation assertions before committing state changes.
