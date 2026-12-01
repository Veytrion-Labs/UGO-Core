import unittest
from ugo_core import Action, Plan, Engine, MemoryAdapter

class EngineTests(unittest.TestCase):
    def setUp(self):
        self.adapter = MemoryAdapter()
        self.engine = Engine(self.adapter)
    def test_denied_mutation(self):
        self.assertEqual(self.engine.execute(Plan(Action.SET, "demo", "value")).status, "denied")
        self.assertEqual(self.adapter.values, {})
    def test_approved_write(self):
        self.assertEqual(self.engine.execute(Plan(Action.SET, "demo", "value"), approved=True).status, "success")
        self.assertEqual(self.engine.execute(Plan(Action.READ, "demo")).value, "value")
    def test_unknown_action(self):
        self.assertEqual(self.engine.execute(Plan("exec", "demo"), approved=True).status, "denied")
    def test_invalid_input(self):
        self.assertEqual(self.engine.execute(Plan(Action.SET, "", "value"), approved=True).status, "denied")
    def test_verification_failure(self):
        class Broken(MemoryAdapter):
            def write(self, key, value): pass
        self.assertEqual(Engine(Broken()).execute(Plan(Action.SET,"a","b"), approved=True).status,"verification_failed")
    def test_truthy_not_authorization(self):
        self.assertEqual(self.engine.execute(Plan(Action.SET,"a","b"), approved=1).status,"denied")
