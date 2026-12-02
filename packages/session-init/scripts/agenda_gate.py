#!/usr/bin/env python3
"""Pure agenda transition check. No speech, persistence, authorization or provider tools."""
import argparse
import copy
import json
import sys

VERSION = "session-init-agenda-gate/1"

def decide(state, event):
    """Accept classified evidence, preserve the cursor, return one proposed action."""
    state = copy.deepcopy(state)
    rows = state["items"]
    by_id = {row["id"]: row for row in rows}
    if len(by_id) != len(rows):
        raise ValueError("duplicate agenda item ID")
    current = state.get("current")
    if current is not None and current not in by_id:
        raise ValueError("unknown current item")
    seen = state.setdefault("recent_events", [])
    discussed = state.setdefault("discussed", [])
    updates = state.setdefault("pending_updates", [])
    skipped = state.setdefault("skipped", [])
    if any(i not in by_id for i in discussed) or len(set(discussed)) != len(discussed):
        raise ValueError("invalid discussed IDs")
    if state.get("call_id") != event.get("call_id") or not state.get("call_id"):
        return state, {"action":"hold_identity"}
    eid = event["id"]
    if not isinstance(eid, str) or not eid:
        raise ValueError("missing event identity")
    if eid in seen:
        return state, {"action":"ignore_replay"}
    seen[:] = (seen + [eid])[-64:]
    kind = event["kind"]

    def next_item():
        if state.get("paused"):
            return {"action":"paused"}
        target = next((row["id"] for row in rows
                       if row.get("ready") is True and row["id"] not in discussed and row["id"] not in skipped), None)
        state["current"] = target
        state.pop("submission_id", None)
        state["delivery"] = "selected" if target else None
        state["continuation_due"] = target is not None
        return {"action":"advance","item_id":target} if target else {"action":"no_ready_item"}

    if kind == "question":
        return state, {"action":"answer_only"}
    if kind == "verify_before_ask":
        if state.get("paused"):
            return state, {"action":"paused"}
        target = event.get("item_id")
        fact = event.get("fact_id")
        if not current or target != current or not isinstance(fact, str) or not fact:
            return state, {"action":"hold_question_context"}
        scope = {"item_id": current, "fact_id": fact}
        need = event.get("need")
        if need == "decision":
            return state, {"action":"ask_decision_only", **scope}
        if need != "fact":
            return state, {"action":"hold_question_context", **scope}
        source = event.get("source")
        if source == "unchecked":
            return state, {"action":"check_before_asking", **scope}
        if source == "pending":
            return state, {"action":"retain_followup_no_question", **scope}
        if source in ("resolved", "partial", "unavailable", "not_permitted"):
            evidence = event.get("evidence_ref")
            if not isinstance(evidence, str) or not evidence:
                return state, {"action":"hold_unverified_lookup", **scope}
            if source == "resolved":
                return state, {"action":"give_verified_fact_no_question", **scope}
            if not isinstance(event.get("gap"), str) or not event["gap"].strip():
                return state, {"action":"hold_unspecified_gap", **scope}
            if event.get("needed_now") is not True:
                return state, {"action":"retain_followup_no_question", **scope}
            return state, {"action":"ask_gap_only", **scope, "gap":event["gap"]}
        return state, {"action":"hold_question_context", **scope}
    if kind == "pause":
        state["paused"] = True
        return state, {"action":"paused"}
    if kind == "resume":
        state["paused"] = False
        if current and current not in discussed and by_id[current].get("ready") is True:
            return state, {"action":"resume_item","item_id":current}
        return state, next_item()
    if kind == "yield":
        if state.get("paused"):
            return state, {"action":"paused"}
        if event.get("safe_to_yield") is not True:
            return state, {"action":"preserve_current","item_id":current}
        if event.get("item_id") != current:
            return state, {"action":"hold_answer_mismatch"}
        if current and current not in discussed and current not in skipped:
            skipped.append(current)
        # No reason code, answer, decision or execution state is required.
        return state, next_item()
    if kind == "answer":
        if state.get("paused"):
            return state, {"action":"paused"}
        target = event.get("item_id")
        if not current or target != current or current in discussed:
            return state, {"action":"hold_answer_mismatch"}
        discussed.append(current)
        # Execution status is intentionally neither read nor written.
        return state, next_item()
    if kind == "next":
        if state.get("paused"):
            state["paused"] = False
        if current and current not in discussed and by_id[current].get("ready") is True:
            if state.get("delivery") != "delivered":
                state["continuation_due"] = True
                return state, {"action":"present_item","item_id":current}
            if current not in skipped:
                skipped.append(current)
        return state, next_item()
    if kind == "submitted":
        sid = event.get("submission_id")
        if (not current or event.get("item_id") != current or state.get("paused")
                or not isinstance(sid, str) or not sid or state.get("delivery") == "delivered"):
            return state, {"action":"hold_unverified_delivery"}
        state["guarded_delivery"] = True
        state["submission_id"] = sid
        state["delivery"] = "submitted"
        state["continuation_due"] = True
        return state, {"action":"preserve_current","item_id":current}
    if kind in ("delivered","interrupted"):
        if current is None or event.get("item_id") != current:
            return state, {"action":"preserve_current","item_id":current}
        if (state.get("guarded_delivery") or "submission_id" in event) and (
                not state.get("submission_id") or state["submission_id"] != event.get("submission_id")):
            return state, {"action":"hold_unverified_delivery"}
        if kind == "delivered":
            if event.get("observed") is not True:
                return state, {"action":"hold_unverified_delivery"}
            state["delivery"] = "delivered"
            state["continuation_due"] = False
        else:
            state["delivery"] = "interrupted"
            state["continuation_due"] = True
        return state, {"action":"preserve_current","item_id":current}
    if kind == "background":
        return state, {"action":"preserve_current","item_id":current}
    if kind == "update":
        target = event.get("item_id")
        if target not in by_id or event.get("change") not in ("closed","progress","status","decision"):
            return state, {"action":"preserve_current","item_id":current}
        if event.get("verified") is not True or not event.get("evidence_ref"):
            return state, {"action":"hold_unverified_update"}
        key = [target,event["change"],event["evidence_ref"]]
        delivered = state.setdefault("handled_updates", [])
        if key in updates or key in delivered:
            return state, {"action":"preserve_current","item_id":current}
        updates.append(key)
        return state, {"action":"offer_update_at_safe_boundary","item_id":target,"resume_item_id":current}
    if kind == "update_handled":
        key = event.get("key")
        if key not in updates:
            return state, {"action":"preserve_current","item_id":current}
        updates.remove(key)
        delivered = state.setdefault("handled_updates", [])
        delivered[:] = (delivered + [key])[-64:]
        if state.get("paused"):
            return state, {"action":"paused"}
        if current:
            return state, {"action":"resume_item","item_id":current}
        return state, next_item()
    if kind == "reopen":
        target = event.get("item_id")
        if target not in by_id:
            return state, {"action":"hold_answer_mismatch"}
        if target in discussed:
            discussed.remove(target)
        if target in skipped:
            skipped.remove(target)
        state["current"] = target
        state.pop("submission_id", None)
        state["delivery"] = "selected" if target else None
        state["continuation_due"] = target is not None
        return state, {"action":"resume_item","item_id":target}
    raise ValueError("unknown event kind")

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("payload", nargs="?", help="JSON file; stdin when omitted")
    args = parser.parse_args()
    if args.payload:
        with open(args.payload, encoding="utf-8") as stream:
            payload = json.load(stream)
    else:
        payload = json.load(sys.stdin)
    if payload["contract"] != VERSION:
        raise ValueError("unsupported contract")
    state, plan = decide(payload["state"], payload["event"])
    print(json.dumps({"contract":VERSION,"state":state,"plan":plan}))

if __name__ == "__main__":
    main()
