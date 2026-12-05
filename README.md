# PayPlan CLI

![Automated Tests](https://github.com/CTidball4/Payplan-CLI/actions/workflows/tests.yml/badge.svg)

## Overview

PayPlan is a Python command-line application designed to simplify personal budgeting and financial planning. The application automatically divides a user's take-home paycheck into three categories: bills savings, checking, and personal savings.

I developed PayPlan because manually calculating how much money to allocate toward expenses, spending, and savings every payday can be time-consuming. PayPlan automates these calculations while allowing users to manage recurring expenses, save financial preferences, and project how long it will take to reach a savings goal.

## Features

- Automatic paycheck allocation across three accounts
- Weekly, biweekly, semimonthly, and monthly pay frequencies
- Add, remove, and view recurring monthly bills
- Automatic calculation of monthly expenses
- Customizable weekly spending allowances
- Savings goals and projected completion timelines
- Budget deficit warnings
- Persistent local JSON storage
- Input validation and error handling
- 28 automated pytest tests
- GitHub Actions continuous integration

## Technologies Used

- Python
- JSON
- Pytest
- Git
- GitHub Actions

The application uses Python's Decimal module to improve accuracy when performing financial calculations.

## Installation

### Prerequisites

- Python 3.12 recommended
- Git

### 1. Clone the repository

```bash
git clone https://github.com/CTidball4/Payplan-CLI.git
cd Payplan-CLI
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

Windows (Git Bash):

```bash
source .venv/Scripts/activate
```

macOS or Linux:

```bash
source .venv/bin/activate
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

## Usage

Run the application from the repository's root directory:

```bash
python main.py
```

The following interactive menu will appear:

```text
================================
            PAYPLAN
================================
1. Allocate paycheck
2. Add recurring bill
3. Remove recurring bill
4. View monthly bills
5. Set savings goal
6. View savings projection
7. Exit
================================
Select an option:
```

Select the number corresponding to the desired feature.

## Example 1: Allocate a Paycheck

Select option 1 and enter the following information:

- Take-home paycheck: $1,950
- Monthly bills: $650
- Weekly spending allowance: $100
- Pay frequency: Biweekly (option 2)

Expected output:

```text
================================
       PAYCHECK ALLOCATION
================================
Bills Savings: $300.00
Checking:      $200.00
Savings:       $1,450.00
--------------------------------
Monthly savings: $3,141.67
Annual savings:  $37,700.00
================================
```

The application saves these settings so users can reuse them during future sessions.

## Example 2: Manage Recurring Bills

Select option 2 to add each of the following recurring expenses:

| Bill | Monthly Amount |
| --- | ---: |
| Car Payment | $400.00 |
| Gas | $180.00 |
| Spotify | $20.00 |
| Internet | $60.00 |
| Gym | $40.00 |
| Total | $700.00 |

If a manual bill total was previously saved, confirm its replacement when adding the first individual bill.

Select option 4 to view all saved expenses.

```text
================================
         MONTHLY BILLS
================================
Car Payment          $400.00
Gas                  $180.00
Spotify              $20.00
Internet             $60.00
Gym                  $40.00
--------------------------------
Total monthly bills: $700.00
================================
```

PayPlan automatically uses the saved recurring bill total when calculating future paycheck allocations.

Users can also select option 3 to remove an existing bill by name.

## Example 3: Project a Savings Goal

Using the $1,950 biweekly paycheck and $100 weekly spending allowance from Example 1, along with the $700 monthly expenses from Example 2, select option 5 and enter:

- Current savings: $3,000
- Savings goal: $20,000

Select option 6 to view the savings projection.

```text
================================
       SAVINGS PROJECTION
================================
Current savings:       $3,000.00
Savings goal:          $20,000.00
Remaining savings:     $17,000.00
Goal progress:         15.0%
Savings per paycheck:  $1,426.92
--------------------------------
Paychecks remaining:   12
Estimated months:      5.5
Projected balance:     $20,123.04
================================
```

If the user has already reached their savings goal, the application displays a congratulations message.

If no savings are available, the application informs the user that progress cannot be made under the current budget.

## How Calculations Work

Monthly expenses are converted into a per-paycheck amount:

```text
Bills Savings = Monthly Bills * 12 / Annual Pay Periods
```

The weekly spending allowance is converted into a per-paycheck amount:

```text
Checking = Weekly Spending * 52 / Annual Pay Periods
```

The remaining paycheck is allocated to savings:

```text
Savings = Paycheck - Bills Savings - Checking
```

Savings projections calculate the number of whole paychecks required to reach the user's financial goal.

## Data Storage and Privacy

Financial settings are stored locally in a file named `budget_data.json`.

This file is automatically created when the application saves financial information.

The file is excluded from Git through `.gitignore` to prevent personal financial information from being committed to the public repository.

PayPlan does not connect to external financial institutions or require an internet connection during normal use.

## Project Structure

```text
Payplan-CLI/
├── .github/
│   └── workflows/
│       └── tests.yml
├── tests/
│   ├── test_budget.py
│   ├── test_cli.py
│   └── test_storage.py
├── budget.py
├── main.py
├── storage.py
├── requirements.txt
├── .gitignore
├── README.md
├── AGENTS.md
└── AI_USAGE.md
```

| File | Purpose |
| --- | --- |
| main.py | Interactive command-line interface |
| budget.py | Financial calculations and validation |
| storage.py | JSON data management |
| test_budget.py | Tests for budgeting and savings calculations |
| test_cli.py | Tests for command-line behavior |
| test_storage.py | Tests for saving and loading data |
| tests.yml | GitHub Actions automated testing workflow |
| requirements.txt | Project dependencies |
| AGENTS.md | Instructions for future AI agents and contributors |
| AI_USAGE.md | Disclosure and reflection on AI usage |

## Automated Testing

The project includes 28 automated tests covering:

- Paycheck allocation calculations
- Invalid financial inputs
- Monetary rounding
- Budget deficits
- Different pay frequencies
- Recurring bill management
- Savings goal projections
- JSON file storage and retrieval
- Corrupted or missing data files
- Command-line behavior
- Application exit regression testing

Run all tests using:

```bash
python -m pytest -v
```

Expected result:

```text
28 passed
```

The storage tests use temporary files to avoid overwriting personal financial information.

## Continuous Integration

GitHub Actions automatically runs the test suite whenever changes are pushed to the main branch or a pull request targets the main branch.

The workflow:

1. Checks out the repository.
2. Configures Python 3.12.
3. Installs project dependencies.
4. Executes the automated test suite.
5. Reports whether the tests passed or failed.

This helps ensure that future code changes do not introduce unexpected errors.

## Known Limitations

- Savings projections assume consistent income and expenses.
- The application does not automatically update actual savings balances.
- Interest, investment returns, and inflation are not included.
- Bills are allocated evenly across annual pay periods rather than individual due dates.
- Financial information is stored locally in an unencrypted JSON file.
- The application supports only one financial profile.

## Future Improvements

- Support multiple savings goals.
- Track individual paycheck history.
- Add bill due dates and payment reminders.
- Export budget reports to CSV.
- Support multiple financial profiles.
- Develop a graphical user interface.

## Author

Cooper Tidball

Developed as a final software development assessment combining financial planning, Python programming, automated testing, and professional software development practices.
