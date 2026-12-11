# Invariant and sufficiency probe

Load for normal and deep runs in either mode, and at any depth when someone claims that an approach or fix alone achieves an outcome ("this alone fixes the race", "migrating to X solves the latency problem"). The probe finds what must stay true for the work to succeed, and what could defeat it downstream.

## Who runs it

- **Quick:** the parent, after its own steel-man and before judging. It should still do the raw-source pass first (step 1 below) before looking back at its own arguments.
- **Normal and deep:** an independent reviewer subagent (briefs P1 and P2 in [agent-briefs.md](agent-briefs.md)) that did not generate or argue for anything it reviews.

## Two phases

1. **Raw-source assessment.** From the original material, constraints and options only, with no debate, emerging consensus or earlier findings. Keep this output; it is never replaced.
2. **Challenge** (debate normal and deep). With the current debate disclosed, check which findings were addressed, which remain open, what is new, and which sufficiency or consensus claims the evidence does not support. Record what changed between the phases.

If a required reviewer cannot run, the result is partial. Do not declare a clean pass and do not silently upgrade or downgrade the depth. A quick but consequential decision keeps a narrow probe by the parent, labelled as such.

## Categories

Use domain-appropriate wording; skip what does not apply and say why.

- **State.** What must persist, initialise or stay consistent? (Caches, sessions, migrations, idempotency keys, budget lines in a plan.)
- **Guards.** Which preconditions, boundaries or validation steps protect the result? What happens when one is missing?
- **Counts.** Are quantities, indices, thresholds and inclusive/exclusive boundaries consistent everywhere they appear?
- **Collections.** Empty, single element, maximum size, ordering, uniqueness, duplicates.
- **Interactions.** Do individually sound choices conflict in combination or ordering? (Retry plus non-idempotent write; two policies that each make sense alone.)
- **Sufficiency.** For "this alone achieves X", enumerate the intervening gates between the change and the outcome, and cite the actual source for each. If a relevant code path or branch trace is available, read it and cite the specific branches. Without access to the sources, sufficiency is "unverified", never assumed.

## Recording

One row per finding:

`INV-<n> | category | claim or assumption | addressed / unaddressed / unknown | severity high / medium / low | evidence and location | affected requirement or option`

Zero findings must state the coverage checked and the limits; it never implies universal safety.

## Effect on the verdict

- A high-severity, unaddressed or unknown finding on a critical requirement blocks an unconditional recommendation (debate) or forces at least PASS WITH CONDITIONS, or FAIL if no mitigation exists (review), regardless of how much the advocates agree.
- Medium and low findings stay visible, in proportion.
- After a deep final round, recheck only the claims that changed; a localised correction does not need a whole fresh attack. Keep old IDs and mark each finding resolved, open or regressed.
