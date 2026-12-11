# Cohesive-stack completion check
<!-- Refs: P-01, P-02, P-03, P-04, P-06, P-07, P-08, P-09, P-10, P-11 (STACK.md) -->

Use the target repository's own release and approval process. Mark a role N/A only with a product-specific reason.

```mermaid
flowchart LR
    subgraph PROVE["prove the change"]
        B["brief + expected<br/>examples mapped"] --> K["checks proven to fail<br/>+ affected suites green"]
        K --> J["external oracles +<br/>production journeys passed"]
    end
    subgraph BIND["bind it"]
        E["evidence bound to<br/>candidate revision"] --> R["independent review"]
    end
    PROVE --> BIND --> REL["release decision"]
```

Environment readiness is checked separately first; a green environment gate does not prove the change.

## Intent and examples

- [ ] The Project Brief identifies authorities, stakeholders, requirements, constraints, acceptance conditions, assumptions, risks, and decisions.
- [ ] BDD rules, examples, expected observable results, and questions cover the representative slice.
- [ ] Requirement IDs connect the brief, journeys, checks, and evidence.
- [ ] Changed code and tests carry `Refs:` annotations that resolve to current Project Brief requirement IDs.

## Implementation

- [ ] The small design and affected checks were identified before editing, and expected results were stated before running checks.
- [ ] Changed behaviour has a meaningful RED record, a proven negative/pre-change check for new autonomous-loop tests, or a verified characterisation baseline.
- [ ] Passing deterministic evidence covers the affected acceptance condition at an appropriate layer.
- [ ] Release claims rest on expectations owned outside the implementation loop (protected suites, external contracts, reviewed examples, production-build journeys).
- [ ] Refactoring kept the relevant checks green.
- [ ] Existing affected test and build requirements passed.

## Rendered product

- [ ] Playwright or an established equivalent exercises each applicable critical rendered journey.
- [ ] Assertions cover visible outcomes and state required by the journey.
- [ ] Midscene is bounded to declared visual questions, with its local validation status recorded.
- [ ] Validated Midscene status links to the exact configuration's human-labelled sample, agreement criteria, observed result, and responsible approver.
- [ ] Midscene does not overrule deterministic failure.

## Failure and operations

- [ ] A relevant operational failure or synthetic error is exercised when the change affects that boundary.
- [ ] The selected diagnostics destination receives the expected synthetic event, or remote activation is explicitly blocked and not claimed.
- [ ] If telemetry is already approved and enabled, visible disclosure, field minimisation and both standard opt-outs pass. Parked telemetry is not a reason to install or activate it.
- [ ] Sensitive fields remain absent.
- [ ] User state, recovery, and cleanup match the requirement.

## Supply chain

- [ ] The lockfile or resolved graph is identified.
- [ ] The package-manager audit completed and exceptions name an owner.
- [ ] Audit-skipped scoped registries are recorded.
- [ ] The project's release-age or package-admission policy was applied where relevant.
- [ ] Release-age applicability, existing-lockfile exclusions, and exemptions are recorded.

## Evidence and review

- [ ] The project-native revision or artefact identity is recorded.
- [ ] Each final report identifies the evaluated revision and relevant environment, directly or through a run record.
- [ ] RED or negative-check baselines are tied to their earlier revision and remain separate from final-revision evidence.
- [ ] A further modification caused affected checks to run again.
- [ ] Commands, procedures, observed results, reports, and evidence limits are recorded.
- [ ] Tool substitutions or N/A roles have reasons.
- [ ] Missing authorization, unavailable tooling, and unexecuted required roles are blocked or not run, not N/A.
- [ ] The target repository's required review and release process completed.
- [ ] Unresolved claims and risks name the responsible owner and next action.
