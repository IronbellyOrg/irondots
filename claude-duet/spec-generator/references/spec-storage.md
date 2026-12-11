# Spec storage and versioning

Load when saving, versioning, amending or resuming a spec, when an existing spec was written or edited by people, or when the user asks to share or publish it.

## Where the spec lives

Use the place the user names, or a preference they have stated. Otherwise choose by how the spec will be used, and say which you chose:

- **Claude Doc**, made with the `docs` skill: when the user wants to read it comfortably, share it, or have people comment on it. Exports to Word, PDF, Markdown or Google Docs later if needed.
- **Markdown file** under `/mnt/project-files/specs/<spec-name>/spec.md`: when the spec sits beside code or a skill build, or will feed the `skill-creator` skill. Use a short kebab-case name; for a skill spec, the skill's own name.

Keep one canonical copy. If both exist, say which one is canonical in each copy's header; the other is a derived copy, not a second editable truth.

Making a new Doc or file is fine. Sharing it, commenting, mentioning people, posting it anywhere, sending it, or changing an existing Doc the user did not name needs the user's own words for that step. Before sharing, name what goes to whom; a spec can hold company information that has not been made public.

## Versioning

- **Header:** title, version, status (draft / in review / approved / superseded), date, canonical location.
- **Versions:** `0.x` while drafting; `1.0` when the user approves; a minor bump (`1.1`) for amendments that keep behavior compatible, a major bump (`2.0`) for intentional behavior changes or removals.
- **Change log:** one row per version: version, date, what changed (by requirement or open-item ID), why, and who decided (the user, or "proposal" if not yet decided).
- **Approved snapshots:** for a Markdown spec, when a version is approved, also save a copy as `spec-v<version>.md` beside it so the approved text cannot drift. A Claude Doc keeps its own history; note the approved version in the change log.
- **Stable IDs:** never renumber or reuse requirement and open-item IDs. Retire an ID by marking it removed, with the version and reason.

## Amending an existing spec

For one supplied correction, prefer a compact amendment: the exact changed section or phrase, the replacement or addition, the source or reason, an observable check and any unresolved gate. Reuse existing requirement IDs rather than create a duplicate mini-spec, unless new behavior needs a new requirement. Do not state the same obligation three ways (edit prose, a new table and a risk narrative). Keep every material constraint. Comparing two supplied documents does not by itself call for the full research module.

Before changing a statement, identify whether it governs planning or decision truth, runtime storage, or cache behavior, and leave the unaffected categories alone.

**Human content.** Read existing human edits and comments as evidence. An older comment does not automatically override a later human edit: resolve who decided, when, and with what scope. A material conflict pauses only the affected change; ask the user. Keep stable requirement keys and any work items attached to them. Never delete content just because it looks stale; propose the removal.

**Before overwriting.** Read the current version again right before you save, keep what others added since you last read it, and stop if something relevant changed. Prefer a narrow edit to replacing the whole body. If the only way to save would replace human-edited content wholesale, show the user the proposed diff instead.

## Interrupted or resumed work

For anything longer than one sitting, keep a short checkpoint beside the spec (for example `/mnt/project-files/specs/<spec-name>/checkpoint.md`):

- the user's actual request and their latest corrections;
- source versions read;
- decisions made, and by whom;
- modules selected and skipped;
- the current candidate version, or a diff from the last saved one;
- what was completed, and anything whose outcome is uncertain;
- the exact blocker and the next step.

Cancellation or reduced scope from the user supersedes any older plan or subagent reply. A repeated request does not create a duplicate spec. Delete the checkpoint, or mark it closed, once the spec is approved.

## Saving and verifying are separate

A verified spec whose save failed is still verified, with the save pending: retry only the save. After an uncertain save (a timeout, an error after sending), read back the Doc or file before retrying; a timeout is not proof nothing happened. Readback detects some conflicts; it does not make a save atomic.

If access is refused or a quota is hit, record it as a real dependency, keep doing the independent local work, and recheck access before resuming. Do not work around it with other accounts or routes.

Durable preferences or facts the user wants remembered belong in their memory through the main conversation, not in the spec folder. Raw source dumps and subagent replies do not belong in memory.
