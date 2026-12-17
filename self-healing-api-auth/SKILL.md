---
name: self-healing-api-auth
description: "Use on API errors or expired tokens. Repair and retry requests."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [windows, linux, macos]
metadata:
  hermes:
    tags: [agent, skill, automation, advanced]
---

# Self-Healing API & Auth Token Refresh

## Overview
Detects expired tokens and schema drift, repairs request wrappers, and retries automatically.

## Procedure
1. Initialize the capability pre-check.
2. Execute primary action within safety bounds.
3. Validate output and handle error recovery or rollback if necessary.

## Pitfalls
- Ensure strict context and token budget management.
- Always verify validation assertions before committing state changes.
