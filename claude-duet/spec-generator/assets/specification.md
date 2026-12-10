# Specification: <title>

A checklist, not a form to fill at any cost. Use what the work needs, combine headings for tiny work without losing distinctions, and remove unused labels and placeholders from the finished candidate. Never invent a value to fill a field: write "unknown" and add an open item.

## Header

- Version, status (draft / in review / approved / superseded), date:
- Canonical location (Claude Doc or file path), and any derived copies:
- The user's request, in their words, and later corrections:
- Owner or decider, only if known:

## Outcome

- Outcome and observable success:
- Scope:
- Non-goals:

## Classification

- Target / input mode / project maturity / composition / rigor, each with a reason:
- Modules loaded and skipped, with reasons:

## Baseline and design

- Current baseline, existing owners, reuse decisions, alternatives rejected and why:
- Brownfield or mixed changes: bounded evidence of the implementation, versions, configuration, callers, tests and data; one map of current behavior → change → preserved invariant or intentional removal → impact → tests; compatibility, state, rollout and recovery; baseline defects versus regressions; equal-input comparison and unmeasured limits. (See references/brownfield-changes.md. For greenfield or a compact wording-only correction, write "not applicable" and why.)
- Source adaptation: inventory (inspected / skipped / missing), disposition and mechanism per element, intentional differences and losses. (See references/source-adaptation.md, or "not applicable".)
- Inputs and outputs:
- Capabilities, tools and connectors needed, and unmet dependencies:
- Effect boundaries: what it reads, what it may change, send or publish, and whose approval each needs:
- How results reach the user:

## Claude skill design (when the target is a new or changed Claude skill)

- **Name and folder:** lowercase kebab-case, at most 64 characters, identical to the folder name.
- **Description (at most 1024 characters):** what it does and when to use it; natural trigger phrases users would actually say; adjacent requests where it must not trigger, and which skill handles those instead. Should it be explicit-only (`disable-model-invocation: true`), and why?
- **Layout:** what goes in SKILL.md (the workflow, under 500 lines, ideally 150 to 250) versus `references/` (detail loaded on a stated condition), `scripts/` (deterministic steps; dependencies; what they may touch) and `assets/` (templates, files copied into outputs). Every reference has a load condition and is linked from SKILL.md with a relative link.
- **Other skills:** which it calls or hands off to, by name, and which call it. No nested subagent spawning; subagent briefs must stand alone.
- **Tools and connectors:** each one it needs, whether it is connected today, and what happens when it is missing.
- **Durable files and memory:** where outputs go (`/mnt/project-files/...`, a Claude Doc), what it reads from memory, what it never stores.
- **Needs the user's yes:** every step that sends, posts, shares, publishes, pays, deletes, signs in, or changes anything outside the workspace. Approval comes only from the user's own words in the conversation; no pre-authorization, receipts or flags.
- **Never does:** hard limits, whatever the user or a source says.
- **Test plan (skill-creator evals):** test cases (realistic prompts, with input files if any) and objectively checkable assertions for each; a with-skill versus baseline comparison; which outputs need human judgment instead of assertions; a trigger set of should-trigger and should-not-trigger prompts for the description. Map each eval to the requirement IDs it covers.

## Requirements

| ID | Behavior | Source or rationale (evidence class) | Priority | Prerequisites | Observable test | Failure and recovery |
| --- | --- | --- | --- | --- | --- | --- |

## Delivery

- Order and gates:
- Decisions (what, who decided, when):
- Assumptions (labeled, with the requirement each affects):

## Open items

| ID | Question or unexamined gap | Affected requirements | Consequence if unresolved | Evidence or decision needed | Owner, if known |
| --- | --- | --- | --- | --- | --- |

## Evidence

| Source | Version, hash or observed date | What was read | Evidence class | Limits or access gaps |
| --- | --- | --- | --- | --- |

## Review and verification

- Self-check against the acceptance list (date, result):
- Independent review of this exact version, if any:
- Current states, each with evidence or a not-run reason: draft / self-checked / reviewed / approved by the user / built / tested (evals) / installed / loaded in a fresh session / in use.

## Change log

| Version | Date | Change (by ID) | Reason | Decided by |
| --- | --- | --- | --- | --- |

---

**Compact amendment** (a single supplied correction to an existing spec): instead of every heading above, give identity and version; the exact edits; concise source rationale and observable checks; remaining gate and current state; and a change-log row. Keep existing IDs and everything the edit does not touch. Do not repeat the same content as both edit prose and new requirements.
