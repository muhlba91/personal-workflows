# Engineering Review

Personal skill of the owner: reviews a change or a repository in rounds with subagents and applies the clear fixes. The flow is in [`SKILL.md`](SKILL.md); the rules are `REV-01` to `REV-15` and `REV-24` to `REV-26` in [`../../rules/review.md`](../../rules/review.md), and `ORC-01` in [`../../../../common/principles/orchestration.md`](../../../../common/principles/orchestration.md) for the reviewer tier.

## Requirements

- An agent that can start subagents
- The `style-review` skill of the style guide, installed

## Run

```text
Run pw-engineering-review.
```

Add the goal, `whole repository` or paths not to read to the prompt.

## Known Limits

- A round counts only within one session: after a cleared session, the review starts again at round 1.
- A long session can lose parts of the skill text on compaction; invoke the skill again then.
