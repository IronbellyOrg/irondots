import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from agenda_gate import decide

class AgendaGateTests(unittest.TestCase):
    def setUp(self):
        self.s = {"call_id":"call-a","current":"invoice","items":[
            {"id":"invoice","ready":True,"execution":"unpaid"},
            {"id":"email","ready":False,"execution":"pending"},
            {"id":"release","ready":True},{"id":"staffing","ready":True}]}

    def send(self, kind, eid, **fields):
        self.s, plan = decide(self.s, {"call_id":"call-a","id":eid,"kind":kind, **fields})
        return plan

    def test_invoice_answer_advances_past_independent_email(self):
        self.assertEqual(self.send("answer","a",item_id="invoice"),{"action":"advance","item_id":"release"})
        self.assertEqual(self.s["items"][0]["execution"],"unpaid")
        self.assertEqual(self.send("background","b",item_id="email")["item_id"],"release")
        self.assertEqual(self.send("answer","c",item_id="release")["item_id"],"staffing")

    def test_duplicate_and_stale_answer_do_not_advance(self):
        self.send("answer","a",item_id="invoice")
        self.assertEqual(self.send("answer","a",item_id="invoice")["action"],"ignore_replay")
        self.assertEqual(self.send("answer","copied",item_id="invoice")["action"],"hold_answer_mismatch")
        self.assertEqual(self.s["current"],"release")

    def test_question_does_not_mark_or_move(self):
        self.assertEqual(self.send("question","q"),{"action":"answer_only"})
        self.assertEqual(self.s["current"],"invoice")
        self.assertEqual(self.s["discussed"],[])

    def test_completion_uses_actual_receipt_then_resumes(self):
        self.send("answer","a",item_id="invoice")
        for change in ("closed","progress","status","decision"):
            ref = "receipt-" + change
            u=self.send("update",ref,item_id="email",change=change,verified=True,evidence_ref=ref)
            self.assertEqual(u["resume_item_id"],"release")
            self.assertEqual(self.send("update_handled","ack-"+ref,key=["email",change,ref])["item_id"],"release")
        self.assertEqual(self.s["discussed"],["invoice"])

    def test_no_revisit_for_nonchange_or_unverified_receipt(self):
        self.assertEqual(self.send("update","u",item_id="invoice",change="unchanged")["action"],"preserve_current")
        self.assertEqual(self.send("update","v",item_id="email",change="closed")["action"],"hold_unverified_update")

    def test_pause_resume_and_call_identity(self):
        self.send("pause","p")
        self.assertEqual(self.send("answer","a",item_id="invoice")["action"],"paused")
        self.assertEqual(self.send("resume","r")["item_id"],"invoice")
        changed,plan=decide(self.s,{"call_id":"different","id":"x","kind":"answer","item_id":"invoice"})
        self.assertEqual(plan["action"],"hold_identity")
        self.assertEqual(changed,self.s)

    def test_explicit_reopen_only_and_no_ready_item(self):
        self.s["items"]=self.s["items"][:2]
        self.assertEqual(self.send("answer","a",item_id="invoice")["action"],"no_ready_item")
        self.assertEqual(self.send("reopen","r",item_id="invoice")["item_id"],"invoice")

    def test_selected_is_not_delivered_and_interruption_preserves_due(self):
        self.send("answer","a",item_id="invoice")
        self.assertTrue(self.s["continuation_due"])
        self.assertEqual(self.s["delivery"],"selected")
        self.assertEqual(self.send("delivered","d",item_id="release")["action"],"hold_unverified_delivery")
        self.send("interrupted","i",item_id="release")
        self.assertTrue(self.s["continuation_due"])
        self.assertEqual(self.send("next","n")["item_id"],"release")
        self.send("delivered","obs",item_id="release",observed=True)
        self.assertFalse(self.s["continuation_due"])
        self.assertEqual(self.s["discussed"],["invoice"])

    def test_duplicate_late_receipt_does_not_interrupt(self):
        self.send("answer","a",item_id="invoice")
        kw={"item_id":"email","change":"closed","verified":True,"evidence_ref":"sent"}
        self.assertEqual(self.send("update","u",**kw)["action"],"offer_update_at_safe_boundary")
        self.send("update_handled","h",key=["email","closed","sent"])
        self.assertEqual(self.send("update","dupe",**kw)["action"],"preserve_current")
        self.assertEqual(self.s["current"],"release")

    def test_cause_question_and_separate_next_request(self):
        self.send("answer","a",item_id="invoice")
        self.assertEqual(self.send("question","why")["action"],"answer_only")
        self.assertTrue(self.s["continuation_due"])
        self.assertEqual(self.send("next","next")["item_id"],"release")

    def test_next_skips_delivered_unanswered_item_without_answer(self):
        self.send("answer","a",item_id="invoice")
        self.send("delivered","seen",item_id="release",observed=True)
        self.assertEqual(self.send("next","n")["item_id"],"staffing")
        self.assertEqual(self.s["discussed"],["invoice"])
        self.assertEqual(self.s["skipped"],["release"])

    def test_yield_without_an_answer_or_decision(self):
        self.s["items"][0]["next_step"] = "follow up only if needed"
        self.assertEqual(self.send("yield","y",item_id="invoice",safe_to_yield=True)["item_id"],"release")
        self.assertEqual(self.s["discussed"],[])
        self.assertEqual(self.s["skipped"],["invoice"])
        self.assertEqual(self.s["items"][0]["execution"],"unpaid")
        self.assertEqual(self.s["items"][0]["next_step"],"follow up only if needed")

    def test_deferred_work_can_yield_for_any_reason(self):
        for reason in (None,"research","delegated","parked","novel reason"):
            with self.subTest(reason=reason):
                self.setUp()
                self.s["items"][0]["execution"]="waiting"
                self.assertEqual(self.send("yield","y",item_id="invoice",safe_to_yield=True,reason=reason)["item_id"],"release")
                self.assertEqual(self.s["items"][0]["execution"],"waiting")

    def test_active_discussion_does_not_yield(self):
        self.assertEqual(self.send("yield","y",item_id="invoice",safe_to_yield=False)["item_id"],"invoice")
        self.assertEqual(self.s["skipped"],[])

if __name__=="__main__":
    unittest.main()
