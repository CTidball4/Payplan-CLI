from budget import (
    allocate_paycheck,
    money,
    add_bill,
    remove_bill,
    total_bills,
    calculate_savings_goal
)
from storage import load_settings, save_settings




def display_menu():
    """Display the main application menu."""
    print("\n================================")
    print("            PAYPLAN")
    print("================================")
    print("1. Allocate paycheck")
    print("2. Add recurring bill")
    print("3. Remove recurring bill")
    print("4. View monthly bills")
    print("5. Set savings goal")
    print("6. View savings projection")
    print("7. Exit")
    print("================================")





def paycheck_menu():
    """Collect inputs, calculate allocations, and save settings."""
    try:
        settings = load_settings()

        print("\nPress Enter to reuse your saved values.")

        paycheck = money(
            input(f"Take-home paycheck [${settings['paycheck']}]: $")
            .strip() or settings["paycheck"]
        )

        if settings["recurring_bills"]:
            monthly_bills = total_bills(settings["recurring_bills"])
            print(f"Saved monthly bills: ${monthly_bills:,.2f}")
        else:
            monthly_bills = money(
                input(f"Monthly bills [${settings['monthly_bills']}]: $")
                .strip() or settings["monthly_bills"]
            )

        weekly_spending = money(
            input(f"Weekly spending [${settings['weekly_spending']}]: $")
            .strip() or settings["weekly_spending"]
        )

        print("\nSelect your pay frequency:")
        print("1. Weekly")
        print("2. Biweekly")
        print("3. Semimonthly")
        print("4. Monthly")

        frequencies = {
            "1": 52,
            "2": 26,
            "3": 24,
            "4": 12
        }

        default_choice = next(
            (key for key, value in frequencies.items()
             if value == settings["pay_periods"]),
            "2"
        )

        choice = (
            input(f"Enter your choice [{default_choice}]: ")
            .strip() or default_choice
        )

        if choice not in frequencies:
            print("Invalid pay frequency.")
            return

        pay_periods = frequencies[choice]

        result = allocate_paycheck(
            paycheck,
            monthly_bills,
            weekly_spending,
            pay_periods
        )

        settings.update({
            "paycheck": str(paycheck),
            "monthly_bills": str(monthly_bills),
            "weekly_spending": str(weekly_spending),
            "pay_periods": pay_periods
        })

        save_settings(settings)

        print("\n================================")
        print("       PAYCHECK ALLOCATION")
        print("================================")
        print(f"Bills Savings: ${result['bills']:,.2f}")
        print(f"Checking:      ${result['checking']:,.2f}")

        if result["savings"] < 0:
            print("Savings:       $0.00")
            print(f"Budget deficit: ${abs(result['savings']):,.2f}")
            print("WARNING: Expenses exceed income.")
        else:
            print(f"Savings:       ${result['savings']:,.2f}")

            annual_savings = result["savings"] * pay_periods
            monthly_savings = annual_savings / 12

            print("--------------------------------")
            print(f"Monthly savings: ${monthly_savings:,.2f}")
            print(f"Annual savings:  ${annual_savings:,.2f}")

        print("================================")
        print("Budget settings saved successfully.")

    except (ValueError, OSError) as error:
        print(f"\nError: {error}")



def add_bill_menu():
    """Collect and save a new recurring bill."""
    try:
        settings = load_settings()

        name = input("Enter bill name: ")
        amount = input("Enter monthly bill amount: $")

        bills = add_bill(
            settings["recurring_bills"],
            name,
            amount
        )

        if not settings["recurring_bills"] and money(
            settings["monthly_bills"]
        ) > 0:
            print("This replaces your previous manual bill total.")
            confirm = input("Continue? (y/n): ").strip().lower()

            if confirm != "y":
                print("Cancelled.")
                return

        settings["recurring_bills"] = bills
        settings["monthly_bills"] = str(total_bills(bills))

        save_settings(settings)

        print(f"\n{name.strip().title()} added successfully.")
        print(f"Total monthly bills: ${total_bills(bills):,.2f}")

    except (ValueError, OSError) as error:
        print(f"\nError: {error}")


