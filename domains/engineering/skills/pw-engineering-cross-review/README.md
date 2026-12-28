# Engineering Cross Review

Personal skill of the owner: has a second agent in another harness review a change, plan, text or whole repository, in rounds until both converge, without the owner copying messages. The flow is in [`SKILL.md`](SKILL.md); the rules are `REV-04`, `REV-05`, `REV-09` and `REV-11` to `REV-27` in [`../../rules/review.md`](../../rules/review.md), and `ORC-01`, `ORC-02`, `ORC-05` and `ORC-11` in [`../../../../common/principles/orchestration.md`](../../../../common/principles/orchestration.md).

## Requirements

- A reviewer CLI with an adapter, signed in; see [`adapters/claude.md`](adapters/claude.md) and [`adapters/agy.md`](adapters/agy.md)
- `jq`
- For a reviewer that copies and builds: allow rules for the scratch directory, added by the owner (described in the `claude` adapter; the `agy` settings do not hold a reviewer back)
- The `style-review` skill of the style guide, installed for both agents
- The `pw-engineering-review` skill, installed for the builder

## Run

An example kickoff prompt is in [`examples/builder.md`](examples/builder.md), and the first message to the reviewer in [`examples/reviewer.md`](examples/reviewer.md).

## Exchange

[`scripts/cross-review.sh`](../../../../scripts/cross-review.sh) sends one message and prints the reply. The exchange directory holds `message-<n>.md`, `reply-<n>.json`, `reply-<n>.log`, the reviewer's name, the conversation ID and the `state.yaml` of [`state.example.yaml`](state.example.yaml). A failed call uses up its number.

## Known Limits

- That the reviewer changes nothing rests on its prompt and REV-17. Nothing checks it: a reviewer whose permissions allow writes can change the builder's working tree.
- A call that is killed before its reply loses a new conversation ID; start a new exchange.
- A script killed with `SIGKILL` leaves its `lock` directory: remove it once no reviewer process is left.
