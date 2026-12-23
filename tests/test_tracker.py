import pytest
from src.tracker import ExpenseTracker


def test_add_and_total():
    tracker = ExpenseTracker(monthly_budget=500.0)
    tracker.add_expense("Groceries", 120.50, "Food")
    tracker.add_expense("Coffee", 4.50, "Food")
    assert tracker.total_spent() == 125.00
    assert tracker.remaining_budget() == 375.00


def test_category_breakdown():
    tracker = ExpenseTracker()
    tracker.add_expense("Bus Pass", 40.0, "Transport")
    tracker.add_expense("Lunch", 15.0, "Food")
    assert tracker.by_category() == {"Transport": 40.0, "Food": 15.0}


def test_invalid_expense():
    tracker = ExpenseTracker()
    with pytest.raises(ValueError):
        tracker.add_expense("Invalid", -10.0)
