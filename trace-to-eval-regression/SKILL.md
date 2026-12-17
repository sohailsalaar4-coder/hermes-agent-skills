---
name: trace-to-eval-regression
description: "Use after user corrections. Turn failures into CI eval tests."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [windows, linux, macos]
metadata:
  hermes:
    tags: [agent, skill, automation, advanced]
---

# Trace-to-Eval Regression Generation

## Overview
Turns production correction trajectories into deterministic unit tests and CI eval cases.

## Procedure
1. Initialize the capability pre-check.
2. Execute primary action within safety bounds.
3. Validate output and handle error recovery or rollback if necessary.

## Pitfalls
- Ensure strict context and token budget management.
- Always verify validation assertions before committing state changes.
