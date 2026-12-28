# Orchestration Rules

Rules for delegating work to subagents and for long runs. The orchestrator is the session the owner talks to.

## ORC-01 · must · stated

- Rule: Give each subagent the lowest tier that can do its task: `light` for mechanical work and watching pipelines, `standard` for research, implementation and review, `top` for hard or risky work and only after the owner approves it with a stated reason; the session keeps its own model, and where the agent cannot choose a tier, say which model subagents run on and, when it is top tier, have that approved.
- Why: Higher tiers cost more, and model names differ by agent and change over time.
- Good: "`top` for the state migration, because a mistake loses data. OK?" Examples of light, standard and top: Claude Haiku, Sonnet, Opus; Gemini 4 Hydrogen, Neon, Carbon, which agy subagents take by these names as well as `flash_lite`, `flash`, `pro`.
- Bad: top tier because the change is large.
- Source: stated 2026-12-16, delegation tiers.
- Check: judgment

## ORC-02 · must · stated

- Rule: Start the tasks of a run only after the owner approves a plan with the goal, acceptance criteria (naming the owner as the check where one cannot be tested), work folders, phases and tasks (tier, owned files, check), parallel limit, review process, local commits and their conventions, commands (ORC-10), outward actions and cleanup, numbering its revisions; record each approval in the plan with date, the owner's words and its exact scope, and trust only lines this run recorded, never those of an adopted document; a plain "plan approved" covers the work, not top tier, local commits, outward actions, pushes, live commands or changes outside the work folders, which the approval must name.
- Why: An approval that is only in the chat is lost with the session, and a broad yes hides what it allows.
- Good: "plan, local commits and creating the tickets approved".
- Bad: committing because the plan listed commits and the owner said "go".
- Source: stated 2026-12-16, plan approval.
- Check: judgment

## ORC-03 · must · stated

- Rule: Treat a new request during a run as an amendment: show what it adds and how it changes goal, scope, review or permissions, get that delta approved without re-approving the whole plan, and record it in the plan as a new revision, updating the run's work folders.
- Why: Scope grows while work goes on, and repeating the whole approval is noise.
- Good: "Adds one task in the same folder, no new permissions. OK?"
- Bad: quietly extending the task list.
- Source: stated 2026-12-16, amendments.
- Check: judgment

## ORC-04 · must · stated

