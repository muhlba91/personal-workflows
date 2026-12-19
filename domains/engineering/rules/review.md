# Review Rules

Rules for reviewing engineering work with subagents. A rule of the reviewed repository overrides them, but never REV-09 or the approvals of REV-02, REV-06 and REV-07.

## REV-01 · must · stated

- Rule: Start every review round except round 3 (REV-07) and a sweep round (REV-10) with two read-only subagents in parallel, each with a clean context: one runs `style-review` on the files in scope, the other checks them and the files that depend on them or sit next to them against the goal and REV-11 to REV-15; for a large or security-relevant change, add a third that checks REV-13 only.
- Why: The author does not see the gaps of their own reasoning, and one brief for both tasks dilutes both.
- Good: two new agents, neither told how the change was built.
- Bad: forking the author's session, or one agent for style and goal in the first round.
- Source: stated 2026-12-16, review rounds.
- Check: judgment

## REV-02 · must · stated

- Rule: Run reviewers on the `standard` tier of ORC-01, and use `top` only after the owner approves it with a stated reason.
- Why: The top tier costs more and most reviews do not need it.
- Good: "`top` for the state migration, because a mistake loses data. OK?"
- Bad: starting a `top` reviewer because the change is large.
- Source: stated 2026-12-16, delegation pattern.
- Check: judgment

## REV-03 · prefer · observed

