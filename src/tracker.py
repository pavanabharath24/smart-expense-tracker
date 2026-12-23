from dataclasses import dataclass
from typing import Dict, List


@dataclass
class Expense:
    title: str
    amount: float
    category: str


class ExpenseTracker:
    def __init__(self, monthly_budget: float = 1000.0) -> None:
        if monthly_budget < 0:
            raise ValueError("Budget cannot be negative")
        self.monthly_budget = monthly_budget
        self.expenses: List[Expense] = []

    def add_expense(self, title: str, amount: float, category: str = "General") -> Expense:
        if amount <= 0:
            raise ValueError("Expense amount must be positive")
        item = Expense(title=title, amount=round(amount, 2), category=category)
        self.expenses.append(item)
        return item

    def total_spent(self) -> float:
        return round(sum(e.amount for e in self.expenses), 2)

    def by_category(self) -> Dict[str, float]:
        totals: Dict[str, float] = {}
        for item in self.expenses:
            totals[item.category] = round(totals.get(item.category, 0.0) + item.amount, 2)
        return totals

    def remaining_budget(self) -> float:
        return round(self.monthly_budget - self.total_spent(), 2)
