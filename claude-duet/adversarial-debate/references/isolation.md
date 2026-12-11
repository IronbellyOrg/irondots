# Isolation: who sees what

Load before a normal or deep debate. The aim is that each judgment is formed from the evidence, not from what someone else already concluded. This is a working discipline, not a sandbox: subagents may still have access to files, memory or tools, and a clean brief does not remove that access. Never claim stronger isolation than you actually had.

## Roles and what each sees

- **Parent (custodian).** Knows the conversation, including any preference the user or the parent has already voiced, and any earlier result. So in normal and deep debate it does not judge: it packages the sources neutrally, dispatches roles, holds outputs at the barriers, and presents the coordinator's verdict. It does not add its own evaluative summaries to any brief.
- **Advocates.** In round 1, each sees the same original material (all options, constraints, criteria) plus its own assignment, and nothing from siblings. From the rebuttal round on, all of them see the same completed outputs of the previous round. A fast advocate's output waits until every sibling has finished.
- **Reviewer.** Forms its raw-source assessment from the original material only, before seeing any argument or consensus. Only after that assessment is kept does it see the debate. It never reviews an option it generated or argued for.
- **Coordinator.** A fresh subagent that argued for nothing. It sees the original material and the whole current debate, and rules once.
- **Order-check judge (deep).** Sees the same as the coordinator, in reverse order, without the coordinator's ruling.

Where feasible, the judge should not know who (which person, team or model) wrote each option: use neutral IDs and leave authorship out unless it is substantively relevant.

## What never goes into a brief

Earlier verdicts, scores, rankings, debate transcripts, critiques or summaries; the parent's opinion; which option the user seems to favour; file paths or names that reveal an earlier outcome; a pre-written evaluative ledger or desired answer. Do not merely hide labels around earlier analysis; leave the analysis out. If an option is itself derived from an earlier debate, label its lineage rather than presenting it as independent.

A user criterion that refers to an earlier outcome is kept faithfully. Never strip a binding constraint to make the comparison look blinder.

## Reruns and earlier results

When the user asks to revisit an earlier decision, keep the earlier result out of every role until the new verdict exists. Record the new verdict first (in the reply, or as a saved file in audit mode), then compare with the earlier one in a separate, labelled section. Never rewrite the new verdict after seeing the old one; a later factual correction is a labelled addendum that keeps both versions.

If an earlier result reached a judging role before its verdict (pasted into a brief, read from a file), say so plainly, mark the run as contaminated, and return the useful work as partial. Telling the same agent to "ignore it" does not undo it; a clean rerun needs fresh roles and fresh briefs.

## Honest labels

- Quick mode: "single-agent debate". The parent played every role, so no independence is claimed.
- Normal and deep, with clean briefs and barriers kept: "independent-role debate". Subagents had separate contexts, but shared tool and file access was not technically enforced.
- Any exposure of earlier results or one advocate's output to another out of turn: say what happened and lower the claim accordingly.

Same-model subagents are separate workers but not diverse models; do not present them as diverse opinions.
