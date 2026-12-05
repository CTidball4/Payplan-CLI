from budget import allocate_paycheck


def display_menu():
    """Display the main application menu."""
    print("\n================================")
    print("            PAYPLAN")
    print("================================")
    print("1. Allocate paycheck")
    print("2. Exit")
    print("================================")


def paycheck_menu():
    """Collect user inputs and display paycheck allocations."""
    try:
        paycheck = input("Enter your take-home paycheck: $")
        monthly_bills = input("Enter your total monthly bills: $")
        weekly_spending = input("Enter your weekly spending allowance: $")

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

        choice = input("Enter your choice: ")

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

    except ValueError as error:
        print(f"\nError: {error}")


def main():
    """Run the PayPlan application."""
    while True:
        display_menu()
        choice = input("Select an option: ")

        if choice == "1":
            paycheck_menu()

        elif choice == "2":
            print("Thank you for using PayPlan!")
            break

        else:
            print("Invalid option. Please try again.")


if __name__ == "__main__":
    main()