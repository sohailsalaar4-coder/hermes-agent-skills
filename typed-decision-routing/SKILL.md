---
name: typed-decision-routing
description: "Use before agent steps. Run confidence scoring and routing."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [windows, linux, macos]
metadata:
  hermes:
    tags: [agent, skill, automation, advanced]
---

# Typed Decision & Confidence Routing

## Overview
Calls a fast classifier before execution to route auto-execute, retry, or human approval.

## Procedure
1. Initialize the capability pre-check.
2. Execute primary action within safety bounds.
3. Validate output and handle error recovery or rollback if necessary.

## Pitfalls
- Ensure strict context and token budget management.
- Always verify validation assertions before committing state changes.
