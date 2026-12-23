"""Run from the top folder: python3 -m unittest discover tests"""
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace as NS
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts" / "chapter-7"))
import bank_change_agent as agent


def call(call_id, name, **args):
    return NS(type="tool_use", id=call_id, name=name, input=args)


class FakeClient:
    """Stands in for the AI service: returns scripted replies and keeps what it was sent."""

    def __init__(self, *replies):
        self.replies, self.requests = list(replies), []
        self.beta = NS(messages=NS(create=self.create))

    def create(self, **request):
        self.requests.append({**request, "messages": list(request["messages"])})
        stop, content = self.replies.pop(0) if len(self.replies) > 1 else self.replies[0]
        return NS(model="answering-model", stop_reason=stop, content=content)


MEMO = ("end_turn", [NS(type="text", text="Summary: hold for review.")])


class Tools(unittest.TestCase):
    def test_payment_comes_with_its_invoice_and_approver(self):
        r = agent.get_payment("P09224")
        self.assertEqual((r["vendor_id"], r["invoice_id"], r["invoice_amount"]), ("V0107", "I09182", 21186.39))
        self.assertEqual(r["approver_id"], "E0172")

    def test_order_shows_everything_billed_against_it(self):
        r = agent.get_order(agent.get_payment("P09224")["po_id"])
        self.assertEqual((r["order_amount"], r["received_value"]), (14550.54, 14550.54))
        self.assertEqual(r["billed_to_date"], round(sum(i["amount"] for i in r["invoices"]), 2))
        self.assertIn("I09182", [i["invoice_id"] for i in r["invoices"]])

    def test_bank_change_is_reported_with_who_made_it(self):
        r = agent.get_bank_changes("V0107")
        self.assertEqual((r["changes"][0]["change_date"], r["changes"][0]["changed_by"]), ("2025-08-18", "E0287"))

    def test_bank_change_lists_what_was_paid_to_the_new_account(self):
        change = agent.get_bank_changes("V0107")["changes"][0]
        self.assertEqual([p["payment_id"] for p in change["paid_to_new_account"]][:2], ["P09224", "P09371"])

    def test_vendor_with_no_bank_change_is_not_an_error(self):
        changed = {c["vendor_id"] for c in agent.DATA["bank_changes"]}
        quiet = next(v["vendor_id"] for v in agent.DATA["vendors"] if v["vendor_id"] not in changed)
        self.assertEqual(agent.get_bank_changes(quiet)["changes"], [])

    def test_payment_without_an_order_says_so(self):
        no_po = next(i["invoice_id"] for i in agent.DATA["invoices"] if not i["po_id"])
        paid = next((p for p in agent.DATA["payments"] if p["invoice_id"] == no_po), None)
        self.assertIsNone(agent.get_payment(paid["payment_id"])["po_id"])
        self.assertIn("no purchase order", agent.evidence_file(paid["payment_id"]))

    def test_full_account_numbers_never_leave_the_tools(self):
        v = next(v for v in agent.DATA["vendors"] if v["vendor_id"] == "V0107")
        out = json.dumps([agent.get_payment("P09224"), agent.get_vendor("V0107"), agent.get_bank_changes("V0107")])
        self.assertNotIn(v["bank_account"], out)
        self.assertIn(v["bank_account"][-4:], out)

    def test_overlap_check_says_yes_without_naming_the_employee(self):
        r = agent.check_account_overlap("V0050")
        self.assertTrue(r["matches_an_employee"])
        self.assertNotRegex(json.dumps(r), r"E\d{4}")
        self.assertFalse(agent.check_account_overlap("V0107")["matches_an_employee"])

    def test_unknown_id_is_an_error_not_an_empty_answer(self):
        for tool in agent.TOOLS.values():
            with self.assertRaises(LookupError):
                tool("X9999")


