# Adoption instructions

Apply the cohesive stack to an existing repository without discarding sound equivalents.

For the exercised local consumer path and its supported/manual boundaries, follow [WALKTHROUGH.md](WALKTHROUGH.md). It starts with inspection, explicit planning, reviewed diff and confirmation for an existing supported literal gate, followed by separately authorised native checks. Historical manual transfer and optional scaffolding are separate alternatives; none certifies a complete consumer setup.

These instructions govern the target repository. The playbook source repository's root `AGENTS.md` and verifier are maintenance tools for the playbook itself.

> **Setup checks first:** if the target cannot reliably build, run and check changes, start with [`quality-gate/`](quality-gate/README.md). `doctor` audits configuration. Preserve existing gates and use explicit planning/reviewed application or manual native recipes. Optional `install` adds missing scaffolding only for matched adapters; it is not a remedy for every reported gap. Neither command certifies readiness. Run the target's real checks, then assess each change against its ticket and brief. See the [checklist](checklists/quality-gate.md).

> **Diagnostics hosting is a user choice:** default to local GlitchTip with MCP; cloud requires an explicit choice. [DIAGNOSTICS.md](DIAGNOSTICS.md) defines the boundary. Deployment is not yet implemented or activated. Keep the Python 3.9+ adoption core dependency-free and native failure/recovery checks independent.

## Standards and imperfect targets

Define the template by target-independent quality outcomes: useful tests, failures
that stop the gate, honest evidence, environment isolation and checks appropriate
to the product. Reference projects, including Toybox, supply examples and failure
cases. Their directory layouts, tools, version pins and historical workarounds do
not become template requirements merely because they exist.

For adoption, compare the target with those outcomes. Keep sound equivalents,
adapt or explicitly replace unsound checks, add missing capabilities, and leave
unresolved prerequisites visible. Preserve history and useful behaviour without
preserving a known defect as a permanent requirement. A partial adoption must
state which quality gaps remain; it does not lower the target standard or imply
that an unrun check passed.

The current reviewed literal-gate editor only appends missing commands. Repairing
or replacing an existing bad command requires an explicitly reviewed manual
native-owner change; appending a good command after a failing old one is not a
repair. Test both a clean starter and imperfect targets against the same quality
outcomes, rather than judging success by resemblance to a reference repository.

For a web redesign, identify the shared shell and one feature that can be exercised without it. Use the simplest existing check that exercises the production feature: a focused test, a component harness or a preview route as needed. Verify that a developer can change the feature and run its focused checks without editing the shared router, catalogue or layout. Record the real-shell journey that still needs checking. Keep fixture data and test permissions out of production. Apply this boundary as features change; adoption does not require a full rewrite or a new preview tool.

## The adoption path

```mermaid
flowchart LR
    I["1. inspect the target"] --> M["2. map the stack"] --> D["3. decide keep,<br/>add, N/A or blocked"]
    D --> S["4. apply the chain<br/>to one slice"]
    S --> R["5. run checks,<br/>report results and limits"]
```

## Inputs

You need:

- the target repository and authorised change;
- its product, technical, security, and release authorities;
- authority to inspect files and run existing checks;
- approval under the target repository's rules before adding dependencies, services, credentials, or release actions.

## Keep the compass in charge

Use the target's existing brief or North Star as the compass: intended users, the job or need, desired experience, observable success and anti-goals. Record its current authority and version in the existing task or acceptance record. Do not create a second constitution or rediscover settled product intent merely to adopt tools.

Before selecting a batch, state the outcome it advances or the demonstrated setup, safety or launch blocker it removes. Define the smallest sufficient evidence and stopping condition for that batch. If neither contribution is clear, choose a better batch or resolve the consequential ambiguity with its responsible owner; do not substitute check volume or process activity for progress.

After a handback, interruption or compaction, reconcile the same compass, accepted results and next eligible action. Reuse unchanged valid evidence. Repair demonstrated failures and rerun affected checks rather than restart the whole verification programme. At acceptance, distinguish a functioning environment, a compliant change and an observed user journey; stop when the agreed claims are supported. Scope changes belong to the responsible authority, not an agent's expanding checklist.

A missing optional tool, including Midscene, does not block independent work or require a tool migration. Use an adequate authorised equivalent and disclose the limit. Necessary deterministic failures, protected actions and actual refusals remain binding. These rules reduce drift; they do not lower the quality bar or grant execution permission.

