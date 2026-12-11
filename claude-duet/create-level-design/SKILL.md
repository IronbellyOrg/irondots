---
name: create-level-design
description: Create, update or review a level design document (LDD) for a game level from approved mechanics, lore, research and concept art, using a fixed seven-section template with zone graphs, beat and state tables, dependency and test registers, and a structured five-proposal review. Use when the user asks for a level design document, LDD, level brief, level layout write-up, encounter or pacing breakdown, a revision of an existing LDD after a source change, or a fair comparison of two LDD pipelines. Do not use to implement the level in an engine, to invent canon or mechanics, or for general game design documents that are not about one level.
license: No open-source license granted; see PROVENANCE.md.
---

# Create level design

Ported from the Iron Dots `create-level-design` package for Claude Duet. The template, research basis, comparison rubric and validator are unchanged in substance; ClickUp reporting, local checkpoint folders and dot-specific routing were removed.

## 1. Establish authority and inputs

Read the actual approved mechanics, lore and release sources, and the existing level document if there is one. These usually come from the user's message, attached files, Google Drive, Box or a Claude Doc. Record for each source: an ID, where it came from, its version or date, its approval state, and what is missing.

- Keep accepted decisions, historical evidence, hypotheses, trial measurements and unknowns as separate categories.
- A source you did not read is not evidence. Never cite it.
- A conflict between sources pauses the affected section only; keep working on the rest and list the conflict for the owner.
- A newly generated document or an imported wiki does not change the date of the decisions underneath it.

Use the [LDD template](assets/level-design-template.md) and the [research basis](references/research-basis.md). When the user asks for new research, hand bounded questions to the `deep-research` skill (or a subagent with a standalone brief) rather than inventing sources or copying studio templates you cannot see. The template is a professional, adaptable format, not an industry certification.

## 2. Author one coherent design

1. Define the player's experience, objective, choices and observable completion and failure conditions. Bind the release scope and exclusions.
2. Draw a zone graph and an annotated spatial diagram with stable zone and route IDs. Separate exact approved dimensions, proposed trial values and uncalibrated inputs. Match critical and optional paths, commitment boundaries, sightlines and verticality to the beat sheet.
3. Fill the seven template sections in order. Keep engineering, art, design, narrative, QA and production dependencies explicit. Use role owners when the actual people are unknown. Never invent assignments, dates, estimates, engine budgets or sign-offs.
4. Describe state transitions with triggers, preconditions, resulting states and reset or recovery behavior. Test alternative player responses instead of scripting one inevitable sequence.
5. Embed only art the user supplied or permitted. Caption each image with its source, the mechanic it shows, its intended use and its limits. Art is illustrative, not playable geometry, balance proof or canon approval. Missing art stays visibly pending; never insert a fake link or claim an image was embedded.
6. Link consequential lore and design claims to their authority. New fiction is a proposal. Preserve narrative sequencing, and flag routes that could bypass required comprehension.
7. Deliver in the format asked for. Default to a Claude Doc (via the `docs` skill) so the team can edit and comment. Use the `docx`, `pdf` or `pptx` skills only when the user names that format. Keep a Markdown authoring source alongside any rendered format, and inspect the actual render; a successful save does not prove the layout is right.

## 3. Validate and improve

Run the structural validator on the Markdown source:

```
python3 -I scripts/validate_ldd.py path/to/ldd.md
```

It checks only the seven headings, required metadata, lifecycle state evidence and leftover placeholders. It does not judge design quality or playability. Then compare diagrams, prose, tables, links, assets and source constraints yourself, and list missing dependencies and contradictions.

**Full review workflow** (when the user asks for review, or for several documents): give each document one independent reviewer, started with the Agent tool and a standalone brief that includes the document path, the template, the source list and these rules. Each reviewer:

1. Checks template and format consistency.
2. Proposes exactly five improvements.
3. Argues the strongest case for and against each.
4. Refines or rejects each proposal, with a reason.
5. Returns the improved text and the decision record; the parent applies justified changes and re-runs the validator.

Keep both the raw and the improved versions, plus the decision record. An improvement may not silently change approved mechanics, lore, scope or permissions. Rejecting a proposal is a valid outcome; five proposals do not require five edits.

Keep these states separate and claim only what actually happened: authored, static-validated, independently reviewed, human accepted, blockout tested, implementation ready. A document-only run cannot pass blockout or runtime gates. Record build or playtest observations only when the user supplies them.

## 4. Compare two pipelines fairly

For a comparison, freeze the same two briefs, source bundle, research, template and permitted art for both systems, and keep the raw outputs before any revision. Use the [comparison rubric](references/comparison.md), and blind system identity where feasible. Separate first-pass quality from reviewer-assisted quality, and generated claims from observed effects. Unknown cost or time stays unknown. Two examples support a conditional recommendation, not a universal winner.

## 5. Revise, save and hand off

- **Where it lives:** keep the Markdown source and the decision record under `/mnt/project-files/level-design/<level_id>/`, and the team-facing copy as a Claude Doc. Update the same doc on later revisions instead of creating a new one.
- **Source changes:** compare the prior and new source, identify the affected sections, diagrams, state tables, dependencies and tests, keep user edits and stable IDs, record the change in the change log, and re-run the affected checks before calling it a new version. Pause only the conflicting parts.
- **Resuming:** pick up from the saved source and decision record; do not redo finished sections.
- **Sharing and tracking:** this skill authorizes no publishing, sharing, access changes, team messages, task creation or status changes. If the user wants the LDD posted to Slack, shared in Drive, or tracked in ClickUp, do that only on their own request, under the normal rules for sending and sharing.
