"""Build a speech handoff from classified agenda and reducer output. No IO or delivery."""
from agenda_output import check, render, render_status

AGENDA_MOVES = frozenset({"advance", "present_item", "resume_item"})
BLOCKED_QUESTIONS = frozenset({
    "check_before_asking", "retain_followup_no_question", "hold_unverified_lookup",
    "hold_unspecified_gap", "hold_question_context", "give_verified_fact_no_question",
})


def build(*, call_id, event, plan, items, background=None, answer="",
          freshness=None, status=None, status_item_id=None, answer_item_ids=()):
    """Compose reviewed wording, and seal it when the voice checkpoint is supplied."""
    handoff = _compose(call_id=call_id, event=event, plan=plan, items=items,
                       background=background if freshness is None else None,
                       answer=answer)
    if freshness is None:
        return handoff
    if event.get("kind") == "pause" and plan.get("action") == "paused" and event.get("call_id") == call_id:
        handoff.update(intent="pause", spoken="I’ll pause here.")
    relevant = set()
    if handoff["intent"] == "present_next":
        relevant.add(handoff["next_item_id"])
        if status is not None:
            if not status_item_id:
                raise ValueError("spoken status must identify its source item")
            relevant.add(status_item_id)
            handoff["spoken"] = render_status(status) + " " + handoff["spoken"]
    elif handoff["intent"] == "answer_only":
        relevant.update(answer_item_ids)
    stamp = _stamp(freshness, relevant)
    handoff["seal"] = {
        "context": stamp if stamp and event.get("intent_rev") == stamp[1] else None,
        "items": tuple(sorted(relevant)),
        "spoken": handoff["spoken"],
        "intent": handoff["intent"],
        "item_id": handoff["next_item_id"],
        "action": plan.get("action"),
    }
    return handoff


def _stamp(snapshot, item_ids):
    """Read independently tracked revisions, not just the candidate's turn ID."""
    if not isinstance(snapshot, dict):
        return None
    keys = ("call_id", "intent_rev", "agenda_rev", "paused", "safe_to_speak")
    values = tuple(snapshot.get(key) for key in keys)
    if (not isinstance(values[0], str) or not values[0]
            or any(not _valid_revision(v) for v in values[1:3])
            or any(type(v) is not bool for v in values[-2:])):
        return None
    revisions = snapshot.get("item_revs", {})
    if not isinstance(revisions, dict) or any(not _valid_revision(revisions.get(item_id)) for item_id in item_ids):
        return None
    return values + tuple((item_id, revisions[item_id]) for item_id in sorted(item_ids))


def _valid_revision(value):
    return (type(value) is int and value >= 0) or (isinstance(value, str) and bool(value.strip()))


def _compose(*, call_id, event, plan, items, background=None, answer=""):
    result = {
        "call_id": call_id, "event_id": event.get("id"), "intent": "hold",
        "spoken": "", "next_item_id": None, "observed_delivery": False,
        "continuation_due": False, "reviewed_next": None,
    }
    if not call_id or event.get("call_id") != call_id or plan.get("action") in {"hold_identity", "ignore_replay"}:
        return result
    if event.get("kind") == "question":
        return {**result, "intent": "answer_only", "spoken": answer.strip()}
    if plan.get("action") not in AGENDA_MOVES:
        return result
    target = plan.get("item_id")
    if not target:
        return result
    result.update({"next_item_id": target, "continuation_due": True})
    if event.get("safe_to_speak") is not True:
        return result
    item = items.get(target, {})
    text = item.get("spoken", "").strip()
    action = item.get("question_action")
    if item.get("contains_question") is True and action not in {"ask_decision_only", "ask_gap_only"}:
        # Supply the evidence-backed, question-free portion when known; never silently take the unverified text.
        text = item.get("grounded_without_question", "").strip()
    if action in BLOCKED_QUESTIONS:
        text = item.get("grounded_without_question", "").strip()
    # A free-form status can smuggle in the exact extra question that triggered this regression.
    # Use a separately verified state and a fixed optional acknowledgment instead.
    useful_status = {"pending": "That’s still pending.", "complete": "That’s done."}.get(background, "")
    if not text:
        return {**result, "intent": "prepare_selected", "spoken": useful_status}
    spoken = " ".join(x for x in (useful_status, text) if x)
    return {**result, "intent": "present_next", "spoken": spoken,
            "reviewed_next": {"item_id": target, "brief": text}}


def check_release(*, plan, handoff, candidate, status=None, latest=None):
    """At the last controllable boundary, compare independent state, then exact text.

    A rejected stale candidate has no replacement. Reclassify/rebuild from live
    inputs instead of replaying any fragment of the old utterance.
    """
    if "seal" in handoff:
        seal = handoff["seal"]
        stamp = _stamp(latest, seal["items"])
        if (not stamp or stamp != seal["context"] or stamp[0] != handoff["call_id"]
                or stamp[4] is not True or (stamp[3] and seal["intent"] == "present_next")
                or seal["action"] != plan.get("action")
                or (seal["intent"] == "answer_only" and seal["action"] != "answer_only")
                or (seal["intent"] == "present_next" and seal["item_id"] != plan.get("item_id"))):
            return {"release": False, "reason": "stale or unverified voice checkpoint", "replacement": ""}
        expected = seal["spoken"]
        if not expected or seal["intent"] not in {"present_next", "answer_only", "pause"}:
            return {"release": False, "reason": "no agenda speech ready", "replacement": ""}
        return {"release": candidate == expected,
                "reason": "exact_match" if candidate == expected else "candidate differs from sealed speech",
                "replacement": expected}
    if latest is not None:
        return {"release": False, "reason": "missing voice checkpoint seal", "replacement": ""}

    if handoff["intent"] == "present_next":
        speech = {"next": handoff["reviewed_next"]}
        if status is not None:
            speech["status"] = status
    elif handoff["intent"] == "answer_only" and plan.get("action") == "answer_only":
        speech = {"answer": handoff["spoken"]}
    else:
        return {"release": False, "reason": "no agenda speech ready", "replacement": ""}
    try:
        return check(plan, speech, candidate)
    except (ValueError, KeyError, TypeError):
        return {"release": False, "reason": "handoff and output do not agree", "replacement": ""}


def exact_candidate(*, plan, handoff, status=None):
    """Return approved text only; caller still must authorize release with live state."""
    if "seal" in handoff:
        return handoff["seal"]["spoken"]
    if handoff["intent"] == "present_next":
        speech = {"next": handoff["reviewed_next"]}
        if status is not None:
            speech["status"] = status
        return render(plan, speech)
    if handoff["intent"] == "answer_only" and plan.get("action") == "answer_only":
        return render(plan, {"answer": handoff["spoken"]})
    return ""
