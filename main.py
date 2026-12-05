from budget import allocate_paycheck, money
from storage import load_settings, save_settings


def display_menu():
    """Display the main application menu."""
    print("\n================================")
    print("            PAYPLAN")
    print("================================")
    print("1. Allocate paycheck")
    print("2. Exit")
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