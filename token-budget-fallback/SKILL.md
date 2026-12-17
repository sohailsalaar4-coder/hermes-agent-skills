---
name: token-budget-fallback
description: "Use on context saturation or HTTP 429. Cascade model fallbacks."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [windows, linux, macos]
metadata:
  hermes:
    tags: [agent, skill, automation, advanced]
---

# Token-Budget & Rate-Limit Fallback Cascade

## Overview
Monitors context windows and HTTP rate limits to failover across model tiers seamlessly.

## Procedure
1. Initialize the capability pre-check.
2. Execute primary action within safety bounds.
3. Validate output and handle error recovery or rollback if necessary.

## Pitfalls
- Ensure strict context and token budget management.
- Always verify validation assertions before committing state changes.
