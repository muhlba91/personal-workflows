# Skills

A skill is one task of one domain, or one task that serves every domain.

## Names

- `pw-<domain>-<task>` for a domain skill, in `domains/<domain>/skills/` (`pw-finance-invoice-intake`)
- `pw-<task>` for a cross-domain skill, in `common/skills/`
- `pw` marks a personal skill; the folder name equals the `name` in the front matter

## Write a Skill

1. Create `<skill>/SKILL.md` with front matter `name` and `description`. The description says what the skill does, when not to use it and that it is a personal skill of the owner.
2. Resolve the repository by walking up from the `realpath` of the skill folder to `AGENTS.md`. If there is none, stop and say that the skill must be linked from a checkout (`make install` with the domain, or `common`, among `DOMAINS`).
3. Cite rules by ID. A skill holds no rules.
4. Name connector capabilities, never tools; read the adapter file of each source at run time.
5. End `SKILL.md` with a `## Done When` list.
6. Add a `README.md` with requirements and known limits, and a `state.example.yaml` (or an example of its state file) when the skill keeps state.
7. Add the skill to the index below, the `README.md` table, the domain README (domain skills only) and `llms.txt`.
8. Run `make skills` and `make check`.

## Conventions

- Run outputs are stamped `YYYY-MM-DD_HHMM` from the clock.
- A skill starts subagents only where its text or a rule it cites calls for them, or the owner asks; those it calls for are approved in advance. A rule that requires an approval still applies.
- A skill reads only: `AGENTS.md`, its `SKILL.md`, the rules it cites, each source's file, contract, adapter and content, its domain's config, decisions and output trees, its own state, the example of a missing file, the adapter and example files in its own folder, and the input its domain README names. `pw-orchestrate` also reads its run folders, the work folders of its drafted or approved plan and the earlier sessions and documents of that work.
- Skills of different domains run in parallel; one writer per output tree or repository at a time, except that one `pw-orchestrate` run may give separate files to parallel writers (ORC-07). Sessions are interactive, because approvals need the owner; the reviewer of a cross review runs headless and asks through the builder (REV-23).

## Index

| Skill | Domain | Use |
| --- | --- | --- |
| [`pw-orchestrate`](pw-orchestrate/SKILL.md) | every domain | Run long work with subagents. |
| [`pw-finance-invoice-intake`](../../domains/finance/skills/pw-finance-invoice-intake/SKILL.md) | finance | File invoices from mail and folders. |
| [`pw-engineering-review`](../../domains/engineering/skills/pw-engineering-review/SKILL.md) | engineering | Review in rounds with subagents. |
| [`pw-engineering-cross-review`](../../domains/engineering/skills/pw-engineering-cross-review/SKILL.md) | engineering | Review in rounds with a second agent. |
