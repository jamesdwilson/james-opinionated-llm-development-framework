# Cohesive stack

This file defines the default roles and how they connect. Keep sound equivalents already present in the target repository. Add a default only when its role is missing and installation is authorised.

## Stack map

| ID | Stage | Purpose | Default | Evidence class | Replacement rule |
|---|---|---|---|---|---|
| <a id="p-01"></a>P-01 | Project Brief | requirements, context, constraints, acceptance | Markdown template | standards and research | keep an equivalent requirements source |
| <a id="p-02"></a>P-02 | BDD discovery | rules, examples, questions, scenarios | Example Mapping and Given, When, Then | practitioner method with adjacent empirical support | keep an equivalent scenario practice |
| <a id="p-03"></a>P-03 | Test-guided implementation | short feedback loop with an honest oracle | plan slice + affected checks, predict expected result, prove new checks fail; RED, GREEN, REFACTOR for reviewed slices | James's stack choice with related empirical support | keep an established test-guided loop if it provides the same discipline |
| <a id="p-04"></a>P-04 | Fast deterministic checks | rules, boundaries, contracts | Bun test for new JS/TS work | documented capability | use the repository's native runner |
| <a id="p-05"></a>P-05 | Bun JS/TS static checks | formatting, lint rules, project type diagnostics | Oxfmt (`--check`), Oxlint (no fixes), Microsoft tsgo (`--noEmit` for a configured TS project) | James's stack choice | keep sound owner-approved equivalents; not a substitute for build or tests |
| <a id="p-06"></a>P-06 | Browser journeys | rendered, stateful behaviour | Playwright | maintainer guidance and documented capability | keep an established browser runner with equivalent coverage |
| <a id="p-07"></a>P-07 | Bounded UX review | visible clarity and friction | Midscene with Playwright | documented capability; advisory until locally validated | use human review or a validated equivalent |
| <a id="p-08"></a>P-08 | Diagnostics and recovery | minimal failure context and recovery evidence | native checks; GlitchTip + MCP, local default with optional cloud | selected design; deployment and integration unverified | user chooses hosting; preserve approved equivalents |
| <a id="p-09"></a>P-09 | Supply chain | resolved graph, advisories, publication delay | Bun audit and minimumReleaseAge | documented capability plus NIST guidance | use the package manager and security policy already authorised |
| <a id="p-10"></a>P-10 | Candidate evidence | connect results to the evaluated change | Git or project-native release identity | SLSA-informed provenance | use the identity trusted by the project |
| <a id="p-11"></a>P-11 | Final challenge | catch weak evidence and unsupported conclusions | project reviewer, fresh agent, or human | engineering reports and local process | follow the repository's review authority |

## Joined-up authority

Each stage passes a concrete object to the next:

1. The Project Brief supplies requirement IDs and acceptance conditions.
2. BDD examples expose interpretations, edge cases, open questions and expected observable results.
3. Test-guided implementation plans the small design and affected checks up front, then implements the slice with checks proven to fail (RED first for reviewed slices; a negative or pre-change check for autonomous loops).
4. Deterministic checks own claims that can be computed or asserted; release claims rest on expectations owned outside the implementation loop (protected suites, external contracts, reviewed examples and production-build journeys).
5. Playwright owns rendered interaction and browser state.
6. Midscene adds bounded observations about visible clarity.
7. Minimal diagnostics expose failure context; native tests separately prove recovery. See [DIAGNOSTICS.md](DIAGNOSTICS.md).
8. Supply-chain checks inspect the dependencies used by the revision.
9. The verification record connects claims, procedures, results, and limits to the project-native revision identity.
10. Review challenges the complete chain.

A later stage cannot excuse a failed claim owned by an earlier stage. A model observation cannot overrule a failed test. A passing test cannot establish a usability conclusion it never measured.

### Traceability convention (`Refs:`)

Role IDs (`P-01` to `P-11`) stay stable even when a project substitutes its own tools. Projects use the same pattern for their own artefacts:

| Prefix | Meaning | Where it is defined |
|---|---|---|
| `P-01` | Stack role | `STACK.md` (this playbook) |
| `R-001` | Product requirement | Project Brief |
| `J01` or `J-01` | BDD journey | Project Brief or `JOURNEYS.md` |
| `Q-001` | Quality attribute | Project Brief |
| `AC-001` | Acceptance claim | `VERIFICATION.md` (distinct from `A-001` assumptions) |
| `V-001` | Verification row | `VERIFICATION.md` |

- **Prose:** put `<a id="r-001"></a>` immediately before the ID in its table cell (or use a heading such as `### J01: successful save`) so `docs/PROJECT_BRIEF.md#r-001` is a clickable deep link.
- **Code and tests:** annotate the owning function, test, or journey with a comment or docstring line `Refs: R-001` (optionally with its stack role, e.g. `Refs: R-001, P-04`).
- **Commits:** end ticket-linked commit messages with `Refs: R-001` so git history joins the chain.
- **Updates:** keep IDs stable when wording changes. Never delete or recycle a retired ID; mark it `superseded by R-014` or `withdrawn` so older commits and links still resolve.
- **Locate and resolve:** `python3 tools/verify_playbook.py --lookup R-001` prints the defining `file:line`, its anchor, and every inbound `Refs:` `file:line`; `--index` prints the whole table. Plain `PYTHONDONTWRITEBYTECODE=1 python3 tools/verify_playbook.py` fails if any `Refs:` ID is undefined anywhere in the repo, if an ID is defined twice outside `templates/` (which holds placeholders), or if any `P-01` to `P-11` role has no claimant. Native Python only; no plugin or registry file required.

