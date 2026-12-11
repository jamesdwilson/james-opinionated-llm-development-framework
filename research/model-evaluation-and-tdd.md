# Evaluating coding models, test oracles, and agent-loop TDD

This bounded synthesis was checked on 11 December 2026. Empirical findings,
benchmark definitions, practitioner reports and James's operational choices are
kept separate. The question: when a benchmark or workflow relies on tests or
test-driven development (TDD), how much confidence should we place in the
resulting rank or green check?

In short:

- **Do not let the agent grade its own homework.** A test the agent wrote to
  match its own code can be green and still miss the point. Put the final judge
  outside the edit loop: protected suites, external contracts, reviewed examples
  and a real journey through the production build.
- **"Write more tests" is not a fix on its own.** More tests without independent
  expectations mostly add cost and noise. What matters is whether a check
  genuinely fails when the behaviour is wrong.
- **Context beats ceremony.** Telling an agent to follow TDD step by step often
  makes it stop early or break unrelated tests. Giving it the small design, the
  expected result and the few tests that actually cover the change works better.
- **Green unit tests are not a working app.** Even thousands of passing tests
  can miss broken navigation, storage or wiring that show up the moment you use
  the real production build.

## What the agent-testing evidence has in common

Across controlled benchmarks, repository studies and practitioner reports, the
deciding variable is not whether the process is labelled TDD. It is **who owns
the expected result, whether the check can actually fail, and whether the agent
gets targeted context or empty ceremony**.

```mermaid
flowchart LR
    subgraph INSIDE["inside the agent loop"]
        A["code + agent-written tests"] --> F["fail-before / wrong-expectation<br/>check on each new test"]
        F --> G["affected checks +<br/>test-to-code map"]
    end
    subgraph OUTSIDE["outside the agent loop"]
        H["human or reviewed tests"] --- I["protected suites + contracts"]
        I --- J["production-build journey"]
    end
    G --> OUTSIDE --> K["acceptance decision"]
```

