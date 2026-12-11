# Debate mode

Compare 2 to 10 options, proposals or positions through structured, evidence-backed debate, and return a supported recommendation, an honest tie, or no selection.

## Contents

1. Intake
2. Issue ledger
3. Rounds by depth
4. Barriers
5. Agreement
6. Judgment and stopping
7. Failure handling
8. Result template

## 1. Intake

Resolve, from the user's actual request:

- **Decision question.** What exactly is being decided, and for whom.
- **Options.** Compare mode: 2 to 10 readable options, each with a stable ID (A, B, C...), a version or date, and how much of it was read. Generate-and-compare mode: a readable brief, the kind of output wanted, and 2 to 10 perspectives to generate from. After generation, at least two real outputs must exist; one surviving output is not a debate.
- **Constraints and criteria.** Non-negotiable constraints become critical gates. Freeze the criteria before anyone argues ([evidence-and-scoring.md](evidence-and-scoring.md)).
- **Depth.** Quick unless the user asked for normal or deep. Rounds: quick has one statement per side; normal adds one rebuttal round; deep adds at most one targeted final round. Independent review is in addition to the rounds, not a licence for more.
- **Duplicates.** Mark options that are byte-identical or copy each other's evidence. They do not corroborate each other.
- **Lineage.** If an option is itself the output of an earlier debate or synthesis, label it as such.

Ask one question only when a missing priority would change the decision. Otherwise state the assumption and proceed.

## 2. Issue ledger

Build a source-linked ledger before judging. Stable ID prefixes:

| Prefix | Kind | Example |
|---|---|---|
| S | Structural difference | A is one service, B splits read and write paths |
| C | Substantive content difference | A retries 3 times, B uses a dead-letter queue |
| X | Contradiction (within or across options) | A's SLA section conflicts with its timeout values |
| U | Unique contribution | Only C handles tenant deletion |
| A | Shared assumption | All options assume the queue preserves order |

Each entry: ID, exact source and section, the claim (falsifiable claim or stated preference), impact, and status. Classify factual material as observed, source-reported, inferred, proposed or unknown; a user decision is not a factual claim.

**Shared assumptions are the point.** Extract what agreement silently requires as well as what is disputed. Mark each assumption stated, unstated, contradicted or unknown. Promote every material unstated or contradicted assumption to a decision point that each side must ACCEPT, REJECT or QUALIFY with evidence. Similar options still get this check; cosmetic duplication never excuses a shared false premise.

Classify concerns by level where useful (surface, structure, state and behaviour). Mark irrelevant levels "not applicable" with a reason. Do not invent findings to fill an empty category.

In normal and deep, the coordinator builds the full ledger in wave 3, from the original sources and the whole debate. Before that, the shared assumptions and invariant findings from reviewer phase 1 reach every advocate at the rebuttal barrier, so each side must answer them; nothing ledger-like reaches advocates in round 1, so it cannot steer their first statements. In quick, the parent builds the ledger after writing all opening statements.

## 3. Rounds by depth

### Quick (0 Agent calls)

The parent, in order: (1) writes each side's opening statement in turn, steel-man first, as if it were that side's best advocate; (2) builds the ledger; (3) runs the invariant probe ([invariant-probe.md](invariant-probe.md)) on raw sources, then against the statements; (4) judges. Label the result "single-agent debate". If the decision is consequential, offer normal depth in one line.

### Normal (2N + 3 Agent calls)

- **Wave 1 (parallel):** N advocates, one per option (brief D1), each getting the same packet: all options, constraints, criteria, its assigned option. Plus reviewer phase 1 (brief P1) on raw sources only.
- **Barrier.** Wait for all N statements and the reviewer's raw assessment.
- **Wave 2 (parallel):** N rebuttals (brief D2), each getting the same packet: all first statements plus the shared assumptions and invariant findings from reviewer phase 1. The parent passes these on verbatim, with no commentary of its own. Plus reviewer phase 2 (brief P2), getting its own phase 1 findings plus all first statements.
- **Barrier.** Wait for all rebuttals and the reviewer challenge.
- **Wave 3:** One coordinator (brief J1) gets the original packet, all statements, all rebuttals and both reviewer phases. It builds or completes the ledger, applies gates, weighs tradeoffs, re-evaluates the finalists in reverse order (labelled as an order-sensitivity reread), and rules.

