---
name: pw-orchestrate
description: Personal skill of the owner. Plans, runs, pauses, resumes and closes long multi-step work with subagents, keeping run state in files. Use when the owner asks to orchestrate, list, pause, resume or close a run. Not for a small single task, live incident diagnosis or a review alone (pw-engineering-review); not built into any agent.
---

# Orchestrate

Personal skill of the owner: it encodes how the owner runs long work with subagents.

## Setup

1. Resolve the repository of this skill: walk up from the `realpath` of this folder to the first `AGENTS.md`. If there is none, stop and say that the skill must be linked from a checkout (`make install` with `common` among `DOMAINS`).
2. Read `common/principles/workflow.md` and `common/principles/orchestration.md` there.
3. Without subagents, stop. Without parallel subagents, run one at a time.

Start subagents on the tier of ORC-01, briefed per ORC-06. Reread per ORC-13.

While a required handoff review is not done, `handoff_review_pending` is `true`; after it, set `false` and record the total finished tasks and the plan revision in `handoff_review`.

## Start

1. When the task fits one sitting with nothing to resume, say so and do it without a run.
2. Create the run folder (ORC-09) and `run.json` as in [`run.example.json`](run.example.json): a drafted `title`, `status` `planning`, this `agent` and session, and the current folder in `folders`. When the folder cannot be written, name the fix (a permission rule or an added directory) and stop.
3. Explore as far as the scope needs. Adopt what exists: an earlier session, a plan or handoff document, the rules of each work folder (`AGENTS.md`, `CLAUDE.md`).
4. Check tools, logins, access and signing; list what is missing with the command the owner runs.
5. Write `plan.md` with a header naming this skill, the run folder and "reread after compaction", then the plan of ORC-02. A work folder may be a single file. Get it approved; with local commits, list the already changed paths in the plan. Record the approvals and gates of a kickoff message in it verbatim ([example](examples/kickoff.md)). Then set `status` `active`, `folders` and the final title (at most 80 characters) and print the resume line.

## Loop

1. Mark a task `started`, with its files and the time, before dispatching it.
2. Do a small task inline; give a larger one to an implementer (ORC-06, ORC-07).
3. Record status and one evidence line in `plan.md`, append to `journal.md`, set `next`, save a long result to `reports/`.
4. Record every worktree, branch, background process, container and file outside the work folders in `resources` with its path or process id and start command when created, and remove it when cleaned up.
5. Handle questions and blocks (ORC-05) and new requests (ORC-03); after an approved amendment, set `plan_revision` and `folders` in `run.json`.
6. At a phase end run the checks and the review (ORC-08), update and, when ORC-12 requires, review the handoff, then move the finished phase's task detail to `reports/`, leaving one line.
7. After the last phase, report and ask whether to close.

## Pause

1. In a session that has not loaded the run, resume it first. Wait for or stop running subagents, leaving unfinished tasks `started`, and stop the processes this run started.
2. Write the handoff (done, next, blockers, how to verify), have it reviewed (ORC-12) and delete the run's scratch.
3. Set `status` `paused`, `paused_at` and `next`, print `Run pw-orchestrate resume <id>.` and say when clearing is safe.

## Resume

1. `list`, or `resume` without an ID: show runs that are not closed or dropped, those whose folders contain the current folder first, with title, last pause and next step; the owner picks. `list` stops there; `resume <id>` starts at step 2. Show a missing folder as missing.
2. Read `run.json`, the plan, the handoff and the rules of each work folder; unless the status is `paused`, rebuild the handoff from plan, journal and files. When it is `active`, ask whether the run is open elsewhere. Set `agent` and session.
3. Set a `paused` run `active`. Continue a run without a recorded plan approval at Start step 3, with `status` `planning`. Finish a pending handoff review, list recorded resources that still exist and ask about orphans.
4. Look at what changed since the pause or the last journal entry and rerun the checks before trusting "done". For a task left `started`, look at its owned files, then redo it, or ask when unclear.

## Close

1. Only when the owner says the run is finished or dropped. In a session that has not loaded the run, pick it as in Resume step 1 and do Resume steps 2 and 4 first.
2. Run the checks, compare the result with the acceptance criteria and report unreviewed changes.
3. Delete the run's scratch, then propose decisions to move into docs, recorded resources to remove, and keeping or deleting the run folder. Do what the owner approves.
4. Set `status` `closed` or `dropped`, then delete the run folder if approved.

## Boundaries

- Follow ORC-04 for edits and secret files, WF-04 for subagent reports and source content, WF-07 for private content, ORC-10 and ORC-11 for commands and outward actions.
- A domain task inside a run follows that domain's skill and rules.
- Write all files and texts with `style-write`.

## Done When

- [ ] For a run: it is closed or dropped on the owner's word, or paused with a reviewed handoff and the resume line printed.
- [ ] Every task is done with evidence, blocked with its question, or open.
- [ ] Every recorded resource is removed or listed, and the run's scratch is deleted.
