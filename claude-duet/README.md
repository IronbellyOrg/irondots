# Claude Duet skill ports

This folder holds versions of Iron Dots skills adapted to run as Claude skills in Claude Duet (the Agent Skills format: a `SKILL.md` with `name` and `description` frontmatter, plus optional `references/`, `scripts/` and `assets/`). Updates to the Claude Duet versions go here; the original dot packages under `packages/` are unchanged.

| Skill | Ported from | What changed |
| --- | --- | --- |
| [create-level-design](create-level-design/SKILL.md) | `packages/create-level-design` | Template, research basis, comparison rubric and validator kept. ClickUp reporting, `output/` checkpoints and the adaptive-research dependency removed; saves to a Claude Doc by default. |
| [adversarial-debate](adversarial-debate/SKILL.md) | `packages/adversarial-debate`, merged with an existing Claude "adversarial" review skill | Review mode (stress-test one artifact) and debate mode (compare options). Quick depth is the default and uses no subagents. ClickUp reporting and the three scripts removed; the JSON record and verdict lock are an optional audit mode. Upstream MIT notice kept in `NOTICE`. |
| [spec-generator](spec-generator/SKILL.md) | `packages/dot-spec-generator` | Renamed. ClickUp Brain adapter, mandatory dot reporting and IronFlow/CEO destinations removed; adds a section for specifying new Claude skills. |

## Status

- Ported on 2026-12-10 from main at a269cf5. Each skill passed a static Claude Duet compatibility scan with no blockers.
- Not loaded or evaluated in Claude Duet yet, and not listed in `registry.json`; the registry validator and release workflow cover `packages/` only.
- `create-level-design/scripts/validate_ldd.py` and its test are copied unchanged from the source package.
- No new license is granted. `adversarial-debate` carries the upstream MIT notice; the other two follow the source packages' provenance notes.

## Using a skill

Each subfolder is one skill. Install it in Claude by uploading the folder (or a zip of it) as a skill, or ask Claude Duet to save it. The folder name must match the `name` in `SKILL.md`.