```mermaid
flowchart LR
    subgraph SPEC["specify"]
        B["brief"] --> BD["bdd + expected results"]
    end
    subgraph BUILD["build"]
        TD["plan + expected result<br/>+ checks proven to fail"]
    end
    subgraph EXER["exercise"]
        PJ["production-build playwright<br/>+ external oracles"] --> MS["midscene"] --> BS["diagnostics + recovery"]
    end
    subgraph ASSURE["assure"]
        SC["supply chain"] --> EV["verification record"] --> RV["review"]
    end
    SPEC --> BUILD --> EXER --> ASSURE
```

## Delivery scheduling

Use the [asynchronous commits and GitHub updates default](README.md#asynchronous-commits-and-github-updates) to separate independent development from remote synchronisation. Keep candidate evidence and review bound to immutable revisions. The host owns scheduling; this playbook adds no controller. Verify support with the [adoption check](ADOPT.md#asynchronous-delivery-check).

## Default commands for a new Bun project

Adapt paths and scripts to the target repository. Lock `oxfmt`, `oxlint` and, for TypeScript projects, `@typescript/native-preview` in the owning package. Run their local binaries in check mode after a frozen install. Keep emit, declarations and project-reference builds on the compatible native build path; do not assume tsgo can replace `tsc -b`.

```bash
bun install --frozen-lockfile
./node_modules/.bin/oxfmt --check ./src
./node_modules/.bin/oxlint --deny-warnings ./src
./node_modules/.bin/tsgo --noEmit -p tsconfig.json  # configured TS project only
bun test
./node_modules/.bin/playwright test
bun audit
```

Midscene and diagnostics need project-specific integration because journeys, providers, credentials, isolation and data boundaries vary. Put that integration in the target repository and list it in its `AGENTS.md`. The source playbook collects no telemetry.

## Midscene boundary

Declare:

- the exact journey;
- the narrow visual question;
- the tool, model, prompt, and fixture identity;
- the visible observations;
- the deterministic results for the same change;
- whether responsible human judgement has validated this use.

Validated status requires a linked validation record for the exact tool, model, prompt, and fixture configuration. That record states the human-labelled sample, agreement criteria, observed result, and responsible approver. Until those criteria pass, Midscene findings remain advisory and unresolved disagreement goes to the responsible human authority.

## Diagnostics boundary

Use synthetic data. Isolate the exercise from production. Record:

- the injected condition or synthetic event;
- the expected capture destination;
- sensitive fields that must stay absent;
- the product's specified user-visible behaviour;
- recovery and cleanup results.

GlitchTip with MCP is the selected direction: local by default, cloud only by explicit user choice. [DIAGNOSTICS.md](DIAGNOSTICS.md) separates that decision from unimplemented deployment, ingestion and MCP configuration. Native recovery checks remain independent. Bugsink remains historical evidence, not the new-install default. Do not remove existing integrations or evidence without project-specific migration authority.

## Supply-chain boundary

**Witness disposition: deferred.** It belongs to supply-chain attestation verification, not checking whether a feature meets the ticket or brief. No Witness installation, signing keys or attestation pipeline is part of the current adoption gate. Introduce it only for a named provenance consumer and policy; do not make it a prerequisite for ordinary local development.

The default checks inspect the resolved graph and available advisory data. `minimumReleaseAge` applies during new resolution and does not retroactively evaluate packages already present in `bun.lock`. `bun audit` may skip a scoped registry without an advisory endpoint while retaining a successful exit code. Record age-gate applicability, exemptions, and any skipped registry. These checks do not prove that every dependency is benign. The target project's security authority owns:

- acceptable versions and provenance;
- release-age policy;
- emergency update exceptions;
- advisory disposition;
- rollback and update cadence.

## Substitution test

Keep an existing tool when all three statements are true:

1. it owns the same claim or operational role;
2. its output can enter the same verification record;
3. replacing it would add risk or duplicate infrastructure without closing a demonstrated gap.

Record the substitution in the adoption stack map. This preserves cohesion while respecting a working repository.

Missing authorization, unavailable tooling, or an unexecuted required role is `blocked` or `not run`, not N/A. Use N/A only when the product and authorised scope make the role genuinely inapplicable.

## Evidence binding

Each final-result artefact identifies the evaluated revision directly or links to a run record containing the revision and relevant environment. Record RED or a negative-check baseline against its earlier revision separately. A further modification invalidates affected final evidence and requires those checks to run again.

```mermaid
flowchart LR
    RED["RED or negative check<br/>earlier revision<br/>kept separate"] --> MOD["change, patch,<br/>modification"] --> GREEN["passing checks<br/>final revision<br/>evidence bound here"]
    GREEN -->|further modification| INV["affected evidence invalidated<br/>checks run again"]
```
