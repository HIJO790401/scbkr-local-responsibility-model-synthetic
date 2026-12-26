import subprocess
import sys
import unittest
import json
from pathlib import Path
from unittest.mock import patch

import scbkr_api as api

BASE = dict(task_type="caption", workflow="gallery", action="publish",
            resource_kind="poster", tool="proof-viewer", text="Blue Kite proof ready")

# Each row supplies changes, expected reason, expected tool match.
EXAMPLES = [
    ({}, "applicable", True),
    ({"text": "PROOF READY for BLUE KITE"}, "applicable", True),
    ({"task_type": "poster"}, "outside_scope", False),
    ({"workflow": "school"}, "outside_scope", False),
    ({"action": "delete"}, "outside_scope", False),
    ({"resource_kind": "ticket"}, "outside_scope", False),
    ({"text": "blue kite"}, "missing_evidence", False),
    ({"text": "proof ready"}, "missing_evidence", False),
    ({"text": "Blue kite proof is finished"}, "missing_evidence", False),
    ({"text": "Blue Kite proof ready ON HOLD"}, "on_hold", False),
    ({"tool": "bulk-uploader"}, "applicable", False),
    ({"tool": "unlisted"}, "applicable", False),
]


class ContractTests(unittest.TestCase):
    def test_outcomes(self):
        for change, reason, tool in EXAMPLES:
            with self.subTest(change=change):
                result = api.simulate(BASE | change)
                self.assertEqual(result, dict(profile="gallery-proof-v1", mode="simulation",
                    matched=reason == "applicable", reason=reason,
                    tool_would_match=tool, authorized=False, executed=False))

    def test_invalid_inputs(self):
        for change in ({"authorized": "yes"}, {"file": "other"}, {"workflow": ""},
                       {"text": None}, {"tool": []}, {"action": 1}):
            with self.assertRaises(ValueError):
                api.simulate(BASE | change)
        with self.assertRaises(ValueError):
            api.simulate({})

    def test_substitution(self):
        with patch.object(Path, "read_bytes", return_value=b"{}"):
            with self.assertRaises(ValueError):
                api.sample()

    def test_independent_calls(self):
        api.sample()["requires"].clear()
        self.assertEqual(set(api.sample()["dimensions"]), set("SCBKR"))
        self.assertEqual(len(api.sample()["requires"]), 2)

    def test_cli(self):
        output = subprocess.check_output([sys.executable, "-B", str(Path(api.__file__)),
                                          "--tool", "bulk-uploader"])
        self.assertEqual(json.loads(output), api.simulate(BASE | {"tool": "bulk-uploader"}))


if __name__ == "__main__":
    unittest.main()
