# Maintaining

## Add a Rule

1. Pick the family: `WF` or `ORC` in `common/principles/`, or the domain's family in `domains/<name>/rules/`.
2. Take the next free number of the family; never reuse a retired ID.
3. Write the rule in the format of `AGENTS.md` and cite it from the skills that apply it.
4. Add a line to `CHANGELOG.md` and run `make check`.

## Retire a Rule

Remove it from its file and add `<ID> <replacement or ->` to `common/retired.txt`. `make rules` fails while a Markdown file other than the changelog still cites it.

## Add a Domain

1. Create `domains/<name>/` with `README.md`, `rules/`, `skills/` and, when it has config, `templates/`.
2. Name the rule family in the domain README and add it to `FAMILIES` in `scripts/check.py`.
3. Run `make skills` and add the domain to the README tables.

## Add a Skill, a Kind or an Adapter

See [`../skills/README.md`](../skills/README.md) and [`../connectors/README.md`](../connectors/README.md).

## Audit for Private Data

1. Scan the tree once by hand for email addresses, IBAN-like strings, home paths and names.

2. Scan the full history:

   ```bash
   gitleaks detect
   ```
