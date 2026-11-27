"""
Multi-Currency Travel Budget Analysis

Converts travel expenses into a selected base currency using user-supplied
exchange rates, adds conversion fees, compares spending with a budget, and
identifies the largest expense category.
"""


def read_positive_number(prompt, allow_zero=False):
    """Read a valid positive or non-negative number."""
    while True:
        try:
            value = float(input(prompt))
            if value < 0 or (not allow_zero and value == 0):
                print("Please enter a {} number.".format(
                    "non-negative" if allow_zero else "positive"
                ))
            else:
                return value
        except ValueError:
            print("Invalid input. Enter a numeric value.")


def read_positive_integer(prompt):
    """Read a positive whole number."""
    while True:
        try:
            value = int(input(prompt))
            if value > 0:
                return value
            print("Please enter a positive whole number.")
        except ValueError:
            print("Invalid input. Enter a whole number.")


def calculate_expense(amount, exchange_rate, fee_percent):
    """
    Convert one expense to the base currency and add its conversion fee.

    exchange_rate means base-currency units for one unit of the
    expense currency.
    """
    converted_amount = amount * exchange_rate
    conversion_fee = converted_amount * fee_percent / 100
    total_amount = converted_amount + conversion_fee
    return converted_amount, conversion_fee, total_amount


def analyse_budget(expenses, budget):
    """Summarise expenses and compare total spending with the budget."""
    category_totals = {}
    total_spending = 0.0

    for expense in expenses:
        category = expense["category"]
        total = expense["total"]
        category_totals[category] = category_totals.get(category, 0.0) + total
        total_spending += total

    largest_category = max(category_totals, key=category_totals.get)
    balance = budget - total_spending

    return total_spending, category_totals, largest_category, balance


def main():
    print("=" * 58)
    print("       MULTI-CURRENCY TRAVEL BUDGET ANALYSIS")
    print("=" * 58)

    base_currency = input(
        "Enter base currency code (for example, INR): "
    ).strip().upper()

    while not base_currency:
        print("Currency code cannot be empty.")
        base_currency = input("Enter base currency code: ").strip().upper()

    budget = read_positive_number(
        "Enter total travel budget in {}: ".format(base_currency),
        allow_zero=True
    )
    fee_percent = read_positive_number(
        "Enter currency conversion fee percentage: ",
        allow_zero=True
    )
    count = read_positive_integer("Enter number of expense entries: ")

    expenses = []

    for index in range(count):
        print("\nExpense", index + 1)
        category = input("Enter expense category: ").strip()

        while not category:
