# Reviewer: Antigravity CLI

Checked with version 1.6.4.

| Topic | Behavior |
| --- | --- |
| Detect | `agy --version` succeeds |
| Call | `agy --output-format json --print-timeout 60m`, the message on stdin and no `-p` |
| Resume | `--conversation <conversation_id>`; an unknown ID fails the call |
| Model | `--model <model>`; a model of the `standard` tier from `agy models` |
| Reply | `response`, with `status` `SUCCESS` |
| Denials | noted on stderr; a denied tool still exits 0 |

## Permissions

Allow and deny rules are in `~/.gemini/antigravity-cli/settings.json`. With sandboxed auto-run (`toolPermission` `proceed-in-sandbox`), a headless run writes files in the working directory without asking. Do not count on the settings to keep the reviewer read-only.

Never use `--dangerously-skip-permissions`.
