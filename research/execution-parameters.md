# Execution parameters proposal

This documentation proposal was checked on 13 November 2026 and awaits an adoption
decision. It proposes a split between portable engineering principles and locally
calibrated execution settings. Operating-instruction adoption, numerical defaults,
scheduling, implementation and model experiments require separate authority.

## Empirical evidence and limits

*Towards a Science of Scaling Agent Systems*, arXiv 2512.08296v3, compares
coordination architectures across task domains and model families. The authors
report matching maximum total iterations and total reasoning tokens, using
identical tool APIs and observation structures. These controls do not establish
equal API expenditure or elapsed time. Benefits vary with task and model capability. The inspected
introduction, experimental setup, robustness analysis and limitations bound that
finding. Coding and terminal evaluations use small subsets, several dataset-level
effects weaken under cluster-robust inference, and absolute cross-domain prediction
is limited. These findings motivate local calibration. [[37]](https://arxiv.org/html/2512.08296v3)

*Effective Strategies for Asynchronous Software Engineering Agents*, arXiv
2603.21489v2, reports nonmonotonic team-size outcomes on Commit0-Lite and limited
additional gains on PaperBench as teams grow. Its workflow combines dependency-aware
delegation, isolated workspaces, integration and verification. It reports higher
aggregate API expenditure. In Table 2, CAID takes longer than the corresponding
single-agent baseline in every displayed model/benchmark comparison; these main
results demonstrate no end-to-end speedup.
Targeted workflow, parallelism and limitation passages support conditional
interpretation, with attribution to worker count or asynchrony alone unresolved.
[[38]](https://arxiv.org/html/2603.21489v2)

Taken within those scopes, the evidence leaves universal worker counts, heartbeat
and update intervals unestablished. Increasing agent count can reduce performance
in evaluated settings. The appropriate setting depends on task, model, coordination
and budget. Transfer to this framework's current agent remains unknown.
[[37]](https://arxiv.org/html/2512.08296v3) [[38]](https://arxiv.org/html/2603.21489v2)

A third candidate study's primary PDF was inaccessible in the bounded advisory.
Its performance claims remain unverified and supply no factual support here.
This review's coverage is limited to the two inspected versions.

## Proposed portable principles

The following are engineering constraints and framework choices informed by the
evidence. Experimental validation of the complete policy remains open.

- Each assignment would identify authorised scope, permissions, dependencies,
  writable resources, acceptance criteria, evidence and the named result consumer.
  That consumer would assess and integrate the deliverable against its requirements.
- Ready independent work could proceed concurrently within existing delegation
  authority and capacity. Prerequisite ordering and independent acceptance gates
  would remain explicit.
- One writer per resource is our proposed conflict-control choice. Contributions
  would have an integration owner and evidence for the integrated result. Universal
  performance superiority over shared writing remains unestablished.
- Completion would trigger result consumption and reassessment of ready work.
  Continuation would require existing authority and satisfied prerequisites.
  Active work would proceed without waiting for a recovery interval.
- A blocker would identify the affected criterion or operation, evidence, impact
  and decision owner. The blocked branch would pause while genuinely independent,
  authorised work continued. Access denials would remain binding on the affected
  operation.
- Handback would distinguish supported, failed and unproven claims and identify
  the exact candidate and environment for acceptance by the named consumer.

These proposed principles connect to the existing [stack roles](../STACK.md) and
[adoption evidence chain](../ADOPT.md). Runtime adoption remains a separate decision.

## Model selection and handoff advice

This framework gives platform-neutral advice, not a routing implementation or a
router-software recommendation. Where the development platform already provides
model selection, escalation or fallbacks, use those capabilities rather than add
a second control layer. These are proposed engineering principles, not a claim
that one routing policy is experimentally optimal.

- Start with a capable generalist and explicit effort and spending limits. Prefer
  the least costly option that satisfies the task's acceptance and privacy needs,
  rather than the lowest token price or highest advertised capability alone.
- Escalate when a concrete failure, unresolved uncertainty or required capability
  justifies it. Use inexpensive applicable project checks before paying for more
  reasoning; a model change does not replace behavioral acceptance.
- Before a handoff, preserve the relevant requirements, repository state, evidence,
  tool interface and result consumer. If the platform cannot carry the necessary
  context or tool protocol, do not assume the handoff is safe or useful.
- Keep permissions, approved providers and data-handling boundaries unchanged
  unless the owner separately authorises a change. Model selection is not an
  authority-escalation mechanism.
- Bound retries and fallbacks. Include repeated context, reasoning, failed attempts
  and integration rework when judging total cost per accepted outcome.
- Keep the owner's selection override and applicable uncertainty visible without
  requiring extra telemetry, retaining sensitive prompts or introducing a new
  service. Do not prescribe a vendor, router package or universal numeric cutoff.

## Proposed project calibration

A project owner would record worker/resource budgets, whether the coordinator
counts, active versus allocated workers, task granularity, time/token/cost ceilings,
integration frequency and reporting/recovery triggers. Tool-enforced capacity and
chosen limits would be identified separately. Values would carry an owner,
rationale, measurement scope and revision condition. Appropriate numerical values
for this framework remain unknown.

A small, separately authorised calibration could compare a single worker and two
feasible concurrency settings on a fixed small set of synthetic independent and
dependency-bottleneck tasks. It would pin model, tools and environment, preserve
the same acceptance criteria, predeclare budgets and stopping conditions, hold
reporting policy fixed, and counterbalance repeated runs.

Correctness would be assessed first, followed by elapsed time, aggregate cost
including coordination, contention/rework and human interruption burden. Equal-budget
comparisons and additional-spend comparisons would be reported separately.
Reporting/recovery triggers could then be varied in a separate bounded comparison.
Selection would remain conditional on the owner's quality and service constraints,
with uncertainty retained. This is a proposed design awaiting experiment authority.
