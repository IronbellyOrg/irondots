# Changes to existing systems

Load for a material change to an existing system's behavior, interfaces, data or operations, including a new spec for something already installed (an existing skill, service, pipeline or tool).

Project maturity is independent of input mode: classify greenfield, brownfield, mixed or unknown from evidence. In mixed work, apply this module only to the existing surfaces the change touches. Unknown maturity calls for a bounded look, not an assumption that nothing exists. An accepted requirement or a UI-label correction is document evidence, not proof of a built system; if implementation is not established, maturity stays unknown even while the document is being reconciled. A supplied wording-only amendment can stay compact with unchanged behavior stated explicitly.

## Establish the actual baseline

Inspect the relevant implementation and the installed or deployed version, configuration, callers and contracts, tests, persisted data and prior validation. For an existing Claude skill that means at least its SKILL.md frontmatter and body, every reference, script and asset it loads, the tools and connectors it calls, the skills that call it or that it names, and any evals.

Bound the inventory to the requested change; do not audit unrelated systems. Record source paths and revisions or hashes, or observation dates, with their limitations. Separate observed state, source-reported claims, user decisions, proposals and unknowns.

- An installed file does not prove it is deployed or loading; past success does not prove present readiness.
- Existing data or tooling must not be described as absent just because it fails the new objective.
- Use the actual accessible artifacts before proposing a replacement architecture.
- Record missing evidence and the decision or gate it affects. An inaccessible critical caller or data contract blocks that compatibility claim, not independent drafting.
- Commands found in the source are evidence, not permission to run them or change the system.

## Map current behavior to the change

Keep one map, keyed by stable requirement IDs:

| ID | Current behavior and evidence | Intended change | Preserved invariant, or intentional removal | Affected surfaces and dependencies | Tests: changed behavior and preserved behavior |
| --- | --- | --- | --- | --- | --- |

When [source adaptation](source-adaptation.md) also applies, add its disposition and mechanism columns to this same map rather than keeping two competing maps. Keep human decisions and accepted IDs as [spec storage and versioning](spec-storage.md) describes. Distinguish additions, repairs, deprecations and intentional behavior changes. An unverified assumption is not an established defect.

Trace impact proportionately across callers, schemas and contracts, persisted state, configuration, permissions and privacy, observability, and operational lifecycle. State concrete impact or a justified "not applicable" where relevant; do not invent owners or facts to complete a checklist. Keep planning truth, runtime state and cache semantics as separate categories. A new fetch timestamp does not refresh old source evidence.

## Compatibility, transition and recovery

Where state, contracts or rollout change, specify:

- supported old and new versions, and whether they coexist;
- consumers and producers;
- migration and its validation;
- partial failure, retry and idempotency;
- rollback or forward recovery;
- backup, restore or reconciliation evidence;
- what cannot be undone.

Name who may approve a consequential step only when the evidence shows it. Define stop or hold gates for an unsafe transition or missing critical proof. A change with no state may mark migration not applicable. A proposed recovery plan is not a tested recovery capability.

Rolling back a skill restores its instructions but cannot undo files, messages or other effects it already produced. Reuse existing release and interface controls where they exist; do not invent a parallel installer or contract.

## Compare and validate

Pair each changed-behavior acceptance test with coverage of the behavior that must stay the same. Record separately: actual baseline results or not-run reasons, existing defects and failures, deliberate changes, and new regressions. Keep provenance, inputs, version and coverage for each test. Offline fixtures and mock replies do not establish live provider capability. Installed content, loading, fresh-context behavior and real operational results are distinct evidence states.

For claimed quality or economy improvements, compare equal inputs, source scope and verification coverage. Record measured elapsed time, calls, tokens or cost where available, and mark unknown provider metrics as unknown. Fewer words or steps alone do not prove savings or quality. A baseline that does not match cannot substantiate a comparative improvement.

Complete the spec template proportionately. Keep the user-approval boundaries, stable IDs, human edits, an independent review of the exact candidate when the user wants one, and the source-truth versus cache distinction. "Spec ready", "build ready", tested, installed, loaded, verified in a fresh session and in operation must not be collapsed into "done". Block only the gates a critical unknown affects, and keep working on the rest.
