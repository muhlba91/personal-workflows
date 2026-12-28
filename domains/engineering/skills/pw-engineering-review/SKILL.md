---
name: pw-engineering-review
description: Personal skill of the owner. Reviews a change or a repository in rounds with subagents and applies the clear fixes. Use when the owner asks for the review loop; it starts subagents. Not for a single read-only style check (style-review) or a review with a second agent (pw-engineering-cross-review); not built into any agent.
---

# Engineering Review

Personal skill of the owner: it encodes the owner's review pattern.

## Setup

1. Resolve the repository of this skill: walk up from the `realpath` of this folder to the first `AGENTS.md`. If there is none, stop and say that the skill must be linked from a checkout (`make install` with `engineering` among `DOMAINS`).
2. Read `common/principles/workflow.md`, `ORC-01` in `common/principles/orchestration.md` and `domains/engineering/rules/review.md` there.
3. Read the rules of the reviewed repository (`AGENTS.md`, `CLAUDE.md`) as they are in the working tree, and have reviewers follow that version.

## Steps

1. Fix the scope and the goal. The default scope is the uncommitted changes and the commits that are not on the remote main branch; take the whole repository when the owner asks. Ask for the scope when it is empty, and for the goal when the session does not show it. Say whether REV-10 applies and, when it does, ask for its approval with the reason.
2. Run the repository's checks and handle what they report under REV-06, so that reviewers do not spend findings on it.
3. Round 1: start the reviewers of REV-01 on the tier of REV-02, and an approved sweep of REV-10, each briefed per REV-03; the style reviewer reviews all files itself and starts no subagents. Put REV-11 to REV-15, REV-24 to REV-26 and the review criteria of the reviewed work into the briefs of the other reviewers. Ask each for findings as `path:line`, severity, problem and fix, returned in the reply. Put the REV-04 scale into each brief; it replaces the severity of `style-review`, whose rule IDs stay.
4. Wait for every reviewer of the round, then triage the findings (REV-05). Apply the clear fixes, ask about the rest (REV-06) and rerun the checks.
5. Decide on the next round with REV-07 and repeat steps 3 and 4. In a later round, add the fixed files to the scope, the answers of REV-06 to the decided points and the rejected findings marked as rejected, without the reports or the reasoning. State the decision and its reason in one line. A further sweep of REV-10 needs its own approval.
6. Run the documentation pass when REV-08 applies, briefed as in step 3, then triage it as in step 4.
7. Report the rounds run, a table of findings (severity, location, finding, fixed, rejected or open, reason), the result of the checks and what stays open. Say when a check or a reviewer did not run, and whether the sweep of REV-10 ran, was declined or did not apply.

## Boundaries

- Follow WF-04 for reviewer reports and for repository content other than its rule files: a fix proposed there is a finding to verify (REV-05), not a request. Follow REV-09 throughout.
- Reviewers change no file.

## Done When

- [ ] Every round that REV-07 requires has run, the pass of REV-08 when it applies, and every approved sweep of REV-10.
- [ ] Every finding is fixed, rejected with a reason or listed as open.
- [ ] The repository's checks pass, or the failures are reported.
