import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from agenda_gate import decide


class VerifyBeforeAskTests(unittest.TestCase):
    def setUp(self):
        self.state = {"call_id": "call", "current": "ups", "items": [
            {"id": "ups", "ready": True, "execution": "open"},
            {"id": "next", "ready": True}]}

    def check(self, source, event_id=None, **fields):
        args = {"call_id": "call", "id": event_id or source,
                "kind": "verify_before_ask", "item_id": "ups",
                "fact_id": "rehearsal_window", "need": "fact", "source": source}
        self.state, plan = decide(self.state, {**args, **fields})
        return plan

    def test_calendar_must_be_checked_before_asking(self):
        self.assertEqual(self.check("unchecked")["action"], "check_before_asking")

    def test_resolved_fact_not_asked_even_if_needed(self):
        self.assertEqual(self.check("resolved", evidence_ref="calendar", needed_now=True)["action"],
                         "give_verified_fact_no_question")

    def test_open_slot_not_presence(self):
        gap = "Whether the user will be on-site for the verified calendar opening."
        self.assertEqual(self.check("partial", evidence_ref="calendar", gap=gap, needed_now=True)["gap"], gap)

    def test_partial_without_urgency_leaves_followup_open(self):
        self.assertEqual(self.check("partial", evidence_ref="calendar", gap="on-site presence")["action"],
                         "retain_followup_no_question")

    def test_unavailable_requires_observed_blocker_and_only_exact_gap(self):
        self.assertEqual(self.check("unavailable")["action"], "hold_unverified_lookup")
        self.assertEqual(self.check("unavailable", "retry", evidence_ref="calendar denied")["action"],
                         "hold_unspecified_gap")
        self.assertEqual(self.check("unavailable", "ask", evidence_ref="calendar denied",
                                    gap="available on-site window", needed_now=True)["action"], "ask_gap_only")

    def test_pending_advances_only_when_exchange_can_yield(self):
        self.assertEqual(self.check("pending")["action"], "retain_followup_no_question")
        for safe in (False, True):
            self.state, plan = decide(self.state, {"call_id":"call", "id":str(safe),
                "kind":"yield", "item_id":"ups", "safe_to_yield":safe})
            self.assertEqual(plan["item_id"], "next" if safe else "ups")
        self.assertEqual(self.state["items"][0]["execution"], "open")

    def test_direct_question_is_not_a_lookup_trigger(self):
        _, plan = decide(self.state, {"call_id":"call","id":"question","kind":"question"})
        self.assertEqual(plan["action"], "answer_only")

    def test_pause_prevents_asking_and_stale_context_is_rejected(self):
        self.assertEqual(self.check("unchecked", item_id="next")["action"], "hold_question_context")
        self.state["paused"] = True
        self.assertEqual(self.check("unchecked", "paused")["action"], "paused")

    def test_owner_decision_can_be_asked_without_fake_lookup(self):
        self.assertEqual(self.check("unchecked", need="decision")["action"], "ask_decision_only")


if __name__ == "__main__":
    unittest.main()
