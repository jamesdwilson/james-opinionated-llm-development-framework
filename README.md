# James's opinionated LLM development framework

A playbook for developers and coding agents: turn a project brief into small, testable changes, then review the evidence before calling them done.

## TDD? BDD? What do LLMs perform best with?

Short answer: neither acronym is a magic spell you cast on the model.

- **BDD tells the LLM what to build.** "Make checkout simple" is too fuzzy to test. "A signed-out user adds a second item and sees the basket total update" gives it something concrete. Map the rules, examples and open questions, and write down the expected result before anyone runs a check. ([BDD and Example Mapping](#stack-bdd))
- **TDD only helps when the test means something.** Telling an agent "always write the test first" often makes it write weak tests, stop early because they pass, or burn tokens without fixing more bugs. Use RED → GREEN → REFACTOR when a human or reviewer owns the failing check. In an autonomous loop, plan the small design up front, implement the smallest slice, and prove each new check fails on a wrong expectation or the old behaviour. ([Test-guided implementation](#stack-tdd))
- **Do not let the agent mark its own homework.** An LLM can write the code and a test that agrees with its own mistake, and both will pass together. Let its tests guide the work; let protected suites, contracts, reviewed examples and a real journey through the production build decide whether it is done. ([Deterministic tests](#stack-deterministic-tests))

**In practice:** BDD examples with expected results up front, small slices with checks proven to fail, and an independent judge before calling anything done. The [research synthesis](research/model-evaluation-and-tdd.md) has the receipts.

## Two separate decisions

- **Is the environment ready?** Can this project reliably install dependencies, build, run and execute its checks in the stated environment? A reliable test setup does not guarantee that the tests cover the requirements.
- **Does the change meet the request?** Does this revision satisfy the ticket's acceptance criteria and respect the project brief? Passing the existing suite helps, but it does not prove the ticket is done.

The **brief** defines the purpose and constraints. The **ticket** defines the bounded change. Tests, user journeys and review provide evidence for accepting that change.

### Accepting an incoming change

The subject is **one exact revision**, not the environment or the project as a whole. Review it against three separate questions:

| Check | Question | Required evidence |
| --- | --- | --- |
| **Ticket compliance** | Does it deliver every acceptance criterion, without unapproved scope? | Each criterion maps to an observable result from the candidate and a test, inspection or demonstration that checks it. |
| **Brief alignment** | Does it respect the intended users, constraints and non-goals? | Review affected behaviour against the relevant brief clauses, including conflicts and relevant regressions. |
| **Goal contribution** | Does the delivered behaviour support the intended user outcome? | State the expected contribution and demonstrate the relevant user task. If the real outcome needs later user or production measurement, name that measure and leave the outcome unproven. |

**Example:** the goal is to avoid repeated setup; the brief says preferences persist locally without an account; the ticket asks to retain the selected language after restart. Check that the language survives restart, that the change neither requires an account nor sends preferences elsewhere, and that the user can resume without selecting the language again. This supports the intended task; it does not establish a measured reduction in real users' effort.

Use [`templates/VERIFICATION.md`](templates/VERIFICATION.md) to connect **criterion → check → observed result → exact revision**. Mark each required claim **supported**, **failed** or **unproven**. Missing evidence is unproven, not a pass. A ticket that conflicts with the brief needs the responsible owner's decision, not a silent reinterpretation by the agent.

Keep the conclusions separate: **environment ready**, **change accepted**, and **user outcome demonstrated** are different claims. Passing the existing suite or verifying evidence provenance cannot replace this comparison. Accept only when required claims are supported or explicitly changed or excepted by the responsible authority; disclose any outcome measurement that remains deferred.

## Design for independent change

- **Separate concerns; keep related decisions together.** Cohesion means the parts of a module serve the same purpose. Low coupling means other modules need little knowledge of its internals. Draw boundaries around decisions likely to change independently, rather than making a new layer for each step of a workflow. IEEE's SWEBOK collects the design principles; Parnas illustrates the trade-off by comparing two designs for the same program. [[39]](https://ieeecs-media.computer.org/media/education/swebok/swebok-v4.pdf#page=86) [[40]](https://doi.org/10.1145/361598.361623)
- **Make dependencies explicit.** When a capability needs storage, a clock or another service, expose only the operations it needs. Cockburn's ports-and-adapters pattern lets a test supply an alternative implementation through the same interface. Use this at meaningful boundaries, without adding an interface to every function. [[41]](https://alistair.cockburn.us/hexagonal-architecture)
- **Check what can change independently.** Ask whether a developer can implement and test one behaviour without editing an unrelated component or waiting for another team. DORA uses independent testability as a sign of loose coupling. Its delivery research supports aiming for that capability; it does not establish that more parallel workers will improve a given project. [[42]](https://dora.dev/capabilities/loosely-coupled-teams/)
- **Deliver small slices and integrate early.** Choose a small observable user action. Test it in isolation where useful, then exercise it with its real dependencies at the earliest authorised point. Integration and public release are separate decisions. Long-lived previews alone can hide incompatible assumptions. [[43]](https://dora.dev/capabilities/working-in-small-batches/) [[44]](https://martinfowler.com/articles/continuousIntegration.html)
- **Prefer the simplest design that meets the need.** Reuse the existing module and test tools when they provide the required boundary. Add a framework, separate service or preview application only for a concrete unmet need. The Agile Manifesto identifies simplicity and working software as guiding values. [[45]](https://agilemanifesto.org/principles.html)

**Web example:** A gallery can change its layout without changing how a drawing tool handles strokes. The drawing tool can test undo with in-memory storage while the gallery changes. A preview page is one option; an existing component test can suffice. Reuse the production feature code, then check the real journey: open the tool, draw, leave, return and recover the picture. That last check can catch storage or navigation defects that the isolated test cannot.

## Asynchronous commits and GitHub updates

**Adopted engineering default:** keep independent development moving while commits, pushes, PR updates and ticket updates are processed. The aim is to reduce waiting; no measured speed improvement is claimed. This is James's workflow choice, not a capability supplied by this playbook.

- Capture small, consistent, ticket-linked checkpoints. Serialise staging and commits in the owning checkout. A background committer needs an isolated, immutable snapshot and its own Git state; it must never stage a developer's changing working tree.
- Push completed commit IDs and update their linked PRs and tickets through the host's supported background workflow. Independent development can continue while this work, network requests or review are pending. Work that needs the unaccepted change still follows its dependency and integration rules.
- Tie local checks, review and publication results to the exact revision. A later edit does not inherit an earlier review. Preserve required commit checks, independent review, merge and deployment gates, protected edits and human holds.
- Report a failed push as unpublished work. Retain the exact pending revision for a safe retry; preserve newer branch work and never force-push or claim completion to hide a sync failure. Keep development, review, merge and live deployment states distinct on GitHub.
- Reuse native host and repository tools. Document an unsupported background step as a gap; do not add another AI controller or polling loop merely to implement this policy. Measure waiting time and correct delivery before claiming a speed gain.

Use the [adoption checks](ADOPT.md#asynchronous-delivery-check) before claiming a target implements this default. The [agent template](templates/AGENTS.md) carries the short operating rule.

## Start here

Start with the target repository's instructions and **one authorised task**.

Use the [consumer walkthrough](WALKTHROUGH.md) for the concise operator path: inspect, supply an explicit plan, apply reviewed commands, run the native test and report the scoped result.

- **Prepare the environment:** use [`quality-gate/`](quality-gate/README.md). Its `doctor` reports recognised configuration; it does not certify readiness. For an existing supported literal `gate.py`, use explicit plan → reviewed diff → confirmation → separately authorised native check; no installer is needed. With no existing gate and a matched adapter, optional `install` creates missing scaffolding and creates `GATE.md` only when no entry exists. Existing entries are preserved; reconcile current doctor output and manual requirements yourself. The tool requires Python 3.9+, installation requires Git, and generated tasks require the project's native toolchains. Prefer no script? [Follow the manual procedure](quality-gate/README.md#do-it-by-hand).
- **Apply the workflow:** follow [`ADOPT.md`](ADOPT.md), using [`STACK.md`](STACK.md) to map the roles to existing tools. Keep sound equivalents. Add a tool only when the task needs its role and installation is authorised.

Audit/doctor also reports [bounded immediate-child Go marker evidence](quality-gate/README.md#immediate-child-go-marker-evidence)
with exact owning directories as unverified file presence. Root adapters remain
root-only; inspect documented commands before supplying an explicit plan. Deeper
or excluded layouts remain uninspected and Go execution remains unverified.

Audit/doctor also shows [optional top-level `packageManager` intent](quality-gate/README.md#optional-package-manager-declaration-evidence)
from the same root/recognised Vite manifests, quoted with its owning directory as
declared/unverified. It does not select a manager by itself; the
[Bun marker rule](quality-gate/README.md#native-javascript-ownership) withholds optional
Bun defaults when ownership is ambiguous. Absent/unusable optional values add no
gaps. Use inspected explicit native plans.

Audit/doctor also reports [optional declared React technical evidence](quality-gate/README.md#optional-declared-react-technical-evidence)
from those same manifests, retaining dependency section and exact quoted value.
Declarations do not qualify installation, execution, application versus library or
browser applicability. A human or LLM maps requirements and evidence through the
same explicit plan; the report selects no toolchain.

Our [app-stack coverage register](research/app-stack-coverage.md) tracks ten
research-informed reference combinations. The first targets are React/Node,
Angular/ASP.NET Core and React/FastAPI; expansion to five is conditional.
These are priorities, not measured global combination ranks or a support allowlist.
Existing Go and other adoption work remains preserved.

For a coding agent:

```text
Read https://github.com/jamesdwilson/james-opinionated-llm-development-framework
Follow ADOPT.md and the target repository's own instructions.
Inspect its current tools and the authorised task. Map the applicable roles
using STACK.md; keep sound equivalents. Work on one bounded change.
Run the required checks and report results, evidence limits and unresolved gaps.
```

**Current status:** the playbook and Python adoption scaffolding exist. The [walkthrough](WALKTHROUGH.md) starts with the existing-gate route and separately retains historical scaffolding/manual transfer and native test success/failure. Reviewed application provides opt-in diff preview and fingerprint-confirmed
updates to an existing supported literal `gate.py`. Bounded independent source review
and a blind local consumer attempt passed, including preservation and repeat use.
A content-derived backup successor now addresses the observed manual relocation
between changing applications. Independent review passed, and a fresh blind consumer
completed three changing applications without moving any recovery history. This is bounded adoption evidence, not complete environment readiness. The [adoption-kit evidence](quality-gate/README.md) covers limited synthetic-fixture checks, not a complete consumer installation. Toybox has bounded independent acceptance for owned dependencies, a cold-copy installation and a no-recording journey, not automatic framework adoption. Kept's local acceptance is retained-record attribution because its referenced final review and raw evidence are unavailable in the current corpus. CFA's later setup remains partial. See [field evidence and limits](research/field-lessons.md) and the [supported/manual scope and proposed consumer capability map](CONSUMER-ADOPTION.md#consumer-capability-state-map).

## Language and native feedback

Static checking, written annotations and compiler diagnostics are separate inputs.
In controlled Shplait repairs, richer type diagnostics helped agents. Specialised
type-constrained decoding also improved benchmark outcomes in a TypeScript subset.
An older token/line-completion study found small improvements when annotations
were removed. These task-specific findings establish no universal language advantage.
[[29]](https://arxiv.org/html/2606.01522v2) [[31]](https://arxiv.org/pdf/2504.09246v2) [[30]](https://arxiv.org/pdf/2304.12269)

MultiPL-E associates language frequency with stronger average completion results,
with niche-language exceptions. Longtail-SWE reports strong Haskell and Erlang
subset outcomes, with task-selection and configuration limits. Popularity is a
proxy for possible training exposure. Task mix and documentation quality need
separate inspection, and low popularity supplies no documentation-quality verdict.
[[32]](https://arxiv.org/html/2208.08227) [[33]](https://arxiv.org/html/2611.10304v2)

Haskell is statically typed. Erlang is dynamically typed with specifications and
Dialyzer analysis. BEAM is a virtual machine, and statically typed Gleam provides
a BEAM-language contrast. The inspected evidence establishes no measured Gleam
agent result. Official language definitions supply capability evidence.
[[34]](https://www.haskell.org/) [[35]](https://www.erlang.org/doc/system/typespec.html) [[36]](https://gleam.run/frequently-asked-questions/)

Our operational policy is to retain and use applicable project-native compiler,
typechecker or analysis diagnostics alongside behavioral checks. Keep command
mapping owner-reviewed through the existing explicit plan and reviewed application
bridge. Review required checks before explicitly replacing a selected manual role.
Language, typing and popularity labels alone never establish support, readiness or
agent success. The [research note](research/language-and-feedback.md) separates
strong typing, annotations, feedback, exposure and evidence limits. Transfer to
the current pinned agent remains unknown.

## Execution parameters proposal

The [execution-parameters research note](research/execution-parameters.md) proposes
portable authority, dependency, ownership and evidence principles alongside
project-calibrated numerical settings. The inspected studies show conditional
coordination outcomes. Applicable worker budgets and reporting/recovery intervals
remain unknown. Model-selection and handoff advice stays platform-neutral: reuse
host capabilities rather than prescribe separate routing software. This
documentation proposal awaits an adoption decision.
[[37]](https://arxiv.org/html/2512.08296v3) [[38]](https://arxiv.org/html/2603.21489v2)

### Model selection and sub-agents

**Why this is research-informed:**

- *Towards a Science of Scaling Agent Systems* finds that coordination benefits depend on task structure, model capability and architecture; some evaluated settings become worse with multiple agents. This supports choosing delegation for the actual task, not assuming more workers are better. [[37]](https://arxiv.org/html/2512.08296v3)
- *Effective Strategies for Asynchronous Software Engineering Agents* reports gains from a workflow combining dependency-aware delegation, isolated workspaces and test-verified integration. It also reports higher API costs and longer end-to-end runtimes than the corresponding single-agent baselines in its main comparisons (Table 2). This supports deliberate coordination and judging the complete result, rather than counting active workers or assuming parallelism saves money. The study does not isolate each workflow element's causal contribution. [[38]](https://arxiv.org/html/2603.21489v2)

The practical inference is to start simple and add coordination when the task justifies it. The inspected evidence does **not** establish a universally best model, reasoning-effort setting, worker count or cost per accepted change. A capable-generalist baseline, bounded escalation and our one-writer rule are engineering choices informed by those findings, not independently proven optima. Keeping host-native mechanisms instead of adding routing software is our scope and simplicity choice, not an experimentally established winner.

The following are proposed engineering defaults, not a measured universal optimum:

- **Start with one capable generalist.** Choose the model and reasoning budget for the project's acceptance criteria, privacy constraints and spending limits. Compare the total cost of an accepted result, including failed attempts and review, rather than token prices alone. This framework prescribes no model brand or maximum-effort default.
- **Escalate for a reason.** Use applicable native checks first. Request more reasoning, a different capability or a stronger model when an observed failure or consequential uncertainty justifies it. Keep retries bounded and respect the project's approval and provider boundaries.
- **Delegate selectively.** Use sub-agents for useful independent research, separate-resource implementation or an independent review. Do small mechanical edits directly. Give each worker a bounded task, necessary context, permitted tools and a named result consumer. Keep one writer per resource and verify returned evidence before accepting the result.
- **Keep the mechanism in the host.** Reuse supported model-selection, effort and delegation controls. A prose instruction cannot supply a missing capability or guarantee that a model handoff preserves context, tools or permissions.

**Recommended home:** explain the reasoning and evidence limits here; put only the short, project-approved operating rules in the target repository's `AGENTS.md`, using `templates/AGENTS.md`. Keep actual model identifiers, effort settings and spending controls in the host's configuration. This proposal does not itself change that template, adopt agent instructions or implement model selection.

*Routing scope note:* no separate router is part of this stack. This review has not established a routing cost/quality benefit for this framework's coding workload; that is not a claim that routing research does not exist. Router selection, installation and integration remain outside scope.

## The workflow

Our chosen sequence is **brief → examples + expected results → plan the slice and affected checks → implement → affected checks and a real production-build journey → revision-bound evidence → independent review**. Research supports parts of it, not the complete package; see [the evidence and its limits](#what-the-research-does-and-does-not-prove).

The diagram groups the roles, not a requirement to install every tool. Select checks for the task and record what applies, what ran and what remains unproven.

```mermaid
flowchart LR
    subgraph SHAPE["shape it"]
        B["Project Brief"] --> D["BDD examples<br/>+ expected results"]
    end
    subgraph PROVE["prove it"]
        T["plan slice +<br/>affected checks"] --> U["implement +<br/>unit, integration,<br/>contract checks"]
    end
    subgraph FEEL["exercise it"]
        P["production-build<br/>Playwright journeys"] --> M["Midscene UX"] --> X["diagnostics + recovery"]
    end
    subgraph BIND["bind it"]
        S["supply chain"] --> E["revision-bound evidence"] --> R["independent review"]
    end
    SHAPE --> PROVE --> FEEL --> BIND
```

Keep verification bite-sized: one behaviour or claim per task. Run broader checks at the change's acceptance boundary. A later check cannot excuse a failed requirement.

<a id="the-quality-gate-a-ready-environment"></a>
```mermaid
flowchart LR
    QG["environment checks<br/>can the setup run reliably?"] --> E["results tied to<br/>revision and environment"]
    E --> CH["change review<br/>does it meet the ticket and brief?"]
```

## What gets the final say

The [CFA and Kept field lessons](research/field-lessons.md) explain our practical defaults: native commands, real worker isolation, production-built journeys, safe restart and one bounded review. These are project experience, not universal research findings.

Each decision should follow the source that actually owns it:

- stakeholders and product requirements for intended outcomes;
- laws, standards, policies, and contracts for mandatory constraints;
- schemas, interfaces, source code, and existing tests for current technical contracts;
- verification and validation evidence for the claims those methods can actually answer;
- empirical research within its studied population, tasks, measures, and limitations;
- official documentation for a tool's supported capabilities.

Treat the stack as a useful default, not a rule you have to follow. It does not outrank the law, a product decision, or a proven project-specific constraint.

## Suggested stack

| Role | Purpose |
| --- | --- |
| [Project Brief](#stack-project-brief) | Define users, outcomes, constraints and acceptance conditions. |
| [BDD and Example Mapping](#stack-bdd) | Clarify rules, examples and open questions before implementation. |
| [Test-guided implementation](#stack-tdd) | Plan up front, prove checks can fail, and use RED, GREEN, REFACTOR where a reviewed check leads. |
| [Deterministic tests](#stack-deterministic-tests) | Check rules, boundaries and contracts reproducibly. |
| [Bun](#stack-bun) | Default JavaScript runtime, package manager and test runner. |
| [Playwright](#stack-playwright) | Exercise user-visible behaviour in a browser. |
| [Midscene](#stack-midscene) | Add bounded, advisory checks of interface clarity. |
| [Diagnostics and recovery](#stack-diagnostics) | GlitchTip + MCP: local by default, cloud by user choice; rollout not activated. |
| [Supply-chain checks](#stack-supply-chain) | Inspect dependencies and available advisories. |
| [Revision-bound evidence](#stack-revision-evidence) | Identify exactly what was tested and under which conditions. |
| [Independent review](#stack-independent-review) | Challenge coverage, results and conclusions. |

## How each piece works

Each section explains the role, its evidence boundary and the supporting sources.

<a id="stack-project-brief"></a>
### 1. Project Brief (P-01)

A Project Brief gives the LLM a map before asking it to drive. It says who the product is for, what success looks like, what is out of scope, and what evidence counts. That helps a fluent agent avoid building a polished answer to the wrong question.

**Under the hood:** capture purpose, outcomes, stakeholders, context, scope, requirements, quality attributes, constraints, assumptions, risks, decisions, acceptance conditions, and evidence links. ISO/IEC/IEEE 29148 covers requirements-engineering processes and information items. [[1]](https://www.iso.org/standard/72089.html) NASA's Systems Engineering Handbook covers stakeholder expectations, operational concepts, requirements, verification, and validation. [[2]](https://www.nasa.gov/wp-content/uploads/2018/09/nasa_systems_engineering_handbook_0.pdf) ISO/IEC 25010 supplies a product-quality model. [[3]](https://www.iso.org/standard/78176.html) Goal-oriented requirements engineering connects goals, requirements, and rationale. [[4]](https://webperso.info.ucl.ac.be/~avl/files/RE01.pdf)

Use [`templates/PROJECT_BRIEF.md`](templates/PROJECT_BRIEF.md). Give each material requirement a stable ID (`R-001`) and point code, tests, and ticket-linked commits back to it with `Refs: R-001`; `tools/verify_playbook.py` checks that those links resolve in both directions.

<a id="stack-bdd"></a>
### 2. BDD and Example Mapping (P-02)

BDD turns fuzzy language into examples people can actually discuss. "Make checkout simple" is vague. A few concrete examples of what happens, what can go wrong, and how the user recovers give the LLM something solid to build.

**Under the hood:**

```mermaid
flowchart LR
    R["requirement"] --> E["rules + examples<br/>+ open questions"]
    E --> X["expected observable<br/>result per example"]
    X --> G["given, when, then:<br/>normal, boundary,<br/>failure, recovery"]
```

Use Example Mapping for discovery. [[13]](https://cucumber.io/docs/bdd/example-mapping/) NASA supports operational scenarios as part of understanding expected use. [[2]](https://www.nasa.gov/wp-content/uploads/2018/09/nasa_systems_engineering_handbook_0.pdf) TiCoder and ClarifyGPT provide empirical support for concrete tests and targeted clarification within their studied tasks. [[7]](https://arxiv.org/abs/2404.10100) [[8]](https://arxiv.org/abs/2310.10996)

Write the observable expected result beside each example before anyone runs a check. That predict-before-check habit comes from EXACT Coding's practitioner workflow (Example Mapping, a human-verified test list, then test-first increments); we keep the habit without adopting another framework or gate. [[62]](https://www.codecentric.de/en/knowledge-hub/blog/exact-coding-with-ai)

Use [`templates/JOURNEYS.md`](templates/JOURNEYS.md).

<a id="stack-tdd"></a>
### 3. Test-guided implementation (P-03)

Tests help most when they check what the user actually needs, rather than what the code happens to do. The trap is treating "write more tests" or "always do TDD" as a magic ritual. An agent left to grade its own homework can write a test that agrees with its own mistake, stop early because its weak tests pass, or burn tokens without fixing more bugs.

The research points to a simpler rule: decide what "working" looks like before you run anything, plan the small design up front, and make sure every new check can actually fail. Then:

- **Human-paired or reviewed specification:** use RED, GREEN, REFACTOR. Write or identify the meaningful failing check first, make the smallest coherent change that satisfies it, and refactor while checks stay green.
- **Autonomous agent loop:** skip the step-by-step TDD ceremony. Implement the smallest coherent slice, prove each new check fails on a wrong expectation or the pre-change behaviour, and run the affected checks plus the real production-build journey.

```mermaid
flowchart LR
    P["plan small design +<br/>affected checks"] --> X["write down expected<br/>result before running"]
    X --> R{"how is the slice<br/>specified?"}
    R -->|"reviewed check"| G["RED → GREEN → REFACTOR"]
    R -->|"autonomous loop"| N["implement smallest slice +<br/>prove new checks fail"]
    R -->|"no behaviour change"| C["verify green<br/>characterisation baseline"]
    G --> B["affected checks +<br/>production-build journey"]
    N --> B
    C --> B
    B --> V{"green on external<br/>oracles?"}
    V -->|"no: repair"| P
    V -->|"yes"| E["bind evidence to<br/>candidate revision"]
```

If behaviour should not change, start from a verified green characterisation instead of manufacturing a failure.

**What the evidence says in plain terms:**

- **Telling an agent to "do TDD" does not make it reliable.** On 192 one-shot black-box tasks with one model, a strict test-first prompt lowered pass rates and raised cost by 55% as agents stopped early on weak tests they wrote themselves [[48]](https://github.com/kunchenguid/programbench-bench/blob/main/blog/does-tdd-help-coding-agents/index.md). A small blinded comparison (three tasks, LLM judge) ranked non-TDD solutions slightly higher on design and test quality, with both non-TDD runs planning the full design up front [[49]](https://martinfowler.com/articles/exploring-gen-ai/tdd-in-the-agent-loop.html), and Dan Luu found TDD prompting doubled test count while underperforming default prompting [[60]](https://danluu.com/agentic-testing/). Tests still help when they are representative and feedback is specific [[11]](https://arxiv.org/abs/2610.13065) [[12]](https://arxiv.org/abs/2509.24148) [[15]](https://arxiv.org/abs/2605.17242).
- **Knowing which tests to run beats barking orders.** In TDAD, a simple map from source files to tests cut test-level regressions from 9.94% under a procedural TDD prompt to 1.82%, though overall resolution did not move [[57]](https://arxiv.org/abs/2603.17973).
- **A test that genuinely reproduces the bug works, whoever wrote it.** TDFlow resolved 94.3% of benchmark issues with human-written tests and 68.0% with self-written ones, but reached 93.3% when its generated tests were valid fail-before/pass-after reproductions [[56]](https://arxiv.org/abs/2510.23761). Those studies used SWE-bench Verified, which OpenAI later retired over test-quality and contamination problems, so treat them as evidence about how agents behave, not league-table scores [[53]](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified).

None of this proves one universal sequence. Use RED, GREEN, REFACTOR where a reviewed check leads; use up-front design, prediction, negative checks and boundary verification in autonomous loops. See [`research/model-evaluation-and-tdd.md`](research/model-evaluation-and-tdd.md) for the full numbers and benchmark-reading rules (SWT-Bench, coverage vs mutation, fail-before/pass-after limits, and contamination). [[46]](https://arxiv.org/abs/2406.12952) [[47]](https://swtbench.com/) [[50]](https://arxiv.org/html/2410.00752v2) [[51]](https://arxiv.org/html/2605.18004) [[52]](https://arxiv.org/html/2501.10711v4) [[54]](https://livecodebench.github.io/) [[55]](https://arxiv.org/html/2610.12289)

<a id="stack-deterministic-tests"></a>
### 4. Deterministic tests (P-04)

Deterministic tests check observable behaviour under controlled inputs and conditions. For example, a persistence test can check whether a saved preference survives restart.

A green run only proves what its assertions actually check. When the same agent writes both the code and the test, it can bake its own misunderstanding into both. Across 86,156 agent-authored test-file patches, 80.2% had weak or no explicit checks on the expected result [[59]](https://arxiv.org/abs/2606.18168). In 5,000 recorded agent runs, pushing agents to write more tests did not significantly change how many issues they resolved, while raising cost for three models [[58]](https://arxiv.org/abs/2602.07900). In practitioner reports, thousands of green agent-written unit tests still missed real defects that end-to-end user journeys caught [[61]](https://stack72.dev/your-agent-written-tests-arent-real-tests/).

So let the agent's own tests guide its work, but do not let them be the only judge. Prove each new test fails on a wrong expectation or the old behaviour, and base release claims on expectations the agent cannot quietly rewrite: protected test suites, external contracts or schemas, examples a person or reviewer signed off, and a real journey through the production build.

```mermaid
flowchart LR
    subgraph SELF["inside the edit: guides the agent"]
        A["agent writes code + tests"] --> N["prove new checks fail<br/>on wrong or old behaviour"]
    end
    subgraph EXT["outside the edit: decides done"]
        O1["protected suites"] --- O2["external contracts<br/>+ reviewed examples"]
        O2 --- O3["production-build<br/>browser journey"]
    end
    SELF --> EXT --> D["accept or reject"]
```

**Under the hood:** use the simplest test that can answer the question reliably:

```mermaid
flowchart LR
    U["unit<br/>pure rules"] --> I["integration<br/>persistence, services"] --> C["contract<br/>schemas, interfaces"] --> B["browser<br/>rendered journeys"]
```

Test level is not independence: a browser test written to match the agent's own wrong assumption is still self-graded. Program structure can also reduce ambiguity for coding agents. Skeleton Coding reports benefits from structural specifications in its evaluated settings. [[14]](https://arxiv.org/abs/2610.38214)

The exact split is a stack convention. Keep an existing test layer when it already answers the same question cleanly.

<a id="stack-bun"></a>
### 5. Bun (P-05)

Bun earns its place by replacing a small pile of JavaScript tooling with one fast tool. It can run the code, install packages, and run tests, which means less setup and fewer version seams for people and LLMs to keep straight.

**Under the hood:** Bun's test runner is designed to feel familiar to Jest users. [[18]](https://bun.com/docs/test) Bun's own benchmark reports `bun install` as up to 25 times faster than npm. Bun also limits dependency lifecycle scripts to trusted packages, including a built-in allowlist. Those are useful defaults, not a promise that every Bun application will be faster or safer than every Node application. [[27]](https://bun.com/docs/pm/cli/install) [[28]](https://bun.com/docs/pm/lifecycle)

If you're a big fan of Node or do not want to use Bun, don't worry about it. Keep Node when it is working well. Bun's package manager can also be used in an existing Node project, so trying it does not have to be an all-or-nothing migration. [[27]](https://bun.com/docs/pm/cli/install)

<a id="stack-playwright"></a>
### 6. Playwright (P-06)

Playwright closes the awkward gap between "the function passed" and "the app works." It opens the real page, clicks the real controls, reloads, and checks what is actually visible to expose user-facing failures lower-level tests may miss.

![Playwright trace viewer: every action on a timeline with snapshots](images/playwright-trace-viewer.png)

*The trace viewer: every action on a timeline, with before/after snapshots and the exact click position. Image: Playwright documentation.*

**Under the hood:** Playwright owns critical rendered journeys including visible state, interaction, permissions, reloads, client-side recovery, and user-observable persistence. It recommends isolated tests, user-facing assertions, resilient locators, and web-first waiting. [[16]](https://playwright.dev/docs/best-practices) Its planner, generator, and healer agents can assist test creation while executable assertions remain the behavioural evidence. [[17]](https://playwright.dev/docs/test-agents)

<a id="stack-midscene"></a>
### 7. Midscene (P-07)

Midscene adds AI-assisted interaction and visual assertions through Playwright. Use it to flag possible interface problems, such as an unclear next step, rather than treating its judgement as proof of usability. [[19]](https://midscenejs.com/integrate-with-playwright.html)

Use it for narrow questions such as:

- Is the required choice understandable?
- Is the next action visually apparent?
- Does the completed state explain what happened?
- Is the recovery path visible after the exercised failure?

![Midscene playground: natural-language actions against a live page](images/midscene-playground.png)

*The playground: describe an action in words, watch it drive the page visually. Image: Midscene documentation.*

**Under the hood:** Midscene is advisory by default. It cannot overrule a failed deterministic check. Count its output as release evidence only after the project has validated the model, prompt, fixtures, and agreement with responsible human judgement.

<a id="stack-bugsink"></a>
<a id="stack-diagnostics"></a>
### 8. Minimal diagnostics and recovery (P-08)

**Selected direction: GlitchTip with MCP, local by default.** Users may explicitly choose cloud hosting. Never fall back to cloud silently. [DIAGNOSTICS.md](DIAGNOSTICS.md) records the policy and integration boundaries; no service or upload is activated by adopting this document. Native tests still prove failure and recovery independently.

**Collection must be obvious and easy to stop:** show the fields and destination before collection; the product must honour both `OTEL_SDK_DISABLED=true` and `DO_NOT_TRACK=1`, including non-OTel collection paths. No raw logs, source code, prompts or stable device identifiers by default. Activation requires appropriate consent and verified credentials, access and limits for the chosen deployment. [DIAGNOSTICS.md](DIAGNOSTICS.md) separates current policy from historical provider assumptions. This playbook does not collect or upload anything merely by being installed.

```mermaid
flowchart LR
    F["synthetic operation<br/>chosen by the requirement"] --> C["minimal local report<br/>approved cloud destination"]
    C --> R["recovery verified<br/>by its owning layer"]
    R --> X["opt-out + limits<br/>verified separately"]
```

<details>
<summary>Historical Bugsink illustration, preserved rather than deleted</summary>

Bugsink was the earlier error-tracking default. Existing integrations and evidence are not automatically migrated. Its documentation establishes its historical role, not acceptance of the new diagnostics path. [[20]](https://www.bugsink.com/docs/)

![Bugsink: the stacktrace at the centre of the interface](images/bugsink-stacktrace.webp)

*Historical illustration. Image: bugsink.com.*

</details>

<a id="stack-supply-chain"></a>
### 9. Supply-chain checks (P-09)

Supply-chain checks answer the question hidden behind "it installed": what did we actually install? They make dependency changes visible, check known advisories, and can keep very new package releases out until they have had time to settle.

**Under the hood:** keep dependency changes boring and reversible. For Bun projects:

```mermaid
flowchart LR
    L["commit the lockfile"] --> R["review graph changes"] --> A["bun audit<br/>resolved graph"]
    A --> T["minimumReleaseAge<br/>per risk policy"] --> X["record exceptions<br/>and rollback"]
```

Bun documents its audit command and release-age control. [[21]](https://bun.com/docs/pm/cli/audit) [[22]](https://bun.com/docs/runtime/bunfig) [[27]](https://bun.com/docs/pm/cli/install) NIST's Secure Software Development Framework supplies broader secure-development guidance. [[23]](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-218.pdf)

The release-age filter applies during new resolution. It does not go back and judge packages already present in `bun.lock`. An audit may also skip a scoped registry that has no advisory endpoint without changing the exit code. Record both conditions. This playbook does not set one universal quarantine period; the responsible security authority owns that choice.

<a id="stack-revision-evidence"></a>
### 10. Evidence tied to the exact build (P-10)

Evidence tied to the build gets rid of the vague "it passed on my machine yesterday" claim. Every test result points to the exact commit, build, commands, and environment that produced it.

**Under the hood:** record the project-native revision identity, exact commands or procedures, observed results, report locations, relevant environment facts, and evidence limits. Use a clean commit, release artefact, or another identity the project already trusts. Keep baseline or negative checks (RED runs and deliberate-break checks on earlier revisions) tied to the revision where they ran; final claims belong to the evaluated candidate revision. SLSA provenance provides a model for connecting an artefact to its build context. [[24]](https://slsa.dev/spec/v1.2/provenance) A controlled traceability experiment found maintenance benefits for its participants and projects. [[5]](https://www.patrickmaeder.de/pdf/ICSM2012_maeder_egyed_AssessingEffectOfRequirementsTraceability.pdf) An industrial multi-case study documents both the use and communication limits of tests as requirements. [[6]](https://doi.org/10.1016/j.infsof.2016.03.008)

Use [`templates/VERIFICATION.md`](templates/VERIFICATION.md).

<a id="stack-independent-review"></a>
### 11. Fresh eyes before done (P-11)

Fresh eyes matter because the builder already knows what they intended. A separate reviewer sees only what the exact revision and its evidence actually prove, which makes weak tests, stale evidence, missing requirements, and overconfident conclusions easier to spot.

**Under the hood:** record what changed, what ran, what passed, what remains uncertain, and who owns the next decision. OpenAI and Anthropic engineering reports emphasise repository legibility, mechanical checks, durable progress, and useful handoffs in long-running agent work. [[25]](https://openai.com/index/harness-engineering) [[26]](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents)

The project can choose the reviewer and handoff format. The important bit is that the final challenge is genuinely independent of the person or agent that made the change.

## Repository instructions

Keep `AGENTS.md` short enough that an agent can actually use it. Connect the stack to the target repository's real paths, commands, boundaries, and evidence. One study found generated context files could reduce success and increase inference cost in several evaluated settings; its aggregate success differences were not statistically significant. [[9]](https://arxiv.org/abs/2602.11988) Another associated existing `AGENTS.md` files with lower median runtime and output-token use while leaving comprehensive semantic-correctness evaluation open. [[10]](https://arxiv.org/abs/2601.20404)

Neither study validates this template or tells us the perfect file length. [`templates/AGENTS.md`](templates/AGENTS.md) is simply the format chosen here.

<a id="adoption-rule"></a>
## Less is more

Keep sound existing tools and record their roles in the stack map. Add only what closes a demonstrated gap. This is a design choice, not a guarantee that fewer dependencies or shorter instructions always produce better results.

## What the research does and does not prove

**Clarify intent before generating code.** TiCoder describes “guided intent clarification (i.e., partial formalization) through tests”. Its study with 15 programmers found better evaluation of generated code; its separate benchmark used idealized user feedback rather than ordinary project work. [[7]](https://arxiv.org/abs/2404.10100)

**Use tests to guide implementation.** TENET describes “defining tests as executable specifications” and reports improvements on RepoCod and RepoEval with representative tests, retrieval and iterative failure analysis. That supports test-guided generation in those settings, not a universal verdict on full RED/GREEN/REFACTOR. [[12]](https://arxiv.org/abs/2509.24148)

**Do not let the agent grade its own homework.** Across TDFlow, TDAD, Chen et al. and Banik et al., what helped was a check that genuinely reproduces the bug, knowing which tests cover the change, and keeping final expectations outside the implementation loop. Test volume and RED/GREEN narration on their own did not. [[56]](https://arxiv.org/abs/2510.23761) [[57]](https://arxiv.org/abs/2603.17973) [[58]](https://arxiv.org/abs/2602.07900) [[59]](https://arxiv.org/abs/2606.18168)

**Keep the conclusion proportional to the evidence.** The full workflow and tool defaults are our engineering choices. The cited engineering reports describe experience, not controlled proof of this framework. A capability page establishes a supported function, not superiority; a study supports only the tasks, population and measures it examined.

[`research/practice-map.md`](research/practice-map.md) separates standards and handbook guidance, empirical studies, documented capabilities, engineering reports and our stack choices. [`research/model-evaluation-and-tdd.md`](research/model-evaluation-and-tdd.md) synthesises the agent-testing and TDD evidence.

## Repository map

- [`STACK.md`](STACK.md): roles, defaults, substitutions, and evidence boundaries.
- [`ADOPT.md`](ADOPT.md): agent-facing adoption procedure.
- [`AGENTS.md`](AGENTS.md): maintenance instructions for this source repository.
- [`templates/PROJECT_BRIEF.md`](templates/PROJECT_BRIEF.md): requirements overview.
- [`templates/JOURNEYS.md`](templates/JOURNEYS.md): BDD rules and scenarios.
- [`templates/VERIFICATION.md`](templates/VERIFICATION.md): verification, validation, and evidence record.
- [`templates/AGENTS.md`](templates/AGENTS.md): target-repository instruction template.
- [`checklists/release.md`](checklists/release.md): cohesive-stack completion check.
- [`examples/cohesive-adoption.md`](examples/cohesive-adoption.md): worked example.
- [`research/practice-map.md`](research/practice-map.md): evidence map and limits.
- [`research/model-evaluation-and-tdd.md`](research/model-evaluation-and-tdd.md): test-oracle and agent-loop TDD synthesis.
- [`research/sources.json`](research/sources.json): citation ledger.
- [`tools/verify_playbook.py`](tools/verify_playbook.py): citation and local-link checks.

## Verify this repository

```bash
python3 tools/verify_playbook.py
```

## Sources

- [[1]](https://www.iso.org/standard/72089.html) ISO/IEC/IEEE 29148:2018 Requirements Engineering
- [[2]](https://www.nasa.gov/wp-content/uploads/2018/09/nasa_systems_engineering_handbook_0.pdf) NASA Systems Engineering Handbook, Revision 2
- [[3]](https://www.iso.org/standard/78176.html) ISO/IEC 25010:2023 Product Quality Model
- [[4]](https://webperso.info.ucl.ac.be/~avl/files/RE01.pdf) van Lamsweerde, *Goal-Oriented Requirements Engineering: A Guided Tour*
- [[5]](https://www.patrickmaeder.de/pdf/ICSM2012_maeder_egyed_AssessingEffectOfRequirementsTraceability.pdf) Mäder and Egyed, *Assessing the Effect of Requirements Traceability for Software Maintenance*
- [[6]](https://doi.org/10.1016/j.infsof.2016.03.008) Bjarnason et al., *A Multi-Case Study of Agile Requirements Engineering and the Use of Test Cases as Requirements*
- [[7]](https://arxiv.org/abs/2404.10100) *LLM-Based Test-Driven Interactive Code Generation: User Study and Empirical Evaluation*
- [[8]](https://arxiv.org/abs/2310.10996) *ClarifyGPT: Empowering LLM-based Code Generation with Intention Clarification*
- [[9]](https://arxiv.org/abs/2602.11988) *Evaluating AGENTS.md: Are Repository-Level Context Files Helpful for Coding Agents?*
- [[10]](https://arxiv.org/abs/2601.20404) *On the Impact of AGENTS.md Files on the Efficiency of AI Coding Agents*
- [[11]](https://arxiv.org/abs/2610.13065) *TestSuiteBench: Coding Agents Struggle to Generate Strong Test Suites from Specifications*
- [[12]](https://arxiv.org/abs/2509.24148) *TENET: One Step Toward Test-Driven Development for Repository-Level Code Generation*
- [[13]](https://cucumber.io/docs/bdd/example-mapping/) Cucumber Example Mapping
- [[14]](https://arxiv.org/abs/2610.38214) *Skeleton Coding: Program Structure as a Specification for Agents*
- [[15]](https://arxiv.org/abs/2605.17242) *From Runnable to Shippable: Multi-Agent Test-Driven Development for Generating Full-Stack Web Applications from Requirements*
- [[16]](https://playwright.dev/docs/best-practices) Playwright Best Practices
- [[17]](https://playwright.dev/docs/test-agents) Playwright Test Agents
- [[18]](https://bun.com/docs/test) Bun Test Runner
- [[19]](https://midscenejs.com/integrate-with-playwright.html) Midscene Playwright Integration
- [[20]](https://www.bugsink.com/docs/) Bugsink Documentation
- [[21]](https://bun.com/docs/pm/cli/audit) Bun Audit
- [[22]](https://bun.com/docs/runtime/bunfig) Bun Configuration
- [[23]](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-218.pdf) NIST Secure Software Development Framework
- [[24]](https://slsa.dev/spec/v1.2/provenance) SLSA Provenance
- [[25]](https://openai.com/index/harness-engineering) OpenAI Harness Engineering
- [[26]](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents) Anthropic Effective Harnesses for Long-Running Agents
- [[27]](https://bun.com/docs/pm/cli/install) Bun Install and Minimum Release Age
- [[28]](https://bun.com/docs/pm/lifecycle) Bun Lifecycle Scripts
- [[29]](https://arxiv.org/html/2606.01522v2) *Type-Error Ablation and AI Coding Agents*
- [[30]](https://arxiv.org/pdf/2304.12269) *Enriching Source Code with Contextual Data for Code Completion Models: An Empirical Study*
- [[31]](https://arxiv.org/pdf/2504.09246v2) *Type-Constrained Code Generation with Language Models*
- [[32]](https://arxiv.org/html/2208.08227) *MultiPL-E: A Scalable and Extensible Approach to Benchmarking Neural Code Generation*
- [[33]](https://arxiv.org/html/2611.10304v2) *Longtail-SWE: High-Quality SWE Tasks for Underrepresented Languages*
- [[34]](https://www.haskell.org/) Haskell Language
- [[35]](https://www.erlang.org/doc/system/typespec.html) Erlang Types and Function Specifications
- [[36]](https://gleam.run/frequently-asked-questions/) Gleam Frequently Asked Questions
- [[37]](https://arxiv.org/html/2512.08296v3) *Towards a Science of Scaling Agent Systems*
- [[38]](https://arxiv.org/html/2603.21489v2) *Effective Strategies for Asynchronous Software Engineering Agents*
- [[39]](https://ieeecs-media.computer.org/media/education/swebok/swebok-v4.pdf#page=86) *Guide to the Software Engineering Body of Knowledge, v4, Software Design*
- [[40]](https://doi.org/10.1145/361598.361623) Parnas, *On the Criteria To Be Used in Decomposing Systems into Modules*
- [[41]](https://alistair.cockburn.us/hexagonal-architecture) Cockburn, *Hexagonal Architecture*
- [[42]](https://dora.dev/capabilities/loosely-coupled-teams/) DORA, *Capabilities: Loosely coupled teams*
- [[43]](https://dora.dev/capabilities/working-in-small-batches/) DORA, *Capabilities: Working in small batches*
- [[44]](https://martinfowler.com/articles/continuousIntegration.html) Fowler, *Continuous Integration*
- [[45]](https://agilemanifesto.org/principles.html) *Principles behind the Agile Manifesto*
- [[46]](https://arxiv.org/abs/2406.12952) *SWT-Bench: Testing and Validating Real-World Bug-Fixes with Code Agents*
- [[47]](https://swtbench.com/) SWT-Bench Official Leaderboard
- [[48]](https://github.com/kunchenguid/programbench-bench/blob/main/blog/does-tdd-help-coding-agents/index.md) *Does TDD Help Coding Agents? (ProgramBench)*
- [[49]](https://martinfowler.com/articles/exploring-gen-ai/tdd-in-the-agent-loop.html) Böckeler, *TDD inside the agent loop*
- [[50]](https://arxiv.org/html/2410.00752v2) *TestGenEval: A Real World Unit Test Generation and Test Completion Benchmark*
- [[51]](https://arxiv.org/html/2605.18004) *SWEPatchTest: A Benchmark for Evaluating Generated Tests Against Both Correct and Incorrect Patches*
- [[52]](https://arxiv.org/html/2501.10711v4) *How2Bench: Evaluating Code Generation Benchmarks*
- [[53]](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified) OpenAI, *Why we no longer evaluate SWE-bench Verified*
- [[54]](https://livecodebench.github.io/) *LiveCodeBench: Holistic and Contamination Free Evaluation of Large Language Models for Code*
- [[55]](https://arxiv.org/html/2610.12289) *TestPrism: Evaluating LLM-Generated Tests Across Multiple Implementations*
- [[56]](https://arxiv.org/abs/2510.23761) *TDFlow: Agentic Workflows for Test Driven Development*
- [[57]](https://arxiv.org/abs/2603.17973) *TDAD: Test-Driven Agentic Development — Reducing Code Regressions in AI Coding Agents via Graph-Based Impact Analysis*
- [[58]](https://arxiv.org/abs/2602.07900) *Rethinking the Value of Agent-Generated Tests for LLM-Based Software Engineering Agents*
- [[59]](https://arxiv.org/abs/2606.18168) *All Smoke, No Alarm: Oracle Signals in Agent-Authored Test Code*
- [[60]](https://danluu.com/agentic-testing/) Luu, *How well do agents use test/verification techniques?*
- [[61]](https://stack72.dev/your-agent-written-tests-arent-real-tests/) Stack, *Your agent-written tests aren't real tests*
- [[62]](https://www.codecentric.de/en/knowledge-hub/blog/exact-coding-with-ai) *EXACT Coding: AI-powered development with a focus on quality*
