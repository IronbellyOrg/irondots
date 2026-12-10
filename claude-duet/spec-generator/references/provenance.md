# Provenance

Not needed at runtime.

Ported on 2026-12-10 from the `dot-spec-generator` package in the IronbellyOrg irondots repository (an agent skill for an OpenAI-based runtime), using its SKILL.md, assets/specification.md and the six reference files. The source's own provenance note records a user-approved export of 2026-11-02, states that no open-source license grant is asserted, and asks that source attribution be kept and that distribution or license terms be reviewed by the maintainer before release or redistribution. That still applies to this port.

What changed in the port:

- Renamed to `spec-generator`; frontmatter rewritten for Claude Agent Skills; the platform manifest and icon were not carried over.
- The optional ClickUp delegation adapter was removed; native drafting is the only path. The parts of the shared delegation interface about read-and-propose delegation became references/subagent-drafting.md, rewritten for the Agent tool. Its tracker-specific fields (send budgets, provider receipts, single-writer pilot) were dropped.
- The mandatory ClickUp reporting protocol, and the rule that every new skill spec must adopt it, were removed. A skill spec now states how results reach the user.
- Fixed account-specific destinations were removed. Continuity and publication guidance became references/spec-storage.md (Claude Doc or a file under /mnt/project-files, with versioning).
- The sibling research-skill contract became references/research-handoff.md, pointing at the deep-research skill or subagents.
- Pre-authorization and receipt-based authority language was removed; only the user's own words approve effects.
- The template gained a Claude skill design section (name, description and triggers, layout, tools and connectors, approvals, skill-creator evals) and a change log.

Not verified: that this port loads, triggers as intended, or behaves equivalently in a fresh session. No evals have been run.
