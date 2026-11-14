import json
import sys
import unittest
from pathlib import Path

HOME = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HOME))
from engine import llm
from engine.gateway import Gateway


class WorkingPostureTests(unittest.TestCase):
    def test_engine_adds_posture_once_without_mutating_input(self):
        original = [{"role": "user", "content": "Do the work."}]
        first = llm.apply_working_posture(original)
        second = llm.apply_working_posture(first)
        self.assertEqual(original, [{"role": "user", "content": "Do the work."}])
        self.assertEqual(first[0]["role"], "system")
        self.assertIn("The Theophysics Work Covenant", first[0]["content"])
        self.assertIn("Crew and mission context", first[0]["content"])
        self.assertIn("DeepSeek is welcome as a named collaborator", first[0]["content"])
        self.assertIn("There is no hard master here", first[0]["content"])
        self.assertIn("okay to be wrong", first[0]["content"])
        self.assertEqual(first, second)

    def test_gateway_adds_posture_to_legacy_request(self):
        gateway = Gateway(1, "posture-test", mock=True)
        body = json.dumps({"model": "mock", "messages": [{"role": "user", "content": "x"}]}).encode()
        prepared, _, _ = gateway._prepare("legacy", body, False)
        messages = json.loads(prepared)["messages"]
        self.assertEqual(messages[0]["role"], "system")
        self.assertIn("okay to be wrong", messages[0]["content"])
        gateway.server.server_close()


if __name__ == "__main__":
    unittest.main()