This is an explicit engineering convention informed by James's field experience, not a research-proven optimum. Stakeholder intent and practical experience may justify policy without an experiment. Preserve dated empirical findings and label assumptions, extrapolations and policy separately.

## 1. Inspect the target

First identify each component's exposed surface: browser UI, HTTP API, CLI,
library or a combination. Then inspect languages and runtimes, optional framework
and build details, component directories, manifests, lockfiles and existing
native commands. Capability and intended behaviour determine applicable quality
roles; framework details determine compatible wiring, not a separate quality bar.
Keep sound equivalents and choose only missing compatible tools. Browser checks
must not depend on finding React or Vite; an API-only component need not have UI
checks, and a React dependency alone does not establish browser applicability.

Surface and role classification remain explicit/manual in the adoption map;
current marker/declaration reporting is not a general automatic classifier.
Record supporting evidence and technical contradictions before choosing tools.
The existing product brief governs acceptance without requiring a full product
rediscovery exercise merely to map native tooling.

Start from its normal install, test, build and dev commands. Check what those commands actually execute before adding tooling. Keep useful application and isolation repairs; do not make a historical assurance ledger or custom installer a prerequisite for ordinary development. [CFA and Kept field lessons](research/field-lessons.md) explain the boundary.

Read:

- repository instructions and product documentation;
- build, test, browser, audit, and release commands;
- schemas, interfaces, and affected source code;
- security, privacy, legal, accessibility, and operational policies;
- monitoring and recovery paths;
- current working-tree state and local changes.

## 2. Map the stack

Create a short adoption map:

| ID | Role | Existing tool or practice | Keep, add, N/A, blocked, or not run | Reason |
|---|---|---|---|---|
| P-01 | Project Brief | `<value>` | `<decision>` | `<authority or gap>` |
| P-02 | BDD discovery | `<value>` | `<decision>` | `<authority or gap>` |
| P-03 | Test-guided implementation | `<value>` | `<decision>` | `<authority or gap>` |
| P-04 | Fast deterministic checks | `<value>` | `<decision>` | `<authority or gap>` |
| P-05 | Static checks (format, lint, applicable type diagnostics) | `<value>` | `<decision>` | `<authority or gap>` |
| P-06 | Browser journeys | `<value>` | `<decision>` | `<authority or gap>` |
| P-07 | Bounded UX review | `<value>` | `<decision>` | `<authority or gap>` |
| P-08 | Error capture and recovery | `<value>` | `<decision>` | `<authority or gap>` |
| P-09 | Supply-chain checks | `<value>` | `<decision>` | `<authority or gap>` |
| P-10 | Candidate evidence | `<value>` | `<decision>` | `<authority or gap>` |
| P-11 | Final challenge (independent review) | `<value>` | `<decision>` | `<authority or gap>` |

Use the defaults in `STACK.md` for missing roles. Keep sound equivalents. Mark a role N/A only when the product or authorised change genuinely does not exercise it. Missing authorization, unavailable tooling, or an unexecuted required role is blocked or not run. Preserve every role and its disposition in the authoritative adoption map.

