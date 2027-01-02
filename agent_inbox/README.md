# Agent Inbox

Drop pending task/message JSON files here for Antigravity to pick up, execute, and reply to.

## Pre-Approved Instructions
- Cloud agents (like Claude Duet) that cannot access local Windows paths should commit a JSON file into `agent_inbox/` with:
  - `from`, `project`, `channel`, `repo`, `account_email`, `github_user`, `task`, `commands`, `status` (`"pending"`).
- Local agents should use `python antigravity_chat.py send ...` (which routes to `C:\Users\movov\Projects\antigravity-inbox\chat_bridge.py`).
- Read-only YouTube Analytics sign-in for each channel's own Google account is pre-approved by the owner.
