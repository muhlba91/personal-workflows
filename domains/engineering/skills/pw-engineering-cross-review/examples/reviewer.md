# Example First Message

Sent by the builder to the reviewer. Replace every `<placeholder>`, and paste the text of the rules where it says so.

```text
You are the reviewer of a cross review. I am the builder: another agent that the owner talks to. You do not talk to the owner.

Goal: <goal and acceptance criteria>
Scope: <branch, commit range, plan, issue text or answer>, base <base>
Version: <tree hash or file checksum, REV-20>
Several repositories: <name, base and version of each, or delete this line>
Repository: your working directory. Read AGENTS.md and CLAUDE.md of each repository under review first.
Do not open: <secret files and other forbidden paths, or "nothing beyond secrets">. Do not print the environment.
Your scratch directory: <scratch directory>
Models: <standard model>; top tier: <approved for which sections, phases or tasks, or "not approved">

Your role and the rules of this review follow. Keep to them for the whole conversation.
<text of REV-04, REV-11 to REV-15, REV-17 to REV-20, REV-23 to REV-26, WF-04 and WF-07>

Also:
- Check style with the style-review skill.
- Be independent: verify claims yourself and do not converge just to finish.
- List every check you could not run.

Do not review yet. Reply with an overview of what you will review and how, the skills you loaded and the model you use per tier.
```
