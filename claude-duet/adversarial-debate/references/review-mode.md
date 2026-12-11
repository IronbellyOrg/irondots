# Review mode

Stress-test one artifact: code, a diff or PR, an architecture, a plan, or a decision. The goal is to surface hidden flaws, edge cases and blind spots, not to restate what works.

## Contents

1. Phase 1: Steel-man
2. Phase 2: Attack vectors
3. Phase 3: Severity
4. Phase 4: Counter-proposals
5. Verdict thresholds
6. Specialised checklists (code, architecture, PR)
7. Output template
8. Calibration: bad and good examples
9. Depth: who does what

## Phase 1: Steel-man

Before any criticism, write down:

- **Why was this approach chosen?** The best possible justification, not the one that is easiest to knock down.
- **What does it optimise for?** Performance, simplicity, time-to-market, cost, team familiarity.
- **Under what conditions is it the right choice?**
- **What context was available at decision time?** The information in the conversation, codebase or environment that the work should have engaged with. Flag any deviation from conventions visible in that context; a deviation needs a technical reason, not an aesthetic one.

## Phase 2: Attack vectors

Apply four vectors. Keep them separate so findings do not double-count.

### Vector A: Logical soundness. Does the reasoning hold?

- Contradictions or circular reasoning?
- Are conclusions supported by the stated premises?
- Which unstated assumptions does the reasoning depend on?
- Is the evidence cherry-picked (confirmation bias)?

Do not examine implementation structure here; that is Vector C.

### Vector B: Edge cases. Does it survive reality?

- Boundaries: empty input, maximum load, concurrent access, zero state, clock and time zone edges.
- Failure mode: graceful degradation or catastrophic failure? What is the blast radius?
- Six months on: scaling, maintenance burden, team changes.
- What would a malicious actor exploit?

Test behaviour and outcomes, not internal structure.

### Vector C: Structural integrity. Is the structure sound?

- Does each component have one clear responsibility?
- Where are the coupling points and dependency chains?
- What is the weakest structural link?
- Which component, if changed, would cause the most cascading failures?

### Vector D: Contextual fit. Does it match the system it lives in?

- Does it follow the naming, path and structural conventions observable in the surrounding code or infrastructure?
- If it deviates, is the deviation load-bearing (solves a concrete technical problem) or aesthetic (reasoning built to justify a preference)?
- Apply the reversal test to every justification: could the opposite choice be defended with equal strength? If yes, the justification is not real.
- Would a new operator, shown only the existing system, predict where this thing lives and how it behaves? If not, is that a problem?

Also run the invariant and sufficiency probe ([invariant-probe.md](invariant-probe.md)) whenever the work claims that a change alone achieves an outcome ("this fixes the race", "this migration is safe").

## Phase 3: Severity

| Severity | Meaning | Action |
|---|---|---|
| **Critical** | Will cause production incidents, security vulnerabilities or data loss | Must fix before merge or deploy |
| **Major** | Significant risk, performance or maintainability problem | Should fix; blocks merge |
| **Minor** | Smell, small inefficiency, local clarity issue | Consider fixing; non-blocking |
| **Note** | Observation, alternative, future consideration | Informational |

Severity reflects consequence and likelihood in this system, not how interesting the finding is. Style preferences are not findings.

## Phase 4: Counter-proposals

For every Critical and Major finding:

1. **What is wrong** (one or two sentences, with file and line or section).
2. **Why it matters** (concrete impact, not "readability").
3. **Fix** (code snippet or specific approach).
4. **Trade-off** (what the fix costs: latency, complexity, a new dependency, migration effort).

For Minor findings and Notes, one line with the alternative is enough.

## Verdict thresholds

Apply these mechanically so verdicts stay consistent across runs:

- **FAIL**: any Critical finding with no viable short-term mitigation, or three or more Major findings.
- **PASS WITH CONDITIONS**: any Critical finding with a viable mitigation, or one or two Major findings. List the required changes.
- **PASS**: no Critical and no Major findings. Minor and Notes only.

If a material part of the artifact could not be read, or a required check was not performed, say "verdict limited to what was reviewed" and name the gap.

## Specialised checklists

