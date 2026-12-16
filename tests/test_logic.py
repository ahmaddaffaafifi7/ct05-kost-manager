import unittest
from datetime import date

from logic import (
    calculate_days_late,
    calculate_late_fee,
    get_payment_status,
    list_unpaid_months,
)

class TestDaysLate(unittest.TestCase):
    """Tests for calculate_days_late()."""

    def test_before_due_date(self):
        """Before the 10th it is 0 and not a negative number."""
        self.assertEqual(calculate_days_late((2026, 12), date(2026, 12, 1)), 0)

    def test_on_due_date(self):
        """Paying on the 10th is still on time."""
        self.assertEqual(calculate_days_late((2026, 12), date(2026, 12, 10)), 0)

    def test_after_due_date(self):
        """The 16th is 6 days after the 10th."""
        self.assertEqual(calculate_days_late((2026, 12), date(2026, 12, 16)), 6)

    def test_different_month(self):
        """November rent checked on 16 December is 36 days late."""
        self.assertEqual(calculate_days_late((2026, 11), date(2026, 12, 16)), 36)


class TestLateFee(unittest.TestCase):
    """Tests for calculate_late_fee(), mostly where one tier ends."""

    def test_grace_period(self):
        """There is no fee up to 3 days late."""
        self.assertEqual(calculate_late_fee(0, 1500000), 0)
        self.assertEqual(calculate_late_fee(3, 1500000), 0)

    def test_one_percent_per_day(self):
        """Day 4 is 4% and day 14 is 14%."""
        self.assertEqual(calculate_late_fee(4, 1500000), 60000)
        self.assertEqual(calculate_late_fee(14, 1500000), 210000)

    def test_maximum_fee(self):
        """The fee stays at 15% no matter how late it gets."""
        self.assertEqual(calculate_late_fee(15, 1500000), 225000)
        self.assertEqual(calculate_late_fee(100, 1500000), 225000)


class TestPaymentStatus(unittest.TestCase):
    """Tests for get_payment_status()."""

    def test_paid(self):
        """No unpaid months means PAID."""
        self.assertEqual(get_payment_status(0, 0), "PAID")

    def test_due(self):
        """Unpaid but not late yet means DUE."""
        self.assertEqual(get_payment_status(1, 0), "DUE")

    def test_late(self):
        """Unpaid and past the due date means LATE."""
        self.assertEqual(get_payment_status(1, 6), "LATE")


class TestUnpaidMonths(unittest.TestCase):
    """Tests for list_unpaid_months()."""

    def test_all_paid(self):
        """The list is empty when every month is paid."""
        result = list_unpaid_months(
            date(2026, 12, 1), [(2026, 12)], date(2026, 12, 16)
        )
        self.assertEqual(result, [])

    def test_oldest_month_first(self):
        """pay_rent() takes the first one, so the order matters."""
        result = list_unpaid_months(
            date(2026, 10, 5), [(2026, 10)], date(2026, 12, 16)
        )
        self.assertEqual(result, [(2026, 11), (2026, 12)])

    def test_new_year(self):
        """After December it goes to January of the next year."""
        result = list_unpaid_months(
            date(2026, 11, 2), [(2026, 11)], date(2027, 1, 5)
        )
        self.assertEqual(result, [(2026, 12), (2027, 1)])


if __name__ == "__main__":
    unittest.main()
