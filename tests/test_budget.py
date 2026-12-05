from decimal import Decimal

import pytest

from budget import (
    money,
    allocate_paycheck,
    add_bill,
    remove_bill,
    total_bills,
    calculate_savings_goal
)


def test_normal_paycheck_allocation():
    result = allocate_paycheck(1950, 650, 100, 26)

    assert result["bills"] == Decimal("300.00")
    assert result["checking"] == Decimal("200.00")
    assert result["savings"] == Decimal("1450.00")


def test_zero_expenses():
    result = allocate_paycheck(1000, 0, 0, 26)

    assert result["bills"] == Decimal("0.00")
    assert result["checking"] == Decimal("0.00")
    assert result["savings"] == Decimal("1000.00")


def test_budget_deficit():
    result = allocate_paycheck(500, 1500, 100, 26)

    assert result["savings"] == Decimal("-392.31")


def test_negative_paycheck():
    with pytest.raises(ValueError):
        allocate_paycheck(-100, 650, 100, 26)


def test_invalid_money_input():
    with pytest.raises(ValueError):
        money("abc")


def test_money_rounding():
    assert money("10.125") == Decimal("10.13")


def test_invalid_pay_frequency():
    with pytest.raises(ValueError):
        allocate_paycheck(1950, 650, 100, 15)


def test_weekly_pay_frequency():
    result = allocate_paycheck(1000, 650, 100, 52)

    assert result["bills"] == Decimal("150.00")
    assert result["checking"] == Decimal("100.00")
    assert result["savings"] == Decimal("750.00")


def test_add_bill():
    bills = add_bill({}, "Car Payment", 400)

    assert bills == {"car payment": "400.00"}


def test_duplicate_bill():
    bills = {"car payment": "400.00"}

    with pytest.raises(ValueError):
        add_bill(bills, "Car Payment", 400)


def test_negative_bill_amount():
    with pytest.raises(ValueError):
        add_bill({}, "Gas", -100)


def test_empty_bill_name():
    with pytest.raises(ValueError):
        add_bill({}, "", 100)


def test_remove_bill():
    bills = {"gas": "180.00", "internet": "60.00"}

    result = remove_bill(bills, "Gas")

    assert result == {"internet": "60.00"}


def test_remove_nonexistent_bill():
    with pytest.raises(ValueError):
        remove_bill({}, "Gas")


def test_total_bills():
    bills = {
        "car payment": "400.00",
        "gas": "180.00",
        "internet": "60.00"
    }

    assert total_bills(bills) == Decimal("640.00")


def test_empty_bill_total():
    assert total_bills({}) == Decimal("0.00")


def test_savings_goal_projection():
    result = calculate_savings_goal(3000, 20000, 1450)

    assert result == 12


def test_savings_goal_exact_paychecks():
    assert calculate_savings_goal(0, 1000, 250) == 4


def test_savings_goal_already_reached():
    assert calculate_savings_goal(3000, 2000, 100) == 0


def test_no_available_savings():
    assert calculate_savings_goal(3000, 20000, 0) is None
