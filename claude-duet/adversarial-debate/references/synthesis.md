# Merged draft

Load only when the user asked for a merged or combined draft. The default output is a recommendation; a merge is an extra deliverable.

## What it is and is not

A merged draft is a **new, separate artifact** that combines the strongest parts of the options according to the verdict. It never overwrites an original, edits the canonical document or code, or gets sent anywhere. Asking for a draft is not approval to apply it, commit it, send it, or act on it; each of those needs the user's own words asking for that step.

## Change plan first

Before writing, list each planned change:

| Source (option, section) | Target section | Operation (keep, replace, add, drop) | Reason (issue ID) | Risk or constraint affected |
|---|---|---|---|---|

Also list useful alternatives that were rejected and why. Material decisions the user has not made (for example, a cost ceiling) are flagged as open, not assumed.

## Who writes it

- **Quick:** the parent writes it after the verdict.
- **Normal and deep:** one synthesis-writer subagent (brief W1 in [agent-briefs.md](agent-briefs.md)) that follows the change plan, does not judge its own work, and reports any change it thinks the plan needed instead of making it.

## Provenance

Attribute each meaningful section or block to its source option: a short provenance table after the draft, or inline annotations if the format allows. If authorship was masked during the debate, use the neutral IDs in anything the user plans to share.

## Validate

Check the draft against the requirements and critical claims, its references and structure, contradictions carried over from the options, and new contradictions introduced by the merge. Separate defects inherited from an option from regressions caused by merging. A structurally sound draft is not certified correct or ready to deploy; unresolved critical findings keep it labelled as qualified.

## Where it goes

In the reply by default. If the user wants it kept, save it as a new file under /mnt/project-files (or as a Claude Doc if they asked for a document), with a name that shows it is a draft, and never overwrite an existing file. Report the actual path; never guess a path or link. If the merge fails partway, keep the change plan and whatever partial work exists, labelled as partial.
