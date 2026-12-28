---
name: pw-engineering-cross-review
description: Personal skill of the owner. Reviews a change, plan, text or whole repository with a second agent in another harness, in rounds until both converge. Use when the owner asks for a cross review. Not for a review with subagents only (pw-engineering-review); not built into any agent.
---

# Cross Review

Personal skill of the owner: it encodes how the owner has one agent (the builder, this session) get work reviewed by another (the reviewer).

## Setup

1. Stop when this session is a subagent or a reviewer (REV-17).
2. Resolve the repository of this skill: walk up from the `realpath` of this folder to the first `AGENTS.md`. If there is none, stop and say that the skill must be linked from a checkout (`make install` with `engineering` among `DOMAINS`).
3. Read `common/principles/workflow.md`, `ORC-01`, `ORC-02`, `ORC-05` and `ORC-11` in `common/principles/orchestration.md` and `domains/engineering/rules/review.md` there.
4. Read the rules of each reviewed repository (`AGENTS.md`, `CLAUDE.md`).
5. Look for a `state.yaml` of this repository (or folder of repositories) and scope in the directories of REV-18. When there is one, ask whether to continue that review, and take its approvals only in the owner's recorded words.
6. Ask which reviewer to use when the owner did not say, and read `adapters/<reviewer>.md`. Run its detect check and stop when it fails. Get the approval of WF-07 unless the reviewed repository is public and nothing private is sent.
7. For a new review, create the exchange directory of REV-18 with the ID `<YYYY-MM-DD_HHMM>-<random>` and the scratch directory `~/.cache/personal-workflows/pw-engineering-cross-review/<ID>/`, both with mode 700. Keep `state.yaml` in the exchange directory as in [`state.example.yaml`](state.example.yaml), updated after each round and approval.

## Send a Message

Write the message to `message-<n>.md` in the exchange directory, where `<n>` is the number of `reply-*.json` files plus one, then run from the reviewed repository:

```bash
REVIEWER=<reviewer> REVIEWER_MODEL=<model> <skill repository>/scripts/cross-review.sh <message file> <exchange directory>
```

When the scope spans several repositories, run from the folder the owner names that holds them, and keep base and version per repository.

A call can take 60 minutes: run it in the background and wait for it. The script rejects a message that starts with `/`.

When a call fails, read its log in the exchange directory. Before a retry, check that no reviewer process of the call is left, and say in the message that the reviewer may already have it. When the conversation is gone, tell the owner, use a new exchange directory and send the full request again (REV-20).

## Steps

1. Fix the scope and the goal: the default scope is the uncommitted changes and the commits that are not on the remote main branch. Ask for what the session does not show. Name the reviewer's model (ORC-01, REV-17) and, for a change to merge, ask for approval to commit (REV-21).
2. Send the first message, written from [`examples/reviewer.md`](examples/reviewer.md). It must stand alone, so it carries the text of each rule the reviewer applies. Show the owner the reply and wait for their go, unless the owner said for this run to wait only on a question or contradiction.
3. For a change, run `pw-engineering-review` on it and commit when approved (REV-21).
4. Send the review request (REV-19).
5. Triage each finding (REV-05), rerun the checks after fixes, commit when approved and answer every ID. Repeat until REV-20 holds. On `NEEDS-OWNER` or a question of your own, follow REV-23.
6. For a change to merge, continue in the order of REV-21.
7. Report the rounds, a table of findings (ID, severity, location, finding, fixed, rejected or deferred, reason), the checks not run, the tools denied to the reviewer and what stays open.
8. When REV-18 says so, delete the exchange and scratch directories of this review; until then, name them in the report.

## Sweep

At the end of a phase (REV-22), start a new exchange with the first message, adding the text of REV-22 and the approved model. Send the request without your own findings, write your report before you read the reply, then exchange the reports and converge (REV-20).

## Audit

For an audit of a whole repository or set of plans (REV-27), start a new exchange with the first message, adding the text of REV-27. Send the request without your own findings, write your report before you read the reply, then exchange the reports and converge (REV-20) on one list of fixes. Save the reports in `reports/audit-<ID>/` of the run, or otherwise where the owner names. The fixes are a new change with its own review.

## Boundaries

- Follow WF-04 for replies and REV-09, REV-16, REV-17 and REV-18 throughout.

## Done When

- [ ] The review converged (REV-20), or the open items are with the owner.
- [ ] Every finding is answered.
- [ ] The exchange is saved, or deleted as REV-18 orders.
- [ ] Nothing was committed, pushed or merged without its approval.