- **Test authorship matters less than reproduction validity — until the agent
  grades its own misunderstanding.** TDFlow on SWE-bench Verified resolved
  94.3% of issues with human-written tests at $1.01 per issue, versus 68.0% when
  generating its own tests with Claude 4 Sonnet at $4.12 per issue. When its
  generated tests were valid reproductions (fail before the reference fix, pass
  after; bad-test rate 0), solve rate reached 93.3%, and test hacking was
  counted as failure. [[56]](https://arxiv.org/abs/2510.23761)

- **Asking an agent to write more tests, without independent expectations,
  adds cost without reliable resolution gains.** Chen et al. (v3) analysed
  5,000 recorded mini-SWE-agent runs across six models on SWE-bench Verified.
  Prompting four models to encourage or discourage new test files changed
  resolved totals by 0–13 tasks out of 500 per model with no statistically
  significant difference, while API calls or token use changed substantially for
  three models; test files often contained more print statements than
  assertions. [[58]](https://arxiv.org/abs/2602.07900) In the wild, Banik,
  Chowdhury and Shamim found 80.2% of 86,156 agent-authored test-file patches
  across 33,596 pull requests had weak or no explicit oracle signals; adjusting
  for agent, size and task mix, strong oracles were associated with higher merge
  likelihood (OR 1.28, p < 0.001), an observational association rather than
  proof of defect detection. [[59]](https://arxiv.org/abs/2606.18168)

- **Procedural TDD instructions without test localisation make regressions
  worse; lightweight context makes them better.** In TDAD Phase 1 (Qwen3-Coder
  30B, 100 SWE-bench Verified instances), procedural TDD prompting raised
  test-level pass-to-pass regressions from 6.08% to 9.94%, while supplying a
  source-to-test dependency map (`test_map.txt`, built with grep and pytest) cut
  them to 1.82%. Keep the denominators honest: instance-level regressions were
  30.2% (26/86) for vanilla and 33.3% (25/74) for TDAD, a rate shift the authors
  attribute to generating fewer patches, and resolution moved from 31% to 29%.
  [[57]](https://arxiv.org/abs/2603.17973)

- **Green agent unit tests do not substitute for the real boundary.**
  Practitioner reports point the same way. Dan Luu found TDD prompting
  underperformed default prompting on code and IMAP RFC evaluations: agents
  wrote roughly twice as many tests and worked more iteratively, yet still
  missed hard edge cases. [[60]](https://danluu.com/agentic-testing/) Paul Stack
  reports a UAT suite catching 80 real defects that had passed more than 12,000
  green agent-written unit tests, and cites SWE-Gate's finding that 34% of
  patches passing functional tests still failed full requirements from real PR
  reviews. His boundary rule is precise: property, contract and fitness tests
  only add independent verification when their constraints live outside the
  implementation loop — a protected suite, an external contract, or a
  human-approved specification. [[61]](https://stack72.dev/your-agent-written-tests-arent-real-tests/)

- **Predict before checking is the cheap discipline worth keeping.** EXACT
  Coding (Example Mapping, a human-verified test list, then RED/GREEN/REFACTOR
  with human checkpoints) is a practitioner workflow report, not an independent
  empirical comparison. Its portable kernel needs no new tool: derive concrete
  examples and an expected observable result first, verified by a human or an
  independent reviewer, and compare actual output against that prediction rather
  than accepting whatever the implementation prints.
  [[62]](https://www.codecentric.de/en/knowledge-hub/blog/exact-coding-with-ai)

- **Shared benchmark caveat.** TDFlow, TDAD and Chen et al. all evaluated on
  SWE-bench Verified. OpenAI retired that benchmark in February 2026 after
  finding material test/specification issues and training contamination
  [[53]](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified).
  Read these results as directional evidence about workflow mechanisms, not as
  current leaderboard standings.

## Empirical findings on TDD inside the agent loop

- **Mandated test-first can reduce quality and raise cost.** ProgramBench ran
  one model (gpt-5.5) on 192 black-box CLI reverse-engineering tasks against a
  hidden test suite. Mandating a test-first skill reduced mean test pass rate
  from 52.4% to 48.8% (paired Wilcoxon p < 0.0001; 136 tasks lost vs 53 won),
  raised cost from $1.12 to $1.73 per task (+55%) and turns from 40 to 67
  (+69%). The reported mechanism is premature stopping: insufficient self-written
  tests turn green, "minimum code to pass" suppresses un-tested behaviour, and
  micro-cycles re-bill context (input tokens +112%, reasoning turns +248%).
  [[48]](https://github.com/kunchenguid/programbench-bench/blob/main/blog/does-tdd-help-coding-agents/index.md)

- **Independent small-sample replication found no TDD advantage.** Birgitta
  Böckeler's exploratory comparison (Sonnet 4.6 generating, blinded Opus 4.8
  judging, three greenfield business-logic tasks) found non-TDD solutions ranked
  slightly higher on design and test quality, with no meaningful difference in
  mutation scores. Non-TDD and test-first (without incremental red/green) runs
  planned the full design up front; incremental TDD locked design into the first
  minimal test. Caveats: very small sample, LLM-as-judge, greenfield tasks.
  [[49]](https://martinfowler.com/articles/exploring-gen-ai/tdd-in-the-agent-loop.html)

- **Why red-green alone is weak evidence for agents.** Watching a test fail
  proves regression sensitivity only if someone checks *why* it failed. When the
  same agent writes the test and observes the failure, agents still write
  tautological assertions (re-running the implementation to compute "expected")
  or skip/fake the red step. Up-front design plus external sensors (real suite,
  coverage, mutation testing) addresses the failure mode more directly than
  enforcing step-by-step ceremony. [[49]](https://martinfowler.com/articles/exploring-gen-ai/tdd-in-the-agent-loop.html)

- **Scope limit.** ProgramBench studied one model, one strict TDD skill, and
  one-shot black-box CLI reverse-engineering with a hidden specification. TDD's
  human benefits (shared known spec, long-lived regression safety) are absent in
  that setting. These findings qualify forcing full red-green-refactor *inside*
  an autonomous loop; they do not show that external or human-reviewed tests
  hurt. [[48]](https://github.com/kunchenguid/programbench-bench/blob/main/blog/does-tdd-help-coding-agents/index.md)

## How executable test benchmarks should be read

- **Separate workflow discipline from test-generation capability.** SWT-Bench
  (NeurIPS 2024) asks a model to write a reproducing test for a real GitHub
  issue. Its Well-formedness (`W`) measures applicable patches; Success Rate
  (`S`) requires at least one Fail-to-Pass (`F→P`) test and zero failures on the
  fixed codebase; Change Coverage (`ΔC`) measures line coverage of executable
  lines touched by the reference fix. `S` is directly relevant to TDD's
  reproduction step without requiring the model to follow TDD while coding.
  [[46]](https://arxiv.org/abs/2406.12952)

- **Scaffold dominates single-run scores.** On SWT-Bench Lite unit-test mode,
  Zero-Shot Base GPT-4 + BM25 reports 3.6% `S` / 7.6% `ΔC`, Zero-Shot Plus
  reports 9.4% / 21.5%, and agents with execution feedback reach 28.3% (OpenHands
  + Sonnet 3.5 CI setup) to 47.8% (AEGIS). A zero-shot harness measures prompt
  formatting and zero-shot reproduction, not an agentic ceiling.
  [[47]](https://swtbench.com/)

- **Passing tests and line coverage are gameable.** A survey of 572 code
  benchmarks (How2Bench) reports 84.2% did not consider test coverage and 82.5%
  did not handle data contamination; prompt variation alone can shift code
  results up to 40%, motivating repeated runs. TestGenEval shows why mutation
  score complements coverage: calling every function without meaningful
  assertions can yield high coverage and pass@1, whereas killing injected
  synthetic faults requires real discrimination. Even GPT-4o reached only 35.2%
  mean coverage and 18.8% mutation score on file-level repository suites.
  [[52]](https://arxiv.org/html/2501.10711v4) [[50]](https://arxiv.org/html/2410.00752v2)

- **Fail-before/pass-after is necessary but not sufficient.** TestPrism and
  SWEPatchTest identify two orthogonal defects in single-reference (`F→P` +
  gold-pass) evaluation: *solution bias* (tests enforce implementation details
  and reject valid alternative fixes) and *weak specification* (tests accept
  plausible incorrect patches). Stronger protocols replay generated suites
  unchanged against pools of both correct and incorrect candidate patches, in
  addition to the buggy and reference states.
  [[55]](https://arxiv.org/html/2610.12289) [[51]](https://arxiv.org/html/2605.18004)

- **Public SWE-bench scores increasingly reflect exposure.** OpenAI stopped
  reporting SWE-bench Verified in February 2026: auditing 138 tasks that o3 did
  not consistently solve across 64 runs found 59.4% had material test or
  specification issues (35.5% overly narrow implementation checks, 18.8% overly
  wide unspecified requirements), and frontier models could reproduce gold
  patches or verbatim issue specifics seen in training. Contamination-free
  alternatives include post-cutoff contest problems (LiveCodeBench) or privately
  authored tasks from the target codebase. [[53]](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified) [[54]](https://livecodebench.github.io/)

## Our operational choice: the simplest loop that holds up

One loop covers human-paired and autonomous slices without adding tools,
wrappers or ledgers:

1. **Brief and examples.** State the ticket and brief outcomes, concrete normal,
   boundary and failure examples, and the observable expected result for each
   claim before running checks.
2. **Plan the slice and its checks.** Decide the small design up front
   (boundaries, invariants, dependencies). Identify the existing tests and
   journeys that own the affected behaviour, using the native runner's
   related/changed-file selection or a lightweight source-to-test note when the
   suite is large.
3. **Implement and predict.** Build the smallest coherent slice. Before running
   a check, state what should pass and fail.
4. **Prove new checks can fail.** Use RED/GREEN/REFACTOR when a human or
   reviewed specification owns the failing check first. In an autonomous loop,
   demonstrate that each new agent-written check fails on a broken expectation
   or the pre-change behaviour before trusting its green.
5. **Verify outside the implementation loop.** Run the affected native checks,
   then the real production-build journey against expectations the agent cannot
   rewrite to green (protected suites, external contracts, reviewed
   specifications and the production build).
6. **Bind to the exact revision and review once.** Record revision, environment
   and native counts, then hand the ticket, brief and goal to one fresh
   reviewer.

Benchmark and evaluation hygiene stays the same:

- **Report benchmark axes separately.** Never collapse tool-calling, test
  generation (`W`, `S`, `ΔC`), malformed/empty patch rate, latency and tokens/s
  into one blended percentage. Always state harness mode (zero-shot vs agentic),
  sample size and prompt/sampling settings.
- **Audit the oracle before trusting a rank.** On small suites (tens of tasks),
  treat differences within a few tasks as noise. For any test-generation result,
  check empty-patch rate, run at least a lightweight mutation or wrong-patch
  check on passing suites, and pair public benchmarks with a small private set of
  real project bugs to bound training-data contamination.
