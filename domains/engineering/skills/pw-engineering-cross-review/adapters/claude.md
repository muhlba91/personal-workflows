# Reviewer: Claude Code

Checked with version 2.1.358.

| Topic | Behavior |
| --- | --- |
| Detect | `claude --version` succeeds |
| Call | `claude -p --output-format json --permission-mode manual`, the message on stdin (10 MB at most) |
| Resume | `--resume <session_id>`; an unknown ID exits 1 with `No conversation found` in the log |
| Model | `--model <model>`; `sonnet` for the `standard` tier |
| Reply | `result`, preceded by `earlier_results` when background work started another turn |
| Denials | listed in `permission_denials` of the reply |

## Permissions

`manual` mode has nobody to ask in a headless run, so a tool that no rule allows is denied: a file write is refused. Allow rules, hooks and MCP servers of the Claude Code settings still apply, so keep write and push rules out of them for the reviewed repository. For copies and builds, add allow rules that cover only `~/.cache/personal-workflows/pw-engineering-cross-review/` and temporary directories.

Never use `--dangerously-skip-permissions` or the `bypassPermissions` mode.

## Limits

- A call has no overall time limit; stop it when the owner asks or it runs far beyond 60 minutes.
- Background subagents that run longer than `CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS` are stopped; the script sets it to 60 minutes unless already set, and fails the call when that happens.
