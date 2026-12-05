from decimal import Decimal, InvalidOperation, ROUND_HALF_UP


def money(value):
    """Validate and round monetary values."""
    try:
        amount = Decimal(str(value))

        if not amount.is_finite() or amount < 0:
            raise ValueError("Amounts must be non-negative and finite.")

        return amount.quantize(
            Decimal("0.01"), rounding=ROUND_HALF_UP
        )

    except InvalidOperation as exc:
        raise ValueError("Enter a valid dollar amount.") from exc


def allocate_paycheck(paycheck, monthly_bills, weekly_spending, pay_periods=26):
    """Divide a paycheck between bills, checking, and savings."""

    if pay_periods not in (12, 24, 26, 52):
        raise ValueError("Invalid pay frequency.")

    paycheck = money(paycheck)
    monthly_bills = money(monthly_bills)
    weekly_spending = money(weekly_spending)

    bills = money(monthly_bills * 12 / pay_periods)
    checking = money(weekly_spending * 52 / pay_periods)
    savings = paycheck - bills - checking

    return {
        "bills": bills,
        "checking": checking,
        "savings": savings
    }


def add_bill(bills, name, amount):
    """Add a recurring bill to the budget."""
    name = name.strip().lower()

    if not name:
        raise ValueError("Bill name cannot be empty.")

    if name in bills:
        raise ValueError("A bill with this name already exists.")

    amount = money(amount)

    return {**bills, name: str(amount)}


def remove_bill(bills, name):
    """Remove a recurring bill from the budget."""
    name = name.strip().lower()

    if name not in bills:
        raise ValueError("Bill not found.")

    updated_bills = bills.copy()
    del updated_bills[name]

    return updated_bills


def total_bills(bills):
    """Calculate total monthly recurring expenses."""
    return sum(
        (money(amount) for amount in bills.values()),
        Decimal("0.00")
    )


def calculate_savings_goal(current_savings, savings_goal,
                           savings_per_paycheck):
    """Calculate the number of paychecks needed to reach a goal."""

    current_savings = money(current_savings)
    savings_goal = money(savings_goal)
    savings_per_paycheck = money(savings_per_paycheck)

    remaining = savings_goal - current_savings

    if remaining <= 0:
        return 0

    if savings_per_paycheck == 0:
        return None

    paychecks, remainder = divmod(
        remaining, savings_per_paycheck
    )

    if remainder > 0:
        paychecks += 1

    return int(paychecks)