- Rule: Brief each reviewer with the goal, the scope, what the work is optimized for, the points the owner decided or the delegating agent answered under REV-06 (not the choices of the reviewing agent), the review criteria that the repository, its work folder or the run plan set, and the paths not to read (work and temporary folders, the author's notes; a plan only where the goal needs it), and leave out the author's reasoning and earlier reports.
- Why: A reviewer without priorities undoes deliberate choices, and one with the author's account repeats the author's view.
- Good: "Optimized for little custom code. Do not propose what was removed on purpose. Do not read `work/`."
- Bad: "Review my changes", or pasting the previous round's report.
- Source: owner instructions in past sessions, 2026-11 and 2026-12; stated 2026-12-19, review criteria.
- Check: judgment

## REV-04 · prefer · stated

- Rule: Rate every valid finding by impact: `critical` (data loss, security hole, outage or broken existing function), `major` (goal missed or wrong result in a normal case), `medium` (wrong result in an edge case, maintenance burden or a `must` style violation), `minor` (small clarity or consistency issue, or a style suggestion), `nit` (taste).
- Why: The round conditions of REV-07 depend on one scale for both reviewers.
- Good: a missing error check that drops data is `critical`.
- Bad: rating a naming preference `major` because a style rule covers it.
- Source: stated 2026-12-16, severity scale.
- Check: judgment

## REV-05 · must · stated

- Rule: Verify each finding against the files before acting on it, merge duplicates, drop invalid ones with a one-line reason and rank the rest by severity.
- Why: Reviewers report things that are wrong or already decided.
- Good: "dropped: the variable is read in `run.sh:12`".
- Bad: applying a report as it arrives.
- Source: stated 2026-12-16, review pattern.
- Check: judgment

## REV-06 · must · stated

- Rule: Apply a clear fix (one obvious correction that keeps the agreed behavior and design) without asking (in a phase the caller marks read-only, report it as open instead), and ask the owner about every other finding before the next round or the report; a run inside a subagent carries on instead and returns open findings and questions to the delegating agent, which answers those with a clear answer and asks the owner only about the rest and about every approval of REV-02, REV-07 and REV-09.
- Why: Clear fixes are easy to judge; design and behavior are the owner's call.
- Good: fixing a broken link; asking before replacing a polling loop with an event.
- Bad: redesigning a module because a reviewer suggested it.
- Source: stated 2026-12-16, fixes and delegated runs.
- Check: judgment

## REV-07 · must · stated

- Rule: Run round 2 like round 1 unless round 1 had no valid finding above `minor`; run round 3, with one reviewer covering both tasks of REV-01, only when round 2 had a `critical` or `major` finding or its fixes amounted to a significant change (also many `medium` or `minor` fixes together); run any further round only after the owner approves a justification based on the changes of the previous round.
- Why: A second full round catches what fixes introduce; later rounds pay off only after large changes.
- Good: round 1 has one `major` finding, round 2 only nits: stop after round 2.
- Bad: a third round after two typo fixes.
- Source: stated 2026-12-16, review rounds.
- Check: judgment

## REV-08 · prefer · stated

- Rule: When the scope holds code and documentation, run one more reviewer over the documentation after the last round, for style, consistency and cross-references; another run of it needs approval as in REV-07.
- Why: Documentation drifts while code is fixed.
- Good: one pass over the changed `README.md` and the pages that link to it.
- Bad: a documentation pass after every round.
- Source: stated 2026-12-16, documentation pass.
- Check: judgment

## REV-09 · must · observed

- Rule: Never commit, push, deploy or change anything outside the working tree as part of a review unless the owner asks.
- Why: A review approves fixes to files, not their publication.
- Good: leaving the fixes uncommitted and listing them.
- Bad: pushing because the last round was clean.
- Source: owner approvals in past sessions name each commit and push.
- Check: judgment

## REV-10 · must · stated

- Rule: For a critical change (authentication, data integrity, safety logic, irreversible migrations) or a large one carrying such risk, propose one read-only `top` reviewer, alongside round 1 or as a round of its own, and never for size alone; get each pass approved with its own reason (REV-02), have it sweep the changes and what depends on them, across repositories where the change spans them, skip style and report any serious bug, and give a concern that needs depth to a `standard` subagent.
- Why: A stronger model catches failures of design and safety that the regular reviewers miss, at a cost that only risk justifies.
- Good: "`top` sweep for the session handling, because a flaw exposes every account. OK?"
- Bad: a second sweep on the approval of the first.
- Source: stated 2026-12-19, top-tier sweep.
- Check: judgment

## REV-11 · must · stated

- Rule: Check that the change matches the agreed scope, issues, architecture and data model, is easy to understand and builds nothing the deployment does not need.
- Why: Code that is hard to follow or goes beyond the need is usually overengineered.
- Good: "the retry queue has no caller in the agreed scope".
- Bad: accepting an unused plugin layer because it is clean.
- Source: stated 2026-12-19, scope and simplicity.
- Check: judgment

## REV-12 · must · stated

- Rule: Check that missing or invalid input never reads as success, that tests run and can fail, that expected values come from the source rather than the output of the code and that the author's claims hold.
- Why: A green result that proves nothing is worse than a failure.
- Good: running a test that the author reports as passing.
- Bad: a golden value copied from the current output.
- Source: stated 2026-12-19, correctness and tests.
- Check: judgment

## REV-13 · must · stated

- Rule: Check authentication and per-user access, injection, path traversal and SSRF, input limits, secrets and private data, least privilege, the supply chain and that errors fail closed.
- Why: A breach is costly and often irreversible.
- Good: "the query is not filtered by user".
- Bad: leaving access checks to the style review.
- Source: stated 2026-12-19, security.
- Check: judgment

## REV-14 · must · stated

- Rule: Check external calls (timeouts, retries, caching, rate limits), migrations and startup, queries, major performance bottlenecks, error feedback to users and that logs and metrics are useful, safe and documented; a bottleneck kept for simplicity needs a code comment that says so.
- Why: These faults show only in operation.
- Good: "`serve` fails to start while the login provider is down".
- Bad: optimizing a rare path at the cost of readability.
- Source: stated 2026-12-19, operation.
- Check: judgment

## REV-15 · must · stated

- Rule: Check that dependencies are needed, on their latest version, license-compatible and covered by Renovate, and that API changes are visible to their consumers.
- Why: An outdated or surplus dependency causes follow-up work at once.
- Good: "the added library is one major version behind".
- Bad: a new dependency for a few lines of code.
- Source: stated 2026-12-19, dependencies and contracts.
- Check: judgment