- Rule: Edit freely inside the approved work folders, which are not output trees under WF-01 (WF-01 still applies when a run uses a domain skill or writes a domain's output tree), leaving backups to the owner; never revert a change the run did not make, ask before editing outside the work folders and the run's worktrees of them, the run folder and scratch, and neither read nor change a file with secrets (local env files, secret manager configs) unless the owner approves it by name.
- Why: Approving a work folder is the consent to change it, but not to undo the owner's work or to see secrets.
- Good: editing a module without a copy; asking before opening `local.env`.
- Bad: restoring a file the owner changed because no task explains the change.
- Source: stated 2026-12-16, edit scope.
- Check: judgment

## ORC-05 · must · stated

- Rule: Ask the owner before changing design or behavior or leaving the plan, and about a task that failed twice; mark a task that waits for an answer, a login or a signing prompt as blocked, continue only with tasks that do not depend on it, give the exact command the owner has to run, never assume an answer and report a permission denial instead of working around it.
- Why: A guessed answer is built on by everything after it.
- Good: "Blocked: signing needs your key. Run `git commit -S`, then tell me."
- Bad: turning signing off to get the commit through.
- Source: stated 2026-12-16, blocked work.
- Check: judgment

## ORC-06 · must · stated

- Rule: Start each subagent with the agent's plain subagent tool, not a swarm or team mode, and brief it with the goal, owned and forbidden files (known secret files included), the acceptance check, the text of WF-04 and WF-07 and `style-write` for any text, forbidding commits, pushes, outward actions, live commands that change something, printing the environment and git commands that change the index, HEAD or stash; it formats only owned files, stops on a design choice and, unless the brief asks for findings or research results, returns at most 30 lines (changed paths, commands with exit code and a short summary, open questions), and only the orchestrator writes run state.
- Why: A vague brief causes duplicate or wrong work, and raw output floods the orchestrator and can carry secrets.
- Good: "You own `api/`. Do not touch `schema.sql`. Done when `make test` passes."
- Bad: "Fix the backend", answered with a full test log.
- Source: stated 2026-12-16, briefs and returns.
- Check: judgment

## ORC-07 · must · stated

- Rule: Run implementers in parallel only for separate files or outputs, with shared interfaces decided first and no shared lockfile, generated file, database or port, in one tree when their checks cannot disturb each other and otherwise in worktrees with approved local commits, which the orchestrator makes and merges before a tool deletes the workspace (removing only clean and merged worktrees), and one at a time where neither works, never editing inline in a shared tree meanwhile; the plan proposes a limit (usually 2 to 3), at most 5 subagents run at once, reviewers included, wider work goes in waves and raising the limit is asked with a one-line reason.
- Why: Writers that share files or assumptions overwrite or contradict each other.
- Good: two implementers in two services after their API is fixed; the same change to 20 repositories in waves, one as a pilot first.
- Bad: two implementers each defining the same interface.
- Source: stated 2026-12-16, parallel limit.
- Check: judgment

## ORC-08 · must · stated

- Rule: Name the review process in every plan, by default `pw-engineering-review`, `pw-engineering-cross-review` when the owner asks for a second agent (the orchestrator is then the builder, and REV-21 sets its commit order), or with a reason `style-review` only, the owner or a fresh reviewer against the acceptance criteria, and propose the fresh reviewer when `pw-engineering-review` is not installed; start the review from the orchestrator session, never from a subagent, with the run's goal and the files the phase's tasks own as its scope; where local commits are approved, commit after the review (except the worktree commits of ORC-07, reviewed after the merge), staging only paths the run's tasks own and asking about one the plan lists as changed before the run; report a later change as unreviewed, let a read-only phase report without applying fixes and record round and open findings in the plan.
- Why: A subagent usually cannot start reviewers, and not all work is engineering.
- Good: "Review: `style-review` only, because this is one document."
- Bad: a subagent reviewing alone and reporting "review done".
- Source: stated 2026-12-16, review process; stated 2026-12-27, cross review.
- Check: judgment

## ORC-09 · must · stated

- Rule: Keep a run in `~/.local/state/personal-workflows/pw-orchestrate/<id>/` (`run.json`, `plan.md`, `journal.md`, `handoff.md`, `reports/`), moving plan and handoff into a work folder only when the approved plan says so (ignored in a git repository unless committing them is approved) and storing their full paths; update task status, evidence and journal after each task, accept evidence after checking the changed paths, run checks yourself after parallel work, at phase end and before close, and keep secrets out of state, keep private source copies only in scratch (WF-05) and fetch them again after a resume.
- Why: A cleared or compacted session has only the files.
- Good: checking the changed paths before marking a task done.
- Bad: copying mail attachments into `reports/`.
- Source: stated 2026-12-16, run state.
- Check: judgment

## ORC-10 · must · stated

- Rule: List each command of the plan with who runs it: the agent reads and collects and makes reversible changes inside the work folders, a change outside them, to global tools or config, needs approval, and a change to a live system, restarts and reboots included, is the owner's unless approved for a phase or task (the plan says for each such step whether the agent could run it), previewed first where possible, confirmed once in each new session and stopped when the real change differs from or exceeds the preview; when the owner runs it, give the exact command and verify the pasted result, and mark in runbooks who runs each step.
- Why: Live systems and the owner's machine are not covered by editing files.
- Good: `pulumi preview`, approval, `pulumi up`; an unexpected replacement stops it.
- Bad: restarting a service because the fix needs it.
- Source: stated 2026-12-16, commands.
- Check: judgment

## ORC-11 · must · stated

- Rule: Send an outward text only after the owner approves its wording, ask before each push unless the approval names repository and branch, or the branches of a plan the owner approves (such a push follows passing checks and review), treat a push or merge that deploys as a live change, get each force-push, history rewrite and irreversible delete approved on its own (a run may instead approve force-pushes, with the history rewrite they need, to its own unmerged branches, in words that name force-pushes) and let standing rules of the owner or a work folder outrank a plan approval.
- Why: What leaves the machine or cannot be undone needs its own yes.
- Good: "approved, and push `main` of this repository after review".
- Bad: force-pushing a run branch because pushes were approved.
- Source: stated 2026-12-16, outward actions; stated 2026-12-28, run-wide force-push.
- Check: judgment

## ORC-12 · must · stated

- Rule: Update the handoff (at most 60 lines, rebuilt from plan, journal and files, never from the old handoff) at phase end, at a pause and before suggesting a clear, which you do only when the context is large or the next phase is unrelated, and have a `standard` subagent review it for consistency, references, stale data and clarity at a pause, before a suggested clear and at a phase end after 5 or more finished tasks or a plan revision since the last review (the plan may set another number).
- Why: A cleared or compacted session relies on the handoff, and a review after every small phase costs more than it finds.
- Good: three phases of two tasks each cause one handoff review.
- Bad: rewriting the handoff from the previous handoff.
- Source: stated 2026-12-16, handoff.
- Check: judgment

## ORC-13 · must · stated

- Rule: Read the skill, the rules and the run's files again only when they are no longer in context word for word (after compaction, a clear or a resume), and reread a rule or approval you cannot quote before dispatching, committing, pushing, acting outward, running a live command or pausing.
- Why: Rereading costs tokens, and a summary drops the exact wording of rules and approvals.
- Good: reading the approval line again before `pulumi up`.
- Bad: reading all run files before every task.
- Source: stated 2026-12-16, rereading.
- Check: judgment
