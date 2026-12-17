# Checkpoint & Rollback Architecture

## Overview
The `sandbox_rollback.py` engine guarantees zero-corruption execution of risky agent instructions.

## Operational Flow
1. **Detection**: Determines if the target is a Git repository or standard directory.
2. **Snapshot**: Commits current git state or creates an isolated directory mirror.
3. **Execution**: Runs user-defined validation or transformation commands in a subprocess.
4. **Assertion Evaluation**: Inspects exit codes.
   - Exit code `0`: Persists changes, purges temporary backup mirrors.
   - Non-zero exit code: Instantly reverts worktree via `git reset --hard` or recursive file restore, returning the workspace to pristine pre-execution health.
