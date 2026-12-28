# Changelog

One line per change to the rules: date, rule ID, what changed. Retired IDs are in `common/retired.txt`.

## 2026-12-28

- `REV-24` to `REV-26`: new review criteria for user feedback, user interfaces and time.
- `REV-27`: new audit mode of the cross review.
- `REV-05`, `REV-12`: check fixes against the normal case and tests against a later clock.
- `REV-14`: user feedback moved to `REV-24`.
- `REV-01`, `REV-19`: reviewers also check `REV-24` to `REV-26`.
- `REV-17`: the first message names the files the reviewer must not open.
- `ORC-11`: a run may approve force-pushes, with their history rewrite, to its own unmerged branches; a push approval may name the branches of an approved plan.
- `pw-orchestrate`: example kickoff prompt with approvals and gates.
- `pw-engineering-cross-review`: audit mode, several repositories, optional wait after the overview.

## 2026-12-27

- `REV-16` to `REV-23`: new cross review rules.
- `REV-09`: a cross review commits, pushes and merges in its own order, each with approval.
- `ORC-08`: the cross review is a review process.
- `WF-07`: private content may go to the provider of an approved cross reviewer.
- `WF-05`: a cross review keeps its scratch until REV-18 deletes it.

## 2026-12-19

- `REV-01`: a third reviewer for security on large or security-relevant changes.
- `REV-03`: the brief carries the review criteria of the reviewed work.
- `REV-10`: top-tier sweep for critical changes, each pass approved with a reason.
- `REV-11` to `REV-15`: new review criteria.

## 2026-12-16

- `ORC-01` to `ORC-13`: new orchestration rules.
- `REV-06`: a read-only run phase applies no fixes.
- `REV-02`: reviewer models are named as tiers.
- `WF-07`: private content goes to the provider of the owner's session or into approved text; queries and service calls count as sending.
- `REV-01` to `REV-09`: new engineering review rules.
- `WF-07`: private content may also go to subagent models of the same provider.

## 2026-12-14

- `INV-01`: daily and annual names follow the vendor exemplar.
- `INV-09`, `INV-10`: ignored document types and deferred expiry, moved from the intake skill.
- `WF-03`: the check is judgment; gitleaks covers only part of it.

## 2026-11-25

- Initial rule set: `WF-01` to `WF-07` and `INV-01` to `INV-08`.
