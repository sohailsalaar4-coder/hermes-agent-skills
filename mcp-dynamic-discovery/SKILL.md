---
name: mcp-dynamic-discovery
description: "Use when mounting MCP tools. Dynamically discover and load schemas on demand."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [windows, linux, macos]
metadata:
  hermes:
    tags: [agent, skill, automation, advanced]
---

# Dynamic MCP Server Discovery & On-Demand Schema Loading

## Overview
Searches MCP registries and mounts only needed tool schemas to prevent context rot.

## Procedure
1. Initialize the capability pre-check.
2. Execute primary action within safety bounds.
3. Validate output and handle error recovery or rollback if necessary.

## Pitfalls
- Ensure strict context and token budget management.
- Always verify validation assertions before committing state changes.
