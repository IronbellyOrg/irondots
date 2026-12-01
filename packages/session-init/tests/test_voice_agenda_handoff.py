import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from agenda_gate import decide
from voice_agenda_handoff import build


class HandoffTests(unittest.TestCase):
    def setUp(self):
        self.state = {"call_id": "c", "current": "notification", "items": [
            {"id": "notification", "ready": True, "execution": "pending"},
            {"id": "atlas", "ready": True}]}
        self.event = {"call_id": "c", "id": "turn", "kind": "answer",
                      "item_id": "notification", "safe_to_speak": True}
        self.items = {"atlas": {"spoken": "Next, Project Atlas: the producer needs the scenario briefs and matching layouts."}}

    def compose(self, **fields):
        event = {**self.event, **fields}
        updated, plan = decide(self.state, event)
        return updated, build(call_id="c", event=event, plan=plan, items=self.items,
                              background="pending", answer="No, it has not been delivered.")

    def test_pending_notification_does_not_hold_agenda(self):
        updated, handoff = self.compose()
        self.assertEqual(updated["items"][0]["execution"], "pending")
        self.assertEqual(handoff["intent"], "present_next")
        self.assertEqual(handoff["spoken"], "That’s still pending. Next, Project Atlas: the producer needs the scenario briefs and matching layouts.")
        self.assertTrue(handoff["continuation_due"])
        self.assertFalse(handoff["observed_delivery"])

    def test_direct_question_answers_without_advancing(self):
        updated, handoff = self.compose(kind="question")
        self.assertEqual(updated["current"], "notification")
        self.assertEqual(handoff["spoken"], "No, it has not been delivered.")

    def test_missing_speakable_content_holds_selected_item(self):
        self.items = {}
        _, handoff = self.compose()
        self.assertEqual(handoff["intent"], "prepare_selected")
        self.assertEqual(handoff["next_item_id"], "atlas")
        self.assertTrue(handoff["continuation_due"])

    def test_unchecked_fact_uses_grounded_statement_without_question(self):
        self.items["atlas"].update({"spoken": "Which files did the producer send?", "contains_question": True,
            "question_action": "check_before_asking", "grounded_without_question": "Next, Project Atlas: I’m checking for the producer’s briefs."})
        _, handoff = self.compose()
        self.assertNotIn("?", handoff["spoken"])
        self.assertIn("checking", handoff["spoken"])

    def test_verified_narrow_gap_can_be_asked(self):
        self.items["atlas"].update({"spoken": "Next, Project Atlas: the source is unavailable. Do you have the matching layout?",
            "contains_question": True, "question_action": "ask_gap_only"})
        _, handoff = self.compose()
        self.assertIn("matching layout?", handoff["spoken"])

    def test_unsafe_boundary_and_reconnect_cannot_deliver(self):
        _, handoff = self.compose(safe_to_speak=False)
        self.assertEqual(handoff["spoken"], "")
        self.assertTrue(handoff["continuation_due"])
        _, handoff = self.compose(call_id="different")
        self.assertIsNone(handoff["next_item_id"])

    def test_free_form_status_cannot_smuggle_permission_question(self):
        event = self.event
        _, plan = decide(self.state, event)
        out = build(call_id="c", event=event, plan=plan, items=self.items,
                    background="If you’d like to move on, just say the word.")
        self.assertTrue(out["spoken"].startswith("Next, Project Atlas:"))
        self.assertNotIn("say the word", out["spoken"])

    def test_duplicate_event_not_replayed(self):
        self.state, _ = self.compose()
        _, handoff = self.compose()
        self.assertEqual(handoff["spoken"], "")


if __name__ == "__main__":
    unittest.main()
