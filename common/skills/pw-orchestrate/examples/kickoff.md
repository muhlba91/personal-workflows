# Example Kickoff Prompt

Sent by the owner to start a run with phase gates and a second agent. Replace every `<placeholder>`; delete the lines of approvals the owner does not give.

```text
Run pw-orchestrate for <goal>. Review with pw-engineering-cross-review, <reviewer> as reviewer.

Approvals, for this run and <repositories> only:
- Sending the content of <folders> to <reviewer> and its model provider.
- Local commits, unsigned until the review converged.
- Pushes to branches of the approved plan.
- Force-pushes to those branches while unmerged.
- Merges once REV-21 holds, with the bypass of the required approval.
- Top tier: <not approved, or the named sweeps>.

Stop and wait for me:
1. Plan: converge each phase plan with the reviewer, then show it.
2. Signing: ask once per push; name repository, branch, PR title and body.
3. Phase end: after merge, sweep and fixes.
4. Judgement: anything not agreed before, or odd (REV-23).

Reviewer: a new session per phase. Show its overview; wait only on a question or contradiction.
Do not open: <secret files>.
Record these approvals and gates verbatim in the plan; reread them at each phase start and resume.
First reply: state, next step, models, contradictions. Then wait.
```