### Deep (up to 3N + 4 Agent calls)

Normal, with two additions:

- **Targeted final round** after wave 2: only advocates whose options still have open material issues (at most N calls, brief D3), all receiving the same packet of rebuttals and the reviewer's phase 2 findings. Then the coordinator rules.
- **Independent order check** after the coordinator: one fresh judge (brief J2) gets the original packet and the full debate with options presented in reverse order, and no coordinator verdict. If its ruling differs, the parent reports both and the evidence behind the difference; it does not silently pick one. This is a bias check, not proof that bias is gone.

Add one synthesis-writer call (brief W1) at normal or deep only when the user asked for a merged draft.

## 4. Barriers

- Nobody sees a sibling's output until every sibling in that round has finished. A fast advocate's statement waits.
- Every advocate in a round gets the same packet. Later speakers get no extra evidence.
- If material new evidence appears mid-debate, every affected role gets it, and work done without it is redone or marked as done without it.
- Earlier runs' conclusions, scores and critiques stay out of every packet until the new verdict is recorded ([isolation.md](isolation.md)).

## 5. Agreement

Agreement describes advocate alignment. It is not truth, confidence or probability.

- Freeze the eligible issue IDs: material disputes, promoted assumptions and unique contributions that are decision points. Exclude duplicates and cosmetic or non-applicable items, with a reason.
- An issue is agreed only if every expected advocate explicitly supports the same disposition under the same conditions. A split, abstention or missing response is not agreement. Never shrink the roster to raise the ratio.
- Ratio = agreed eligible IDs / eligible IDs. With zero eligible IDs, the ratio is undefined; say so rather than reporting 100%.
- Agreement never overrides a critical unknown, contrary primary evidence or a high-severity probe finding.

## 6. Judgment and stopping

Judge with [evidence-and-scoring.md](evidence-and-scoring.md): critical gates first, then tradeoffs against the user's priorities. A tie can stay a tie. If every option fails a critical gate, the verdict is "no eligible option": recommend the repair, the evidence to gather, or a combination, and do not suspend the gate because everything failed.

Stop when the scope is covered, the last round for the depth is done, the user cancels, or a blocker is hit. Unresolved disagreement and critical unknowns stay visible in the result. No forced winner and no claim of convergence from a check that did not run.

## 7. Failure handling

- An advocate returns something malformed or misses a required element (no steel-man, a material assumption not addressed): flag the omission; re-ask once within the same round if worthwhile; never write its answer for it.
- A subagent fails or cannot be started: retry once if it clearly did not complete. If it still fails, report the result as partial with the missing role named.
- Fewer than two advocates complete: return the available analysis as partial; do not call it a debate.
- The reviewer could not run at normal or deep: the verdict is partial; it is not a clean pass.
- The user cancels: stop starting new work and return what exists, labelled partial.

## 8. Result template

```markdown
## Debate: [decision question]

**Verdict:** [Recommend B / Recommend B with conditions / Tie between A and C / No eligible option]
[Two or three sentences on what carries it.]

**Conditions:** [what must be true or done for the recommendation to hold]
**Strongest dissent:** [the best surviving argument against the verdict, and who made it]

### Options
| ID | Option | Critical gates | Key strength | Key weakness |
|---|---|---|---|---|
| A | ... | Pass / Fail: [criterion] / Unknown: [criterion] | ... | ... |

### Steel-man of each option
- **A:** ...
- **B:** ...

### Shared assumptions
| ID | Assumption | Status | Dispositions |
|---|---|---|---|
| A1 | ... | unstated / contradicted / ... | A: accept, B: qualify ([condition]) |

### Decisive issues
- **C3:** [issue], [evidence and location], [how it was resolved or why it stays open]

### Invariant and sufficiency findings
- **INV-2 (high):** ... [addressed / unaddressed / unknown]

### Agreement
[n of m eligible issues agreed; list the unresolved ones. Not a confidence measure.]

### What would change the verdict
- [specific evidence or condition]

### Limits
- Depth: [quick single-agent / normal / deep], Agent calls used: [n]
- [Anything unread, unchecked, partial or failed]
```

Scale to the stakes: for a small decision, the verdict, steel-mans, decisive issues and limits are enough.
