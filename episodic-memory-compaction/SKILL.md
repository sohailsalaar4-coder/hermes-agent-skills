---
name: episodic-memory-compaction
description: "Use when distilling long debugging sessions into concise rules. Automated memory compactor."
version: 2.0.0
author: Hermes Agent
license: MIT
platforms: [windows, linux, macos]
metadata:
  hermes:
    tags: [memory, compaction, debugging, lessons, production]
---

# Cross-Session Episodic Memory Compaction (Production Module)

## Overview
Provides a production-grade session compactor (`scripts/memory_compactor.py`) that analyzes verbose execution logs or session transcripts, distills failed debugging trajectories into concise structured lessons, and appends them to your persistent knowledge base.

## Quick Start
```bash
python scripts/memory_compactor.py --transcript session.log --output lessons.md
```
