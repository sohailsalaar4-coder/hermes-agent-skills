---
name: headless-accessibility-nav
description: "Use for web automation. Navigate SPA and auth walls via a11y trees."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [windows, linux, macos]
metadata:
  hermes:
    tags: [agent, skill, automation, advanced]
---

# Headless State-Machine Web Navigation

## Overview
Navigates complex SPAs and auth walls using accessibility snapshots rather than fragile CSS selectors.

## Procedure
1. Initialize the capability pre-check.
2. Execute primary action within safety bounds.
3. Validate output and handle error recovery or rollback if necessary.

## Pitfalls
- Ensure strict context and token budget management.
- Always verify validation assertions before committing state changes.
