# Expense Tracker Specification
## Data Structure
An Expense is represented as a dictionary with the following fields:
- id: integer (unique identifier)
- amount: float
- category: string
- date: string (YYYY-MM-DD)
All expenses are stored internally in a list.
## Functions
### add_expense(amount, category, date)
- Creates a new expense dictionary
- Assigns a unique id
- Stores the expense internally
- Returns the created expense
### get_expenses_by_category(category)
- Returns a list of expenses that match the given category
### calculate_total()
- Returns the total sum of all expense amounts