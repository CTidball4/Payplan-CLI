import subprocess
import sys
from pathlib import Path


MAIN_FILE = Path(__file__).resolve().parents[1] / "main.py"


def test_application_exits_correctly():
    result = subprocess.run(
        [sys.executable, str(MAIN_FILE)],
        input="7\n",
        capture_output=True,
        text=True,
        timeout=5
    )

    assert result.returncode == 0
    assert result.stdout.count("Thank you for using PayPlan!") == 1
    assert result.stdout.count("Select an option:") == 1


def test_invalid_menu_option():
    result = subprocess.run(
        [sys.executable, str(MAIN_FILE)],
        input="9\n7\n",
        capture_output=True,
        text=True,
        timeout=5
    )

    assert result.returncode == 0
    assert "Invalid option" in result.stdout


def test_invalid_paycheck_input():
    result = subprocess.run(
        [sys.executable, str(MAIN_FILE)],
        input="1\nabc\n7\n",
        capture_output=True,
        text=True,
        timeout=5
    )

    assert result.returncode == 0
    assert "Enter a valid dollar amount." in result.stdout
