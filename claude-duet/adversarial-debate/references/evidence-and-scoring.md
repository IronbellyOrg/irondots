# Evidence, criteria and selection

Load before judging. Semantic judgments stay judgments; this file keeps them traceable.

## Criteria

Choose the smallest set of criteria that decides the user's question, and freeze it before anyone argues. For each: ID, description, critical or not, applicable or not (with a reason), where it comes from (user constraint, requirement, inferred), and what evidence would settle it.

Typical dimensions: requirement coverage, correctness, feasibility, dependencies, operability, cost, clarity, material risks and invariants. These are prompts, not a mandatory count. A brief factual choice does not need three invented risks.

Ask the user only when a missing priority would change the decision. A focus they set never suppresses a correctness or safety blocker.

## Per-criterion verdicts

For every applicable criterion and option, record: claim, evidence with exact location, verdict, rationale.

Verdicts: **met**, **not met**, **unknown**, **not applicable**. Unknown is not failed; not applicable needs a reason.

Evidence discipline:

- A quote proves what a source says, not that the assertion is true.
- Repeated assertions from one origin are one piece of evidence. Copied text across options is not corroboration.
- Mentions of requirement IDs, numbers or heading counts are diagnostics, not proof of coverage or correctness.
- Keep minority counter-evidence and gaps visible.
- Do not reward verbosity, invented specificity, or majority agreement.

## Gates first, then tradeoffs

1. **Critical gates.** A critical not-met or unknown prevents an unconditional recommendation for that option. If every option fails, the verdict is a repair, an evidence-gathering step or "no eligible option"; never suspend the gate because everything failed. Accepting a known risk is a separate decision for the user to make in their own words, not a fix.
2. **Tradeoffs.** Compare eligible options against the user's stated priorities and the documented tradeoffs. A tie can remain a tie.
3. **Order check (normal and deep).** Re-evaluate the finalists in reverse presentation order and resolve any changed judgment on evidence. A reread by the same coordinator is an order-sensitivity check and must be labelled so. Deep adds a fresh reverse-order judge (brief J2); call that an independent order check only because it did not see the first ruling. Quick: note that the check was not done. Neither proves bias is gone.

Size the ceremony to the decision. Do not invent risk to justify process.

## Masking authorship (on request)

When the user asks to hide who wrote each option, give roles copies with authorship metadata removed and neutral IDs, keeping the originals and a private mapping. Do not remove substantive technical names (a model, API or product that is part of the proposal), quotations or evidence. Masking does not make identical evidence independent.

## Weighted scores (only on request)

- Freeze criterion IDs, applicability, weights and normalisation before evaluation.
- Show met, not met and unknown separately. Never drop unknown criteria to inflate a normalised score; keep them in the denominator or show the score as a range.
- Exclude not-applicable criteria with reasons. No applicable criteria means no score, not 100%.
- Check the arithmetic, and check critical gates independently of totals: a high total never overrides a failed gate.
- Never present advocate unanimity as a confidence percentage. Claim no accuracy, speed or cost benefit without a measurement.

## Missing evidence

Continue with the supplied evidence and name the gap: what is missing, why it matters, and what would settle it. If the user wants the gap researched, do so within the scope they set (web search, their connected tools, or a research skill if one is available). If nothing suitable is available, say so; do not improvise a research process and present it as one. Domain validation beyond the evidence inspected remains the user's call.
