#!/usr/bin/env python3
"""Render and check the exact candidate for an agenda transition; no speech or effects."""
import argparse
import json
import sys

CONTRACT = "session-init-agenda-output/1"
ADVANCING = {"advance", "present_item", "resume_item"}
INERT = {"preserve_current", "ignore_replay", "hold_identity",
         "hold_answer_mismatch", "hold_unverified_delivery"}
STATUS = {
    "pending": "{label} is still pending.",
    "verified": "{label} is confirmed.",
    "blocked": "{label} is blocked.",
}


def text(value):
    if not isinstance(value, str) or not value.strip():
        raise ValueError("missing speech text")
    return value.strip()


def render(plan, speech):
    """Project structured, validated input to the sole authorized utterance.

    Plan is the local reducer result. Speech is reviewed content: a known item
    brief, answer, or sourced status label. Never populate these from a
    candidate the gate is asked to test.
    """
    action = plan["action"]
    pending = speech.get("status")
    if action in ADVANCING:
        if set(speech) - {"next", "status"}:
            raise ValueError("unplanned speech segment")
        item = speech.get("next")
        if not isinstance(item, dict) or set(item) != {"item_id", "brief"}:
            raise ValueError("next item requires a concrete brief")
        if not plan.get("item_id") or item["item_id"] != plan["item_id"]:
            raise ValueError("next item does not match reducer plan")
        prefix = render_status(pending) + " " if pending is not None else ""
        return prefix + "Next: " + text(item["brief"])
    if action == "answer_only":
        if set(speech) != {"answer"}:
            raise ValueError("direct question permits only its answer")
        return text(speech["answer"])
    if action in {"paused", "no_ready_item"}:
        if speech:
            raise ValueError("pause or empty queue does not allow an agenda segment")
        return ("I’ll pause here." if action == "paused" else
                "There are no other ready items.")
    if action in INERT:
        if speech:
            raise ValueError("cannot release an interrupted or unverified transition")
        return ""
    raise ValueError("unhandled action: not an agenda-transition output")


def render_status(status):
    if not isinstance(status, dict) or set(status) != {"state", "label", "evidence_ref"}:
        raise ValueError("status must be sourced and constrained")
    text(status["evidence_ref"])
    label = text(status["label"])
    if status["state"] not in STATUS or any(c in label for c in "?\n\r"):
        raise ValueError("invalid status state or label")
    return STATUS[status["state"]].format(label=label)


def check(plan, speech, candidate):
    """Exact release check is intentionally stricter than linguistic similarity."""
    expected = render(plan, speech)
    if candidate != expected:
        return {"release": False, "reason": "candidate differs from exact approved speech",
                "replacement": expected}
    return {"release": bool(expected), "reason": "exact_match" if expected else "no_speech",
            "replacement": expected}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("payload", nargs="?", help="JSON file; stdin when omitted")
    args = parser.parse_args()
    try:
        if args.payload:
            with open(args.payload, encoding="utf-8") as stream:
                payload = json.load(stream)
        else:
            payload = json.load(sys.stdin)
        if payload["contract"] != CONTRACT:
            raise ValueError("unsupported contract")
        result = check(payload["plan"], payload["speech"], payload["candidate"])
    except (ValueError, KeyError, TypeError) as exc:
        result = {"release": False, "reason": str(exc)}
    print(json.dumps(result, ensure_ascii=False))
    return 0 if result["release"] else 1


if __name__ == "__main__":
    sys.exit(main())
