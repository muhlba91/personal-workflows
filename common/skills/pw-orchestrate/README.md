# Orchestrate

Personal skill of the owner: plans, runs, pauses, resumes and closes long multi-step work with subagents. The flow is in [`SKILL.md`](SKILL.md); the rules are `ORC-01` to `ORC-13` in [`../../principles/orchestration.md`](../../principles/orchestration.md).

## Requirements

- An agent that can start subagents
- The `style-write` and `style-review` skills of the style guide, installed
- `make install` with `common`, and with `engineering` for the default review (`pw-engineering-review`)
- Write access to `~/.local/state/personal-workflows/`; in agy, add it with `--add-dir` or a permission rule

## Run

```text
Run pw-orchestrate: <goal>.
Run pw-orchestrate list.
Run pw-orchestrate resume <id>.
Run pw-orchestrate pause.
Run pw-orchestrate close.
```

An example kickoff prompt with phase gates is in [`examples/kickoff.md`](examples/kickoff.md).

## Known Limits

- The rules are instructions, not enforcement.
- The skill cannot clear or compact its own session.
- Which model a tier alias runs depends on the agent.
- One session per run; there is no lock.
