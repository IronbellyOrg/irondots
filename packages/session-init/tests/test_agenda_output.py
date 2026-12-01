import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from agenda_gate import decide
from agenda_output import check, render


class AgendaOutputTests(unittest.TestCase):
    def setUp(self):
        self.state = {
            "call_id": "call", "current": "morgan",
            "items": [{"id": "morgan", "ready": True, "execution": "pending"},
                      {"id": "atlas", "ready": True}],
        }

    def run_event(self, event, **args):
        self.state, plan = decide(self.state, {
            "call_id": "call", "id": str(event) + str(args), "kind": event, **args})
        return plan

    def case_pending(self):
        plan = self.run_event("answer", item_id="morgan")
        speech = {
            "status": {"state": "pending", "label": "The private DM to Morgan",
                       "evidence_ref": "dispatch receipt without reply"},
            "next": {"item_id": "atlas", "brief": "Project Atlas’s playtest tasks need the matched scenario briefs."},
        }
        return plan, speech

    def test_actual_live_regression_is_rejected_at_release(self):
        plan, speech = self.case_pending()
        failed = ("I’ll send Morgan a private ClickUp message with the Wednesday time and "
                  "the two agenda points. If you’d like to move to a different item while "
                  "I run those, just say the word.")
        result = check(plan, speech, failed)
        self.assertFalse(result["release"])
        self.assertIn("Next: Project Atlas’s", result["replacement"])
        self.assertEqual(self.state["items"][0]["execution"], "pending")

    def test_status_is_not_a_substitute_for_the_next_item(self):
        plan, speech = self.case_pending()
        self.assertFalse(check(plan, speech, "The private DM to Morgan is still pending.")["release"])
        self.assertFalse(check(plan, speech, "The private DM to Morgan is still pending. Next item.")["release"])

    def test_coda_is_rejected_without_phrase_blacklist(self):
        plan, speech = self.case_pending()
        planned = render(plan, speech)
        for coda in ("Your move.", "Should we switch?", "Say the word.", "Okay with you?"):
            with self.subTest(coda=coda):
                self.assertFalse(check(plan, speech, planned + " " + coda)["release"])

    def test_valid_utterance_passes(self):
        plan, speech = self.case_pending()
        good = "The private DM to Morgan is still pending. Next: Project Atlas’s playtest tasks need the matched scenario briefs."
        self.assertTrue(check(plan, speech, good)["release"])

    def test_stale_or_mismatched_item_holds(self):
        plan, speech = self.case_pending()
        speech["next"]["item_id"] = "wrong"
        with self.assertRaisesRegex(ValueError, "does not match"):
            check(plan, speech, "Next: wrong")

    def test_direct_why_is_answer_only_without_follow_on(self):
        plan = self.run_event("question")
        speech = {"answer": "A pending send should not have blocked the agenda."}
        self.assertTrue(check(plan, speech, speech["answer"])["release"])
        self.assertFalse(check(plan, speech, speech["answer"] + " Next: Project Atlas.")["release"])
        self.assertEqual(self.state["current"], "morgan")

    def test_pause_is_not_advance(self):
        plan = self.run_event("pause")
        self.assertTrue(check(plan, {}, "I’ll pause here.")["release"])
        self.assertFalse(check(plan, {}, "Next: Project Atlas.")["release"])
        self.assertEqual(self.state["current"], "morgan")

    def test_no_ready_item_is_not_a_permission_question(self):
        self.state["items"][1]["ready"] = False
        plan = self.run_event("answer", item_id="morgan")
        self.assertTrue(check(plan, {}, "There are no other ready items.")["release"])
        self.assertFalse(check(plan, {}, "Do you want to continue?")["release"])

    def test_interruption_cannot_claim_delivery_and_can_retry_selected_item(self):
        plan, speech = self.case_pending()
        interrupted = self.run_event("interrupted", item_id="atlas")
        self.assertFalse(check(interrupted, {}, render(plan, speech))["release"])
        self.assertTrue(self.state["continuation_due"])
        resumed = self.run_event("resume")
        self.assertTrue(check(resumed, speech, render(plan, speech))["release"])
        self.assertNotEqual(self.state["delivery"], "delivered")

    def test_missing_status_evidence_anchor_cannot_claim_confirmation(self):
        plan, speech = self.case_pending()
        speech["status"].update({"state": "verified", "evidence_ref": None})
        with self.assertRaises(ValueError):
            render(plan, speech)

    def test_unsafe_yield_does_not_present_next(self):
        plan = self.run_event("yield", item_id="morgan", safe_to_yield=False)
        self.assertFalse(check(plan, {}, "Next: Project Atlas.")["release"])
        self.assertEqual(self.state["current"], "morgan")


if __name__ == "__main__":
    unittest.main()
