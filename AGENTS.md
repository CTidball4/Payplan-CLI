# AGENTS.md

## Project Overview

PayPlan is a Python command-line application that helps users allocate paychecks, manage recurring expenses, and calculate savings goal projections. Financial settings are stored locally in a JSON file.

The goal of this project is to provide a simple, reliable, and easy-to-use personal budgeting tool.

## Environment Setup

Python 3.12 is recommended.

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the virtual environment on Windows using Git Bash:

```bash
source .venv/Scripts/activate
```

On macOS or Linux:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## Running the Application

Run the following command from the repository root:

```bash
python main.py
```

## Running Tests

Run the complete automated test suite using:

```bash
python -m pytest -v
```

The project currently contains 28 automated tests.

All existing tests must pass before changes are committed. New functionality should include corresponding automated tests.

## Project Structure

- main.py: Contains the interactive command-line interface and menu functions.
- budget.py: Contains financial calculations, input validation, recurring bill management, and savings projections.
- storage.py: Handles loading and saving financial settings using JSON.
- tests/test_budget.py: Tests financial calculations and core business logic.
- tests/test_storage.py: Tests JSON storage and error handling.
- tests/test_cli.py: Tests command-line behavior.
- .github/workflows/tests.yml: Runs automated tests through GitHub Actions.
- requirements.txt: Lists external Python dependencies.
- README.md: Provides installation, usage, and project documentation.
- AI_USAGE.md: Documents how AI was used during development.
- budget_data.json: Contains private local financial settings and must not be committed.

## Coding Conventions

- Follow Python PEP 8 naming and formatting conventions.
- Use four spaces for indentation.
- Use snake_case for function and variable names.
- Include descriptive docstrings for functions.
- Use clear and meaningful variable names.
- Keep financial calculations separate from the command-line interface.
- Use Decimal rather than floating-point numbers for monetary calculations.
- Round monetary amounts to two decimal places.
- Validate user inputs before performing calculations.
- Handle expected errors with clear messages rather than allowing the application to crash.
- Avoid introducing unnecessary external dependencies.

## Testing Conventions

- Use pytest for all automated tests.
- Prefix test function names with test_.
- Test both normal behavior and edge cases.
- Use fictional financial information in tests.
- Use temporary files when testing JSON storage.
- Never overwrite a user's actual budget_data.json file during testing.
- Preserve regression tests for previously identified bugs.

## Git and Commit Conventions

- Make small, focused commits.
- Write descriptive commit messages using action verbs.
- Avoid combining unrelated changes into a single commit.
- Run all automated tests before pushing changes.
- Verify that GitHub Actions passes after changes are pushed.

Example commit messages:

- Add support for multiple savings goals
- Fix invalid paycheck input handling
- Add tests for recurring bill validation
- Update installation instructions

## Restrictions

- Never commit personal financial information.
- Do not remove budget_data.json or .venv/ from .gitignore.
- Do not replace Decimal with float for financial calculations.
- Do not remove or weaken existing tests simply to make the test suite pass.
- Do not disable the GitHub Actions testing workflow.
- Do not introduce breaking changes to saved JSON settings without considering backward compatibility.
- Maintain only one application entry point in main.py.
- Do not add external financial account integrations without explicit approval.

## Documentation

Update README.md whenever application features, installation instructions, or usage examples change.

Update this file when project structure or development conventions change.

Preserve AI_USAGE.md as an honest record of AI-assisted development.