def remove_bill_menu():
    """Remove a saved recurring bill."""
    try:
        settings = load_settings()

        name = input("Enter the bill name to remove: ")

        bills = remove_bill(
            settings["recurring_bills"],
            name
        )

        settings["recurring_bills"] = bills
        settings["monthly_bills"] = str(total_bills(bills))

        save_settings(settings)

        print(f"\n{name.strip().title()} removed successfully.")
        print(f"Total monthly bills: ${total_bills(bills):,.2f}")

    except (ValueError, OSError) as error:
        print(f"\nError: {error}")


def view_bills_menu():
    """Display all saved recurring bills."""
    try:
        settings = load_settings()
        bills = settings["recurring_bills"]

        print("\n================================")
        print("         MONTHLY BILLS")
        print("================================")

        if not bills:
            print("No individual recurring bills saved.")
            print(
                f"Manual bill total: "
                f"${money(settings['monthly_bills']):,.2f}"
            )
            return

        for name, amount in bills.items():
            print(f"{name.title():<20} ${money(amount):,.2f}")

        print("--------------------------------")
        print(f"Total monthly bills: ${total_bills(bills):,.2f}")
        print("================================")

    except (ValueError, OSError) as error:
        print(f"\nError: {error}")


def set_savings_goal_menu():
    """Collect and save the user's savings goal."""
    try:
        settings = load_settings()

        current = money(
            input(
                f"Current savings [${settings['current_savings']}]: $"
            ).strip() or settings["current_savings"]
        )

        goal = money(
            input(
                f"Savings goal [${settings['savings_goal']}]: $"
            ).strip() or settings["savings_goal"]
        )

        if goal == 0:
            raise ValueError("Savings goal must be greater than zero.")

        settings["current_savings"] = str(current)
        settings["savings_goal"] = str(goal)

        save_settings(settings)

        print("\nSavings goal saved successfully!")
        print(f"Current savings: ${current:,.2f}")
        print(f"Savings goal:    ${goal:,.2f}")

    except (ValueError, OSError) as error:
        print(f"\nError: {error}")


def savings_projection_menu():
    """Display the user's projected savings timeline."""
    try:
        settings = load_settings()

        current = money(settings["current_savings"])
        goal = money(settings["savings_goal"])

        if goal == 0:
            print("\nPlease set a savings goal first.")
            return

        if settings["recurring_bills"]:
            monthly_bills = total_bills(
                settings["recurring_bills"]
            )
        else:
            monthly_bills = money(settings["monthly_bills"])

        result = allocate_paycheck(
            settings["paycheck"],
            monthly_bills,
            settings["weekly_spending"],
            settings["pay_periods"]
        )

        savings = max(money(0), result["savings"])

        paychecks = calculate_savings_goal(
            current, goal, savings
        )

        remaining = max(money(0), goal - current)
        progress = min(100, current / goal * 100)

        print("\n================================")
        print("       SAVINGS PROJECTION")
        print("================================")
        print(f"Current savings:       ${current:,.2f}")
        print(f"Savings goal:          ${goal:,.2f}")
        print(f"Remaining savings:     ${remaining:,.2f}")
        print(f"Goal progress:         {progress:.1f}%")
        print(f"Savings per paycheck:  ${savings:,.2f}")

        if paychecks == 0:
            print("\nCongratulations! Goal reached!")

        elif paychecks is None:
            print("\nNo available savings per paycheck.")
            print("Update your paycheck allocation to make progress.")

        else:
            months = paychecks * 12 / settings["pay_periods"]
            projected_balance = current + savings * paychecks

            print("--------------------------------")
            print(f"Paychecks remaining:   {paychecks}")
            print(f"Estimated months:      {months:.1f}")
            print(f"Projected balance:     ${projected_balance:,.2f}")

        print("================================")

    except (ValueError, OSError) as error:
        print(f"\nError: {error}")




def main():
    """Run the PayPlan application."""
    while True:
        display_menu()
        choice = input("Select an option: ")

        if choice == "1":
            paycheck_menu()

        elif choice == "2":
            add_bill_menu()

        elif choice == "3":
            remove_bill_menu()

        elif choice == "4":
            view_bills_menu()

        elif choice == "5":
            set_savings_goal_menu()

        elif choice == "6":
            savings_projection_menu()

        elif choice == "7":
            print("Thank you for using PayPlan!")
            break

        else:
            print("Invalid option. Please try again.")


if __name__ == "__main__":
    main()