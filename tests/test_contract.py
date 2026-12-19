import unittest
from agenteval.contract import validate_output

class ContractTests(unittest.TestCase):
    def test_valid_output(self):
        value = {"risk":"low","summary":"ok","findings":[],"recommended_tests":["smoke"],"decision":"ready"}
        self.assertEqual(validate_output(value), [])

    def test_missing_evidence_fails(self):
        value = {"risk":"high","summary":"bad","findings":[{"id":"x","severity":"high","evidence":[]}],"recommended_tests":[],"decision":"hold"}
        self.assertTrue(validate_output(value))
