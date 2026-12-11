# Project Brief template

Keep this overview concise. Link to authoritative detail instead of copying it.

## Purpose and outcomes

- **Problem or opportunity:** `<what needs attention>`
- **Desired outcome:** `<observable result>`
- **Desired experience:** `<what the person should understand, feel, or be able to do>`
- **Success evidence:** `<measure or inspectable condition>`
- **Compass authority and version:** `<responsible owner and current brief revision or dated direction>`

These outcomes, the intended users, and the excluded scope below form the project's **compass**. Reuse an existing brief or North Star rather than create a second authority. A new batch must name the outcome it advances or the demonstrated blocker it removes. Define the evidence and stopping condition for that batch before working; do not expand the finish line merely because more checks are possible.

Stakeholder intent and field experience can justify an explicit engineering rule without a supporting experiment. Label that basis honestly; keep measured research findings, assumptions, extrapolations, and chosen policy distinct. Change the compass only through its responsible authority, preserving what changed and why.

## Stakeholders and context

- **Intended users:** `<users and context>`
- **Other affected stakeholders:** `<operators, maintainers, customers, regulators, or others>`
- **Operational context:** `<workflow, environment, systems, and interfaces>`

## Scope

### Included

- `<capability or boundary>`

### Excluded

- `<exclusion and reason>`

## Requirements

Give each material requirement a stable ID. Use the applicable authority and project vocabulary. Put `<a id="r-001"></a>` before the ID in its table cell so `docs/PROJECT_BRIEF.md#r-001` jumps straight to the row on GitHub. Point code and tests back to those IDs with a comment or docstring line `Refs: R-001` (optionally with the stack role, e.g. `Refs: R-001, P-04`), and end ticket-linked commit messages with `Refs: R-001`.

Use distinct prefixes so IDs never collide: `R-` requirement, `J-` journey, `Q-` quality attribute, `AC-` acceptance claim (in `VERIFICATION.md`), `V-` verification row, and `P-` stack role (defined by the playbook). Keep the ID stable when wording changes, and never delete or recycle a retired ID: mark it `superseded by R-014` or `withdrawn` so older commits and `Refs:` links still resolve.

| ID | Requirement | Rationale or authority | Acceptance condition | BDD and evidence links |
|---|---|---|---|---|
| <a id="r-001"></a>R-001 | `<observable behaviour, quality, or constraint>` | `<stakeholder, standard, policy, contract, or technical source>` | `<condition that can be evaluated>` | `<journey and verification IDs>` |

## Assumptions, risks, and decisions

| ID | Class | Statement | Responsible owner | Resolution or next action |
|---|---|---|---|---|
| A-001 | assumption | `<fact believed to hold>` | `<owner>` | `<validation action>` |
| RISK-001 | risk | `<condition that could defeat an outcome>` | `<owner>` | `<response>` |
| D-001 | decision | `<unresolved consequential question>` | `<owner>` | `<decision action>` |

## Traceability check

- Each material requirement identifies its rationale or authority.
- Each material requirement has an evaluable acceptance condition.
- Each acceptance condition links to BDD examples and suitable evidence.
- Changed code and tests carry `Refs:` annotations that resolve to the current requirement IDs.
- Assumptions and unresolved decisions remain visible.
