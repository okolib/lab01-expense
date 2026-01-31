"""Expense tracker logic per spec.md."""

_expenses: list[dict] = []
_next_id: int = 1


def add_expense(amount: float, category: str, date: str) -> dict:
    """Create a new expense, assign a unique id, store it, and return it."""
    global _next_id
    expense = {
        "id": _next_id,
        "amount": amount,
        "category": category,
        "date": date,
    }
    _next_id += 1
    _expenses.append(expense)
    return expense


def get_expenses_by_category(category: str) -> list[dict]:
    """Return a list of expenses that match the given category."""
    return [e for e in _expenses if e["category"] == category]


def calculate_total() -> float:
    """Return the total sum of all expense amounts."""
    return sum(e["amount"] for e in _expenses)
