# Research and authoring

Load for material research, comparing sources, or a new multi-part specification.

- **Inputs:** the user's actual outcome, constraints, sources, the selected rigor tier.
- **Output:** an evidence-backed draft plus explicit unresolved items.
- **Effects:** none outside your workspace. Research never widens what the user asked for.

## Research boundary

Keep bounded reconciliation of supplied evidence, and turning evidence into requirements, here. For a missing fact, check official or primary sources first. For material investigation, read [research handoff](research-handoff.md) and hand bounded questions to the `deep-research` skill or to subagents; ask the user before starting deeper research they did not ask for. Do not pretend this module replaces research that could not run: if deep research was needed and unavailable, say so.

Before collecting, state:

- the questions;
- source types to use;
- inclusion and exclusion rules;
- the stopping condition (when you have enough).

Prefer primary artifacts (the code, the actual skill files, the API docs, the contract) to summaries of them. For each source record its identity and version, or the date you fetched it and a hash if you have one, what part you actually read, and any access gaps. Separate what a document claims from what you observed running or reading the real thing. Preserve contrary evidence and who owns each source.

Reuse existing owners and components when they are compatible. Classify each material source element:

| Disposition | Meaning |
| --- | --- |
| retain | keep as is |
| adapt | keep the behavior, change the mechanism |
| replace | the target has a different owner or mechanism for this |
| unsupported | affirmative evidence that the target cannot do it (an unknown is not this) |
| optional design choice | an author's preference, not a requirement |
| unverified | not yet checked |

Distinguish technical dependencies (a tool, an auth method, a lifecycle event) from an author's preferences about activation, hierarchy, fan-out or process ceremony. Nothing becomes a working Claude skill merely by being renamed or placed in a skill folder.

If the user restricts which sources may be used (for example public sources only, or only their own repositories), keep to that boundary. A paid listing or a claimed production-ready catalog is not source inspection or runtime validation. Do not adopt behavior from internals you could not read.

## Turn evidence into a contract

1. Outcome and measurable success; scope and non-goals.
2. Current baseline, existing owners, compatibility and reuse decisions, and alternatives rejected with reasons.
3. Inputs and outputs, the target platform, capabilities, exact effect boundaries (what it may change, send or publish, and on whose approval), and unmet prerequisites.
4. Stable requirements: behavior, source or rationale, priority, dependencies, observable acceptance, failure and recovery.
5. Delivery order with explicit gates. Do not assume deployments, schedules, people or agents that nobody has confirmed.
6. Decisions, assumptions, questions and unexamined gaps, each linked to the requirements it affects and to the evidence that would resolve it. An owner only if known.
7. Evidence and adoption ledger, and the current candidate version.

**Instruction packages (skills).** Distinguish what makes the entry point activate (the description's triggers) from when a helper module is loaded (a stated condition in SKILL.md). Each module should declare its load condition, inputs, output, dependencies and permitted effects. Check for cycles and missing references. A reference file cannot authorize invoking another skill or widen the skill's effects.

**Size.** Tiny work may be one compact brief. Standard work spells out interfaces and reconciliation. High-risk work adds specific threat, failure and approval review. Record which modules you used and the output's actual size if the user is comparing approaches, but length is not a quality score.

## Acceptance before review

- All material constraints are mapped.
- No invented authority, owner or deadline.
- Critical factual claims are supported or explicitly unresolved.
- Every requirement has an observable test.
- Every requested effect is individually verified or unresolved.
- No contradiction is hidden in an average or a summary score.

A candidate may contain blocked sections; it cannot call them implementation-ready.

**Live validation**, when the spec defines it, uses real requests and sources and genuine outputs. Running the content against captured real material is not evidence that an installed skill loads. Unsafe negative branches may get static review and stay unexercised; never create a harmful real failure (a real send, a real delete) to claim coverage. Known defects block the affected use. A release may support only the evidenced subset of behavior, with everything else marked unverified.
