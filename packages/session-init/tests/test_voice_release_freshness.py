import copy
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from agenda_gate import decide
from voice_agenda_handoff import build, check_release, exact_candidate


class VoiceReleaseFreshnessTests(unittest.TestCase):
    def setUp(self):
        self.state = {"call_id": "c", "current": "pending", "guarded_delivery": True,
                      "items": [{"id": "pending", "ready": True, "execution": "pending"},
                                {"id": "outage", "ready": True}]}
        self.event = {"id": "turn-1", "call_id": "c", "kind": "yield", "intent_rev": 7,
                      "item_id": "pending", "safe_to_yield": True, "safe_to_speak": True}
        self.snapshot = {"call_id": "c", "intent_rev": 7, "agenda_rev": 3,
                         "paused": False, "safe_to_speak": True,
                         "item_revs": {"outage": 1, "pending": 8, "unrelated": 1}}
        self.items = {"outage": {"spoken": "For the outage rehearsal, the calendar shows a Friday window."}}
        self.status = {"state": "pending", "label": "The lookup", "evidence_ref": "lookup receipt"}

    def prepare(self, kind="yield", **kwargs):
        event = dict(self.event, kind=kind)
        self.selected, self.plan = decide(self.state, event)
        self.handoff = build(call_id="c", event=event, plan=self.plan, items=self.items,
                             freshness=self.snapshot, **kwargs)
        self.speech = exact_candidate(plan=self.plan, handoff=self.handoff)

    def release(self, candidate=None, latest=None):
        return check_release(plan=self.plan, handoff=self.handoff,
                             candidate=self.speech if candidate is None else candidate,
                             latest=self.snapshot if latest is None else latest)

    def receipt(self, state, kind, eid, **fields):
        return decide(state, {"call_id": "c", "id": eid, "item_id": "outage",
                              "kind": kind, **fields})

    def test_pending_with_ready_rejects_two_permission_tails(self):
        self.prepare(status=self.status, status_item_id="pending")
        self.assertEqual(self.selected["items"][0]["execution"], "pending")
        self.assertEqual(self.selected["delivery"], "selected")
        self.assertEqual(self.speech, "The lookup is still pending. For the outage rehearsal, "
                         "the calendar shows a Friday window.")
        self.assertTrue(self.release()["release"])
        for tail in (" Let me know if you want me to continue.", " Should we move to the next item?"):
            with self.subTest(tail=tail):
                self.assertFalse(self.release(self.speech + tail)["release"])
        self.assertFalse(self.release("The lookup is still pending.")["release"])

    def test_correction_between_selection_and_submit_discards_entire_candidate(self):
        self.prepare(status=self.status, status_item_id="pending")
        self.assertTrue(self.release()["release"])
        for key, rev in (("intent_rev", 8), ("agenda_rev", 4)):
            with self.subTest(key=key):
                result = self.release(latest=dict(self.snapshot, **{key: rev}))
                self.assertFalse(result["release"])
                self.assertEqual(result["replacement"], "")
        for item_id in ("outage", "pending"):
            latest = copy.deepcopy(self.snapshot)
            latest["item_revs"][item_id] += 1
            self.assertEqual(self.release(latest=latest)["replacement"], "")
            self.assertFalse(self.release(latest=latest)["release"])
        # Reclassify from the correction and compose again, not from the old text.
        self.event.update(id="turn-2", kind="next", intent_rev=8)
        self.state = self.selected
        self.snapshot["intent_rev"] = 8
        self.snapshot["item_revs"]["outage"] += 1
        self.items["outage"]["spoken"] = "The corrected calendar puts the rehearsal on Thursday."
        self.prepare(kind="next")
        self.assertTrue(self.release()["release"])
        self.assertNotIn("Friday", self.speech)

    def test_backchannel_and_unrelated_revision_do_not_churn(self):
        self.prepare()
        latest = copy.deepcopy(self.snapshot)
        latest["last_audio_event"] = "uh-huh"
        latest["item_revs"]["unrelated"] += 1
        self.assertTrue(self.release(latest=latest)["release"])

    def test_missing_live_checkpoint_and_unsafe_boundaries_fail_closed(self):
        self.prepare()
        self.assertFalse(check_release(plan=self.plan, handoff=self.handoff,
                                       candidate=self.speech)["release"])
        for latest in ({}, dict(self.snapshot, safe_to_speak=False),
                       dict(self.snapshot, paused=True), dict(self.snapshot, call_id="reconnect")):
            self.assertFalse(self.release(latest=latest)["release"])

    def test_direct_question_and_pause_are_distinct(self):
        self.prepare(kind="question", answer="No. The lookup is still running.",
                     answer_item_ids=("pending",))
        self.assertEqual(self.selected["current"], "pending")
        self.assertEqual(self.handoff["intent"], "answer_only")
        self.assertTrue(self.release()["release"])
        self.assertFalse(self.release(self.speech + " Next: the outage.")["release"])
        self.snapshot["paused"] = True
        self.prepare(kind="pause")
        self.assertEqual(self.selected["current"], "pending")
        self.assertEqual(self.speech, "I’ll pause here.")
        self.assertTrue(self.release()["release"])
        self.assertFalse(self.release(self.speech + " Next: the outage.")["release"])

    def test_matching_observation_only_after_submission(self):
        self.prepare()
        ignored, _ = self.receipt(self.selected, "delivered", "early", observed=True)
        self.assertEqual(ignored["delivery"], "selected")
        submitted, _ = self.receipt(self.selected, "submitted", "submit", submission_id="sid")
        self.assertEqual(submitted["delivery"], "submitted")
        self.assertTrue(submitted["continuation_due"])
        for fields in ({"submission_id": "wrong", "observed": True},
                       {"submission_id": "sid", "observed": False}):
            ignored, _ = self.receipt(submitted, "delivered", "bad", **fields)
            self.assertEqual(ignored["delivery"], "submitted")
        presented, _ = self.receipt(submitted, "delivered", "heard", submission_id="sid", observed=True)
        self.assertEqual(presented["delivery"], "delivered")
        self.assertFalse(presented["continuation_due"])


if __name__ == "__main__":
    unittest.main()
