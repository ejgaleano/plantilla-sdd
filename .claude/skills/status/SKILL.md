---
name: status
description: Display project status dashboard — Linear issues, SDD feature state, current branch, CI status
user-invocable: true
allowed-tools: Bash(git *) Bash(gh *) Bash(python3 scripts/*)
---

# Project Status

Display a dashboard of the current project state.

## Steps

1. **SDD feature state**: read `feature_list.json` and `progress/current.md`.
   Show the current feature, its status, and whether it's waiting on human
   spec approval.

2. **Linear issues**:
   ```bash
   python3 scripts/linear_client.py list
   ```
   Show all issues grouped by state.

3. **Current branch**:
   ```bash
   git branch --show-current
   ```

4. **Recent commits**:
   ```bash
   git log --oneline -5
   ```

5. **Last CI run**:
   ```bash
   gh run list --limit 1
   ```

6. **Format as dashboard**:
   ```
   ┌──────────────────────────────────────┐
   │     PROJECT STATUS                    │
   ├──────────────────────────────────────┤
   │ Feature: slugify                       │
   │ SDD status: spec_ready (⏸ needs human) │
   │ Branch: feat/ABC-1-...                 │
   │                                        │
   │ Issues:                                │
   │   ABC-1  In Progress  ...              │
   │                                        │
   │ CI: Last run passed (2m ago)           │
   └──────────────────────────────────────┘
   ```

## If an issue ID is provided (`/status ABC-1`)

Show detailed info for that specific issue:
```bash
python3 scripts/linear_client.py get ABC-1
```
Include: state, description, acceptance criteria, linked PRs.
