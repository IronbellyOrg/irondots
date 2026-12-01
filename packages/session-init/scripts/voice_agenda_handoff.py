"""Build a speech handoff from classified agenda and reducer output. No IO or delivery."""
from agenda_output import check, render

AGENDA_MOVES = frozenset({"advance", "present_item", "resume_item"})
BLOCKED_QUESTIONS = frozenset({
    "check_before_asking", "retain_followup_no_question", "hold_unverified_lookup",
    "hold_unspecified_gap", "hold_question_context", "give_verified_fact_no_question",
})


def build(*, call_id, event, plan, items, background=None, answer=""):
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


def check_release(*, plan, handoff, candidate, status=None):
    """Bind the final candidate to the independently selected and reviewed handoff."""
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
    """Render reviewed segments; never derive them from a free-form candidate."""
    if handoff["intent"] == "present_next":
        speech = {"next": handoff["reviewed_next"]}
        if status is not None:
            speech["status"] = status
        return render(plan, speech)
    if handoff["intent"] == "answer_only" and plan.get("action") == "answer_only":
        return render(plan, {"answer": handoff["spoken"]})
    return ""
