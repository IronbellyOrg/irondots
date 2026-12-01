import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from agenda_gate import decide
from voice_agenda_handoff import build, check_release, exact_candidate


class CombinedVoiceAgendaTests(unittest.TestCase):
    def setUp(self):
        self.state = {"call_id":"live-replay","current":"meeting","items":[
            {"id":"meeting","ready":True,"execution":"pending"}, {"id":"atlas","ready":True}]}
        self.event = {"call_id":"live-replay","id":"that-fine","kind":"yield",
                      "item_id":"meeting","safe_to_yield":True,"safe_to_speak":True}
        self.items = {"atlas":{"spoken":"For Project Atlas, the producer owns the player walkthroughs."}}
        self.status = {"state":"pending","label":"Morgan’s DM","evidence_ref":"request receipt"}

    def prepare(self, **updates):
        event = {**self.event, **updates}
        state, plan = decide(self.state, event)
        handoff = build(call_id="live-replay",event=event,plan=plan,items=self.items,
                        background="pending",answer="The invite was sent at noon.")
        return state, plan, handoff

    def test_actual_failure_rejected_and_exact_next_released(self):
        state,plan,handoff=self.prepare()
        self.assertEqual(state["items"][0]["execution"],"pending")
        self.assertFalse(handoff["observed_delivery"])
        failed = "Tell me if you want to switch topics while that runs."
        self.assertFalse(check_release(plan=plan,handoff=handoff,candidate=failed,status=self.status)["release"])
        speech=exact_candidate(plan=plan,handoff=handoff,status=self.status)
        self.assertIn("Next: For Project Atlas",speech)
        self.assertTrue(check_release(plan=plan,handoff=handoff,candidate=speech,status=self.status)["release"])
        self.assertFalse(check_release(plan=plan,handoff=handoff,candidate=speech+" Shall I?",status=self.status)["release"])

    def test_unsafe_or_missing_reviewed_item_emits_no_agenda_speech(self):
        _,plan,handoff=self.prepare(safe_to_speak=False)
        self.assertFalse(check_release(plan=plan,handoff=handoff,candidate=self.items["atlas"]["spoken"])["release"])
        self.items={}
        _,plan,handoff=self.prepare()
        self.assertTrue(handoff["continuation_due"])
        self.assertEqual(exact_candidate(plan=plan,handoff=handoff),"")

    def test_direct_question_answer_only(self):
        state,plan,handoff=self.prepare(kind="question")
        exact=exact_candidate(plan=plan,handoff=handoff)
        self.assertEqual(state["current"],"meeting")
        self.assertEqual(exact,"The invite was sent at noon.")
        self.assertFalse(check_release(plan=plan,handoff=handoff,candidate=exact+" Next: Project Atlas.")["release"])


if __name__=="__main__":
    unittest.main()