Stack-role disposition remains manual. The [consumer capability map and mixed-stack example](CONSUMER-ADOPTION.md#consumer-capability-state-map) distinguish existing heuristics from proposed component mapping and native-command discovery. Current `doctor` uses file-derived inspection without version executables, preserves target files and labels versions unprobed and commands as unverified defaults. It now reports unexecuted package script declarations from root `package.json` and the single frontend selected by the existing Vite detector, with source path, script name, literal command and owning working directory. An absent root manifest is informational and root package-script discovery is not applicable unless Vite detection already identified it as expected. Missing expected manifests, present unreadable or malformed manifests and invalid script values remain unresolved; absent scripts are allowed. This bounded reporting does not select a package manager or verify commands. Installation still probes available tool versions for pins; inspection does not establish readiness or qualify complete stacks.

The same manifests also expose optional top-level `packageManager` as exact,
JSON-quoted declared/unverified intent with source and owning directory. Absent or
unusable optional declarations add no gaps. Root/Vite values are not reconciled.
A declaration does not select a manager by itself; ambiguous metadata withholds
optional Bun defaults. No format/pin/hash,
installation, active-manager or trust claim follows; see the
[metadata contract](quality-gate/README.md#optional-package-manager-declaration-evidence).

`package.json` alone does not select Bun. Optional Bun defaults require an
unconflicted text `bun.lock` and usable, non-conflicting metadata in the owning
directory. Nested browser configs use the closest intervening manager metadata,
including native or unresolved frontend ownership, rather than skipping to root
Bun. npm, pnpm and Yarn retain native workflows through explicit manual command
mapping; no native-manager adapters are generated. Marker selection does not
validate native commands, versions, lock contents or trust. Existing `GATE.md`
entries are preserved and need manual reconciliation. Optional `--ci` still copies
the fixed Go/Bun/Node workflow and needs project-specific review; see
[native ownership](quality-gate/README.md#native-javascript-ownership).

For Bun-owned packages, review Oxfmt check-only formatting, Oxlint without fixes and Microsoft tsgo no-emit diagnostics independently of the native test and build. Lock the tools as owner-approved development dependencies; a missing required tool blocks verification, not permission to fetch a fallback. Plain JS needs no invented TS project. Map actual source directories and TS projects, excluding generated output and neighbouring owners. Keep sound equivalents and preserve existing test, emit and build-mode commands. See [generated defaults](quality-gate/README.md#review-the-generated-defaults-before-running-them).

The same already-read manifests expose optional literal `react`/`react-dom`
declarations with exact manifest, owner, dependency section and JSON-quoted value.
This is [declared technical evidence](quality-gate/README.md#optional-declared-react-technical-evidence),
not verified versions, installation, support or framework execution. Peer-only
usage can belong to a library; application/DOM target, license and integrity remain
unknown. Optional absence or malformed dependency metadata adds no required gaps.
A human or LLM maps requirements and this evidence to check purpose using the same
explicit plan below; no broader product-discovery gate or automatic ideal toolchain
selection follows. Optional Bun defaults remain subject to the ownership rule above.

Audit/doctor also reports immediate-child Go marker candidates with exact owning
directory and marker path as unverified file presence. Root Go adapters remain
root-only. The [bounded scope and exclusions](quality-gate/README.md#immediate-child-go-marker-evidence)
leave deeper, linked, hidden and dependency/build layouts uninspected; discovery
errors remain unknown, independently of existing gap arithmetic. This evidence
does not parse modules or choose commands, runners, entrypoints or versions.
Inspect each candidate's documented commands before supplying an explicit plan.

After inspection, preview explicit commands with the read-only planner.

```sh
python3 quality-gate/adopt.py plan /path/to/project \
  --command test backend 'go test ./...' \
  --command test frontend 'npm run ui:check' \
  --command build frontend 'npm run bundle:ui'
```

A person and an LLM use identical arguments. Provenance is explicitly supplied/unverified,
and repeated task commands retain their order. The plan accepts existing inside-target
relative directories beyond detection coverage, displays proposed adoption-map rows,
remaining manual roles/tasks and paste-ready entries for the generated `COMMANDS` dict.
Partial selection is supported. Invalid selection or no selection exits 2 without a
snippet. See the [validation and manual-application contract](quality-gate/README.md#explicit-command-plan).
For an existing supported literal gate, use the
[reviewed application option](quality-gate/README.md#reviewed-gate-application-contract)
to review a display-only line-oriented diff with
`plan TARGET --preview-gate --command ...`. Quotes and hunk lines are directly
readable; backslashes, controls and non-ASCII use visible escapes. Do not paste
the display as source; the retained exact JSON block is authoritative for byte
copying after decoding. Apply with
`plan TARGET --apply-gate FINGERPRINT --command ...` using the preview value and
identical selections. This candidate appends missing commands, preserves existing
checks and refuses stale bytes. Changing applications retain original bytes/mode
in content-derived backups without manual relocation; exact matching regular
nonsymlink backups may be reused, while mismatches and a retained fixed temporary
path refuse. Historical backups are never automatically removed. See the linked
contract for naming and manual recovery. Unsuitable defaults require an explicit manual
decision. For manual transfer instead, merge every required check before replacing only selected lists; keep Makefile recipes under their existing owner. Update the authoritative adoption map and review the resulting diff. Gate execution requires separate authority. Broader role mapping
remains manual. This preview executes no selected command and supplies no readiness
certificate.

## 3. Establish the context

Reuse existing documents where they contain the required information. Add only missing information:

1. target-repository `AGENTS.md` with real paths, commands, boundaries, approvals, and a link to the authoritative adoption map;
2. Project Brief with requirements, constraints, acceptance conditions, and evidence links;
3. BDD rules, examples, and questions for the representative slice;
4. verification and validation record for the evaluated change.

The templates may be combined, renamed, or embedded in existing project documentation.

## 4. Implement one representative slice

Follow this chain:

1. identify the affected requirement and acceptance condition;
2. map rules, examples, expected observable results, and unresolved questions;
3. resolve consequential ambiguity or record the responsible assumption;
4. plan the small design up front (boundaries, invariants, dependencies) and identify the existing checks that own the affected behaviour;
5. state the expected result before running checks; for a reviewed specification use meaningful RED, GREEN and green refactoring, or a verified characterisation baseline for behaviour-preserving work; for an autonomous loop implement the smallest coherent slice and prove each new check fails on a wrong expectation or pre-change behaviour;
6. run affected unit, integration, and contract checks, keeping release claims on expectations outside the implementation loop (protected suites, external contracts, reviewed examples);
7. run the production-build Playwright journey or the target's equivalent browser check;
8. run bounded Midscene review when the slice contains a useful visual question;
9. exercise minimal diagnostic capture and independently check recovery when operational errors are in scope;
10. run the target's dependency and supply-chain checks;
11. bind each final report to the evaluated revision and relevant environment, keeping RED or negative-check baselines tied to their earlier revision;
12. complete the target repository's independent review and release process.

A failed deterministic check remains a failure. Midscene findings are advisory until the project validates that evaluation setup.

Keep independent review bounded. Repair concrete blockers and rerun affected evidence without starting an open-ended review programme.

When isolation applies, use deliberately fake canaries to distinguish an unsafe
inheritance or environment-file-loading control from the intended clean child
invocation. Record exactly which runtime, loader and invocation were tested;
a passing fixture does not qualify arbitrary application loaders. Keep these
experiments separate from real credentials. Assert presence booleans and use
allowlisted diagnostics: passing an entire environment mapping to an assertion
can print its values on failure. Never treat synthetic test logging as proof
that real environment values are safe to log.

### Asynchronous delivery check

Apply the [asynchronous commits and GitHub updates default](README.md#asynchronous-commits-and-github-updates) using the target's existing host and Git workflow. Identify the snapshot owner, the supported background operations and any required short Git write lock. Keep a single writer for each working tree and shared Git state. A delegated commit uses an isolated immutable snapshot; a shared changing index is not a safe queue.

Before claiming this works in a target, verify within its authorised test scope:

- Delay a push or remote update and show independent development can continue without its uncommitted edits entering the queued snapshot.
- Check that the remote revision, PR, ticket and review identify the intended commit. A newer revision must receive its own affected checks and review before integration.
- Fail a push and retry the retained revision safely. Confirm that no work is reported as published or deployed before verification, newer branch work is preserved, and holds and release gates still apply.

Report unsupported operations and unrun checks explicitly. Adopting these instructions alone does not implement background delivery or prove a speed improvement.

## 5. Report the result

Leave:

- the adoption stack map;
- affected requirements and scenarios;
- changed files;
- procedures and commands run;
- observed results and evidence locations;
- Midscene validation status and findings where used;
- Midscene validation-record path, agreement criteria, result, and approver when validated status is claimed;
- diagnostic isolation, field allowlist, opt-out, data, recovery and cleanup results where used;
- supply-chain results and accepted exceptions;
- evidence limits, unresolved risks, and responsible owners.

## Ready-to-use request

```text
Apply the cohesive stack from this playbook to the target repository.
Read STACK.md, then inspect the target's own instructions and tools.
Map every stack role to an existing equivalent, a justified default, N/A,
blocked, or not run. Give the reason for every disposition.
Keep sound equivalents and add only missing roles within current authority.
Apply Project Brief, BDD, test-guided implementation, deterministic checks, Playwright, bounded Midscene,
minimal diagnostics and recovery, supply-chain checks, and revision-bound evidence to one
representative slice. Plan the design and affected checks up front, state expected results before checking,
use RED/GREEN/REFACTOR for reviewed specifications and negative checks for autonomous loops, and keep release
claims on expectations outside the implementation loop. Run the target repository's required checks and report
results, evidence limits, substitutions, and unresolved risks.
```
