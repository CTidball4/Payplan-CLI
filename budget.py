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