**Code (files, diffs).** Read every changed file in full. Check OWASP Top 10 classes where relevant (injection, broken auth, access control, SSRF, deserialisation, secrets). Check error handling completeness and resource cleanup. Check that tests cover the edge cases found under Vector B. Check naming and abstraction level only when they cause a real defect or misunderstanding.

**Architecture and design decisions.** Test the scalability assumptions mentally at 10x and 100x current load. Find single points of failure. Assess vendor lock-in and exit cost. Check fit with the team's actual capability and operating capacity.

**Pull requests.** Focus on behavioural change, not style. Check for breaking changes to public APIs, backward compatibility, rollback strategy, and migration paths for data changes. Ask what happens if this is deployed halfway (mixed versions).

## Output template

```markdown
## Adversarial review: [subject]

**Verdict: [PASS / PASS WITH CONDITIONS / FAIL]**: [one sentence on what carries it]

### Steel-man
[Strongest justification: why chosen, what it optimises for, when it is right]

### Findings

#### [Critical] [title]
**Vector:** [A Logical / B Edge case / C Structural / D Contextual fit / Invariant]
**Where:** [file:line or section]
**What:** ...
**Impact:** ...
**Fix:** ...
**Trade-off:** ...

#### [Major] [title]
...

#### [Minor] [title]: [one line plus alternative]
#### [Note] [title]: [one line]

### Summary
| Severity | Count |
|---|---|
| Critical | N |
| Major | N |
| Minor | N |
| Note | N |

### Required changes (if PASS WITH CONDITIONS) / Blocking issues (if FAIL)
- ...

### Hidden assumptions exposed
- [Assumption the approach relies on, and what breaks if it is wrong]

### Limits of this review
- [What was not read or not checked; depth used; single-agent or with subagents]
```

## Calibration

### Bad review (do not do this)

Steel-man: "It works." Findings: three Minor items ("variables could be named better", "add more comments", "consider TypeScript"). Verdict: PASS.

Why it fails: the steel-man does not engage with design intent; every finding is a nitpick or a preference; no Critical or Major issue was even considered, so no stress test happened; vectors are misapplied (naming is not structural integrity); fixes are vague ("rename them"); "consider TypeScript" is a preference, not a flaw.

### Good review (do this)

Subject: a user authentication module.

Steel-man: stateless JWT auth avoids session storage and allows horizontal scaling; a 15-minute access token with a 7-day refresh token balances security against friction; bcrypt at cost 12 is well established. It optimises for scalability and simplicity across services.

- **[Critical] No refresh-token rotation allows silent session hijacking.** Vector B. Refresh tokens live 7 days and are not rotated, so one stolen token gives persistent access, even after a password change, because revocation is not implemented. Fix: rotate on every refresh, invalidate the previous token, and keep a token-family chain so reuse (a theft signal) revokes the family. Trade-off: needs server-side state for the family chain, partly giving up "stateless", and adds a lookup per refresh.
- **[Major] Rate limiting uses an in-process Map, lost on restart.** Vector C. Restarts reset counters, and each instance counts separately, multiplying allowed attempts by instance count. Fix: move counters to a shared store with TTL expiry. Trade-off: a new infrastructure dependency for auth and a small per-check latency.

Verdict: PASS WITH CONDITIONS. Rotation before production; shared rate-limit store before running more than one instance.

Why it works: the steel-man engages the real rationale; findings target real risk with concrete impact; fixes are specific and their costs stated; vectors do not overlap; the verdict follows from the thresholds.

## Depth: who does what

- **Quick (0 Agent calls).** The parent does every phase.
- **Normal (2 Agent calls, parallel).** An independent attacker (brief R1 in [agent-briefs.md](agent-briefs.md)) gets the raw artifact and context only, never the parent's steel-man or opinion. An invariant prober (brief P1) gets the same. The parent writes its own steel-man meanwhile, then verifies every returned finding against the source (drop anything it cannot reproduce, and say so), merges duplicates, assigns severity and applies the thresholds.
- **Deep (3 Agent calls).** Normal, then a defender (brief R2) receives the artifact and the merged findings and argues against each one: wrong, overstated, already mitigated, or real. The parent rules on each contested finding on the evidence, keeping a short note where the defender changed a severity.