class Loop(unittest.TestCase):
    def test_runs_the_tool_and_returns_the_memo(self):
        client = FakeClient(("tool_use", [call("a", "get_payment", id="P09224"), call("b", "get_vendor", id="V0107")]), MEMO)
        log = []
        memo = agent.run_agent("P09224", client, log)
        self.assertEqual(memo, "Summary: hold for review.")
        results = client.requests[1]["messages"][-1]["content"]
        self.assertEqual([r["tool_use_id"] for r in results], ["a", "b"])
        self.assertIn("I09182", results[0]["content"])
        self.assertEqual([e["tool"] for e in log if e["event"] == "lookup"], ["get_payment", "get_vendor"])

    def test_bad_requests_go_back_as_errors(self):
        client = FakeClient(("tool_use", [call("a", "release_payment", id="P09224"), call("b", "get_vendor", id="V9"),
                                          call("c", "get_vendor", vendor="V0107")]), MEMO)
        agent.run_agent("P09224", client, [])
        self.assertTrue(all(r["is_error"] for r in client.requests[1]["messages"][-1]["content"]))

    def test_stops_at_the_step_limit_without_a_memo(self):
        client = FakeClient(("tool_use", [call("a", "get_vendor", id="V0107")]))
        with self.assertRaisesRegex(agent.NoMemo, "step limit"):
            agent.run_agent("P09224", client, [], max_steps=3)
        self.assertEqual(len(client.requests), 3)

    def test_an_unfinished_answer_is_not_passed_off_as_a_memo(self):
        for stop in ("max_tokens", "refusal"):
            with self.assertRaisesRegex(agent.NoMemo, stop):
                agent.run_agent("P09224", FakeClient((stop, [NS(type="text", text="Summary: hal")])), [])

    def test_the_log_survives_a_run_that_fails(self):
        client = FakeClient(("tool_use", [call("a", "get_vendor", id="V0107")]))
        log = []
        with self.assertRaises(agent.NoMemo):
            agent.run_agent("P09224", client, log, max_steps=2)
        lookups = [e for e in log if e["event"] == "lookup"]
        self.assertEqual(len(lookups), 2)
        self.assertEqual(lookups[0]["result"]["vendor_id"], "V0107")

    def test_log_is_a_full_audit_trail(self):
        log = []
        agent.run_agent("P09224", FakeClient(("tool_use", [call("a", "get_vendor", id="V0107")]), MEMO), log)
        self.assertEqual([e["event"] for e in log], ["start", "reply", "lookup", "reply", "memo"])
        self.assertEqual((log[0]["payment_id"], log[0]["instruction"]), ("P09224", agent.INSTRUCTION))
        self.assertEqual((log[1]["model"], log[1]["stop_reason"]), ("answering-model", "tool_use"))
        self.assertEqual(log[-1]["text"], "Summary: hold for review.")
        self.assertTrue(all(e["time"] for e in log))

    def test_a_blank_answer_is_not_a_memo(self):
        with self.assertRaisesRegex(agent.NoMemo, "no text"):
            agent.run_agent("P09224", FakeClient(("end_turn", [NS(type="text", text=" ")])), [])


class WithoutAI(unittest.TestCase):
    def test_evidence_file_holds_instruction_and_every_tool_result(self):
        text = agent.evidence_file("P09224")
        self.assertIn(agent.INSTRUCTION, text)
        for name in agent.TOOLS:
            self.assertIn(name, text)


class CommandLine(unittest.TestCase):
    def test_a_second_run_does_not_overwrite_the_first_log(self):
        with tempfile.TemporaryDirectory() as folder:
            first = agent.save_log("P09224", [{"run": 1}], folder)
            second = agent.save_log("P09224", [{"run": 2}], folder)
            self.assertEqual([json.loads(p.read_text())[0]["run"] for p in (first, second)], [1, 2])

    def test_missing_key_gets_a_plain_message(self):
        with mock.patch.dict(sys.modules, anthropic=NS()), mock.patch.dict(os.environ):
            os.environ.pop("ANTHROPIC_API_KEY", None)
            with self.assertRaises(SystemExit) as stopped:
                agent.main(["P09224"])
        self.assertIn("ANTHROPIC_API_KEY", str(stopped.exception))
        self.assertIn("--evidence", str(stopped.exception))


if __name__ == "__main__":
    unittest.main()
