import unittest
from datetime import date
from onboarding import status
D=date.fromisoformat
class TestOnboarding(unittest.TestCase):
    def test_late(self): self.assertEqual(status(D("2026-01-01"),D("2026-01-03"),D("2026-01-04"))["days_late"],2)
    def test_due(self): self.assertEqual(status(D("2026-01-01"),None,D("2026-01-01"))["state"],"open")
    def test_overdue(self): self.assertEqual(status(D("2026-01-01"),None,D("2026-01-03"))["state"],"overdue")
    def test_completed(self): self.assertEqual(status(D("2026-01-03"),D("2026-01-01"),D("2026-01-04"))["state"],"completed_on_time")
    def test_late_state(self): self.assertEqual(status(D("2026-01-01"),D("2026-01-02"),D("2026-01-03"))["state"],"completed_late")
    def test_early(self): self.assertEqual(status(D("2026-01-03"),None,D("2026-01-01"))["days_late"],0)
