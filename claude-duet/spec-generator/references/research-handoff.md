# Research handoff

Load when a spec needs research you cannot settle from supplied evidence plus a quick check of official sources. Output: a bounded research brief, then findings and gaps mapped into the spec. Research returns evidence, never new authority, and never writes anything back on its own.

## Decide whether to hand off at all

- **Localized correction:** no research workflow. Use the supplied material.
- **One missing fact:** check the official or primary source yourself. If that does not settle it, record it as an open item and ask the user before going deeper, unless their request already asked for research of that depth.
- **Material investigation** (several questions, comparing options, surveying prior art, checking a platform's real capabilities): hand it off, below.

Spec rigor (tiny / standard / high-risk) is not research depth. Assess two things separately, each with a reason:

- **Complexity:** how many questions, sources and moving parts.
- **Importance:** how much rides on the answer. Unknown importance is not low importance.

Then pick a depth:

| Depth | Use when |
| --- | --- |
| quick | a narrow, low-consequence question with direct authoritative evidence |
| normal | the default when the user named no depth |
| deep | high complexity and high importance; recommend it to the user rather than starting it unasked if it means much more effort than they asked for |

If the user named a depth, keep it. A quick pass on a consequential question gets narrow, targeted verification or an honest "inconclusive / partial", not a silent expansion. A simple but consequential question can stay narrow with stronger verification. If you must adjust the user's depth, say so; do not override it silently.

Without effort limits from the user, predeclare a finite set of questions and sources and do one pass: collect, appraise, synthesize. No automatic re-planning or extra fan-out beyond that set. New question families, private sources, a material jump in effort, or anything with effects need the user's go-ahead.

## Where to send it

- **`deep-research` skill:** for a multi-source investigation that should come back as a synthesized report with citations. It coordinates its own research subagents, so only the session that holds the Agent tool can run it. If you are yourself a subagent, return the research brief to your caller instead.
- **One or a few subagents (Agent tool):** for bounded, well-defined questions, such as "read these three skill folders and list every tool each one calls". Briefs must stand alone; see [subagent drafting](subagent-drafting.md).
- **Yourself:** for a handful of direct lookups.

If the skill or tool you need is missing, disabled or blocked, name exactly what is missing and what it blocks. Keep drafting the independent parts. Do not claim the research ran, do not substitute a similarly named tool silently, and do not invoke this skill recursively.

## The brief

Whatever runs the research gets a brief that stands on its own (the receiver has none of your context):

- **Objective:** the decision the research serves, in one or two sentences.
- **Questions:** numbered (`RQ-1`, `RQ-2`) so findings can be traced to spec requirements.
- **Scope:** included and excluded topics, time horizon, audience.
- **Depth:** quick / normal / deep, and whether the user chose it or you defaulted it.
- **Known evidence:** sources already read, with versions, as sources and not as conclusions.
- **Source policy:** allowed and prohibited sources; privacy limits; no private data beyond what the user's request needs.
- **Effort:** the user's limits, or the finite question and source set.
- **Effects:** read only. No sending, posting, sharing, signing in, buying or writing outside its own working files.
- **Return format:** findings per question, each claim with its source and whether it was observed or source-reported; coverage (which questions were answered, partly answered, not reached); contradictions; what was not checked and why; stopping reason.

## Using what comes back

Check, before you put anything in the spec:

- the result stayed within the scope and depth you asked for;
- each claim is supported by a cited source, and the source is fresh enough for the question;
- every question is covered or marked not reached;
- contradictory evidence is kept, not smoothed over;
- observed facts stay separate from reported claims, and recommendations from facts.

Map useful claims and unresolved questions to requirement IDs, prerequisites and acceptance tests.

"Complete within scope" means bounded completion, not universal certainty. A partial, blocked or cancelled result stays visible; proceed only on the unaffected sections. An unresolved critical question keeps the requirements that depend on it from being called implementation-ready. A survey whose task was to find unknowns can finish while still listing them. A malformed or off-scope result gets one bounded correction or is recorded as partial; never erase missing evidence. No search result is not proof of absence.

Saving the spec is separate from the research. If saving fails, fix the save; do not repeat the research.
