import unittest
from sc_nth_prime import determine
from sc_nth_prime.core import MAX_RANK
from references.verify_rank import verify


class IntegrationTests(unittest.TestCase):
    def test_contracts(self):
        for n, p in [(1, 2), (10, 29), (100, 541), (1000, 7919), (123456789, 2543568463)]:
            proposal = determine(n, "L1")
            self.assertEqual(proposal.status, "approximate")
            self.assertIsNone(proposal.prime)
            self.assertGreaterEqual(proposal.coordinate, 2)
            partial = determine(n, "L2")
            self.assertIn(partial.status, ("exact", "unresolved"))
            if partial.status == "exact":
                self.assertEqual(partial.prime, p)
            else:
                self.assertIsNone(partial.prime)
            for profile in ("stable", "bidirectional_split"):
                self.assertEqual(determine(n, "L3", profile).prime, p)
            proof = determine(n, "L4")
            self.assertEqual(proof.prime, p)
            self.assertTrue(proof.evidence["valid"])
            self.assertFalse(proof.evidence["formal_certificate"])
            self.assertTrue(verify(n, p)["verified"])

    def test_invalid(self):
        for n in (0, -1, True, 1.5, MAX_RANK + 1):
            for level in ("L1", "L2", "L3", "L4"):
                with self.assertRaises(ValueError):
                    determine(n, level)
        with self.assertRaises(ValueError):
            determine(100, "L5")
        with self.assertRaises(ValueError):
            determine(100, "L3", "v25")

    def test_wrong_rank(self):
        self.assertFalse(verify(100, 547)["verified"])
        self.assertFalse(verify(100, 540)["verified"])

if __name__ == "__main__":
    unittest.main()
